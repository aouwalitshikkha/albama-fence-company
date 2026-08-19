"""Load long SEO articles onto Location detail pages."""

from django.core.management.base import BaseCommand

from locations.article_content import apply_location_articles


class Command(BaseCommand):
    help = "Write long-form SEO articles onto each service-area (Location) page."

    def handle(self, *args, **options):
        updated, skipped = apply_location_articles(stdout=self.stdout)
        self.stdout.write(
            self.style.SUCCESS(
                f"Location articles: {updated} updated, {skipped} skipped."
            )
        )
