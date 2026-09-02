from django.apps import AppConfig


class ServicesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "services"
    verbose_name = "Services"

    def ready(self):
        from config.signals import connect_content_models

        from .models import (
            Service,
            ServiceCategory,
            ServiceFAQ,
            ServiceRelatedPost,
            ServicesPage,
        )

        connect_content_models(
            Service,
            ServiceCategory,
            ServiceFAQ,
            ServiceRelatedPost,
            ServicesPage,
        )
