from django.db import models


class Project(models.Model):
    """Gallery / project photo for projects page and home preview."""

    title = models.CharField(
        max_length=160,
        help_text="Project name shown in the gallery and lightbox.",
    )
    caption = models.CharField(
        max_length=255,
        blank=True,
        help_text="e.g. Huntsville, AL · Wood privacy",
    )
    image = models.ImageField(
        upload_to="projects/%Y/%m/",
        blank=True,
        null=True,
        help_text="Project photo. A placeholder is shown if empty.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide without deleting.",
    )
    show_on_home = models.BooleanField(
        default=True,
        help_text="Include in the home page project preview.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the project is created.",
    )

    class Meta:
        ordering = ["sort_order", "-created_at"]
        verbose_name = "project"
        verbose_name_plural = "projects"
        indexes = [
            models.Index(
                fields=["is_published", "show_on_home", "sort_order"],
                name="proj_pub_home_sort_idx",
            ),
            models.Index(fields=["is_published", "sort_order"], name="proj_pub_sort_idx"),
        ]

    def __str__(self):
        return self.title


# Alias for templates that still use gallery_item naming
GalleryItem = Project
