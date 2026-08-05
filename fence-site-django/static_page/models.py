from django.db import models


class EstimateRequest(models.Model):
    """Lead / free-estimate form submission (no email — stored only)."""

    class ServiceChoice(models.TextChoices):
        WOOD = "wood", "Wood fencing"
        VINYL = "vinyl", "Vinyl fencing"
        CHAIN_LINK = "chain_link", "Chain link"
        ALUMINUM = "aluminum", "Aluminum"
        GATES = "gates", "Gates"
        REPAIR = "repair", "Repair"
        OTHER = "other", "Other"

    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    email = models.EmailField(blank=True)
    service = models.CharField(
        max_length=40,
        choices=ServiceChoice.choices,
        blank=True,
    )
    message = models.TextField(blank=True)
    source_page = models.CharField(
        max_length=255,
        blank=True,
        help_text="Path or page where the form was submitted.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "estimate request"
        verbose_name_plural = "estimate requests"

    def __str__(self):
        return f"{self.name} — {self.phone} ({self.created_at:%Y-%m-%d})"
