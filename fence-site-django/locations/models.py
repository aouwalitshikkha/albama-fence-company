from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Location(models.Model):
    """City / region served — list + detail pages."""

    name = models.CharField(max_length=120, help_text="City name, e.g. Huntsville")
    slug = models.SlugField(
        max_length=140,
        unique=True,
        help_text="URL slug. Leave blank to auto-generate from the city name.",
    )
    state = models.CharField(
        max_length=40,
        default="Alabama",
        help_text="State name, e.g. Alabama.",
    )
    subtitle = models.CharField(
        max_length=200,
        blank=True,
        help_text="e.g. Madison County & surrounding neighborhoods",
    )
    short_description = models.TextField(
        help_text="Card blurb and hero intro.",
    )
    body = RichTextField(
        blank=True,
        help_text="City detail page body (CKEditor).",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Show in primary cities section.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this city without deleting.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first on the service-areas list.",
    )
    meta_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional SEO title. Defaults to “Fence Installation in {city}, AL”.",
    )
    meta_description = models.CharField(
        max_length=320,
        blank=True,
        help_text="Optional SEO meta description. Defaults to the short description.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the city is created.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "location"
        verbose_name_plural = "locations"
        indexes = [
            models.Index(
                fields=["is_published", "is_featured", "sort_order"],
                name="loc_pub_feat_sort_idx",
            ),
            models.Index(fields=["is_published", "sort_order"], name="loc_pub_sort_idx"),
        ]

    def __str__(self):
        return f"{self.name}, {self.state}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:140] or "area"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("locations:detail", kwargs={"slug": self.slug})

    def get_seo_title(self):
        return self.meta_title or f"Fence Installation in {self.name}, AL"

    def get_seo_description(self):
        return self.meta_description or self.short_description


# Alias used in templates/views that still say “area”
ServiceArea = Location
