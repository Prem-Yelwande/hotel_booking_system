from django.apps import AppConfig


class BookingsConfig(AppConfig):
    """Django app configuration for the hotel bookings module.

    Uses BigAutoField as the default primary key type for better scalability
    with large booking volumes. The verbose_name is shown in the Django admin.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bookings'
    verbose_name = 'Hotel Bookings'
