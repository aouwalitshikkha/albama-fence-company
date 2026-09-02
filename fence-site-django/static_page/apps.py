from django.apps import AppConfig


class StaticPageConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "static_page"
    verbose_name = "Static pages"

    def ready(self):
        from config.signals import connect_content_models

        from .models import (
            AboutPage,
            FAQ,
            ProcessStep,
            SiteSettings,
            TeamMember,
            Testimonial,
            WhyChooseUs,
        )

        connect_content_models(
            FAQ,
            SiteSettings,
            AboutPage,
            Testimonial,
            WhyChooseUs,
            ProcessStep,
            TeamMember,
        )
