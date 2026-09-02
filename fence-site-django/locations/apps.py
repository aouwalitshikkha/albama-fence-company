from django.apps import AppConfig


class LocationsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "locations"
    verbose_name = "Locations"

    def ready(self):
        from config.signals import connect_content_models

        from .models import Location

        connect_content_models(Location)
