from django.db import models
from django.contrib.auth.models import User
from django.db.models import Q, Avg
from datetime import date
from typing import List

class RoomType(models.Model):
    """Defines a category of room with pricing and features."""
    name = models.CharField(max_length=100)
    description = models.TextField()
    capacity = models.PositiveIntegerField(help_text="Maximum occupancy of the room")
    base_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per night")
    features = models.TextField(help_text="Comma-separated list of features/amenities")
    # Default points at the actual PNG asset that ships with the project
    image_url = models.CharField(max_length=255, default="/static/bookings/images/deluxe.png")

    def __str__(self) -> str:
        return self.name

    def get_features_list(self) -> List[str]:
        """Return features as a cleaned list of strings."""
        return [f.strip() for f in self.features.split(",") if f.strip()]

    @property
    def average_rating(self) -> float:
        """Return the average rating from related reviews, or 0.0 if none exist.

        Uses database aggregation for efficiency instead of loading all review objects.
        Rounded to one decimal place for consistent display.
        """
        result = self.reviews.aggregate(avg=Avg("rating"))
        return round(result["avg"] or 0.0, 1)

class Room(models.Model):
    """Individual physical room belonging to a RoomType."""
    room_number = models.CharField(max_length=20, unique=True)
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name="rooms")
    is_active = models.BooleanField(default=True, help_text="Whether this room is physically operational")

    def __str__(self) -> str:
        return f"Room {self.room_number} ({self.room_type.name})"

    def is_available(self, check_in_date: date, check_out_date: date) -> bool:
        """
        Check if this room is available during the given dates.
        A room is available if there are no non-cancelled bookings that overlap with the range.
        Overlap check: booking.check_in < check_out and booking.check_out > check_in
        (half-open interval style — checkout day is free for the next guest).
        """
        # Exclude cancelled bookings; only active/pending/confirmed/completed matter for occupancy.
        # Note: This assumes check_in_date < check_out_date; callers should validate dates first.
        overlapping_bookings = self.bookings.filter(
            ~Q(status="Cancelled"),
            check_in__lt=check_out_date,
            check_out__gt=check_in_date
        )
        return not overlapping_bookings.exists()

class Booking(models.Model):
    """A reservation of a specific room by a user for a date range."""
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Confirmed", "Confirmed"),
        ("Cancelled", "Cancelled"),
        ("Completed", "Completed"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Confirmed")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-check_in"]

    def __str__(self) -> str:
        return f"Booking #{self.id} - Room {self.room.room_number} for {self.user.username}"

    @property
    def duration_nights(self) -> int:
        """Return the number of nights for this booking.

        Uses max(..., 1) so a same-day check-in/out is treated as at least one night
        for pricing purposes. Callers should still enforce check_out > check_in.
        """
        delta = self.check_out - self.check_in
        return max(delta.days, 1)  # Ensure at least 1 night

    @property
    def can_be_cancelled(self) -> bool:
        """Return True if the booking can still be cancelled by the user.

        Cancellation is allowed only for Pending or Confirmed bookings
        whose check-in date is still in the future.
        """
        # Can only cancel if booking starts in the future and isn't already cancelled or completed
        return self.status in ["Pending", "Confirmed"] and self.check_in > date.today()

class Review(models.Model):
    """User review and rating for a room type."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveIntegerField(default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Review by {self.user.username} on {self.room_type.name} ({self.rating}/5)"
