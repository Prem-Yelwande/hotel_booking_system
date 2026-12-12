from django.apps import AppConfig


class BookingsConfig(AppConfig):
    """Django app configuration for the hotel bookings module."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bookings'
    verbose_name = 'Hotel Bookings'
