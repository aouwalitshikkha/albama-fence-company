from django.core.cache import cache
from django.db import models

SITE_SETTINGS_CACHE_KEY = "site_settings_solo"
ABOUT_PAGE_CACHE_KEY = "about_page_solo"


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

    name = models.CharField(
        max_length=120,
        help_text="Customer name from the estimate form.",
    )
    phone = models.CharField(
        max_length=40,
        help_text="Customer phone from the estimate form.",
    )
    email = models.EmailField(
        blank=True,
        help_text="Optional customer email.",
    )
    service = models.CharField(
        max_length=40,
        choices=ServiceChoice.choices,
        blank=True,
        help_text="Service they selected on the form, if any.",
    )
    message = models.TextField(
        blank=True,
        help_text="Optional project details from the form.",
    )
    source_page = models.CharField(
        max_length=255,
        blank=True,
        help_text="Path or page where the form was submitted.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When the form was submitted.",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "estimate request"
        verbose_name_plural = "estimate requests"
        indexes = [
            models.Index(fields=["-created_at"], name="est_created_idx"),
            models.Index(fields=["service", "-created_at"], name="est_svc_created_idx"),
        ]

    def __str__(self):
        return f"{self.name} — {self.phone} ({self.created_at:%Y-%m-%d})"


class FAQ(models.Model):
    """FAQ item shown on the FAQ page (and optionally other teaser sections)."""

    question = models.CharField(
        max_length=255,
        help_text="Question shown in the accordion on the FAQ page and home teaser.",
    )
    answer = models.TextField(
        help_text="Plain text or simple HTML (links). Shown under the question.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide without deleting.",
    )
    open_by_default = models.BooleanField(
        default=False,
        help_text="If checked, this accordion item starts expanded.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the FAQ is created.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        indexes = [
            models.Index(fields=["is_published", "sort_order"], name="faq_pub_sort_idx"),
        ]

    def __str__(self):
        return self.question


class SiteSettings(models.Model):
    """
    Singleton site settings: contact details + trust stats.
    Exposed in templates as ``site_settings`` and ``contact`` (alias).
    """

    # —— Contact ——
    phone = models.CharField(
        max_length=40,
        help_text="Display phone, e.g. (205) 555-0199",
    )
    phone_tel = models.CharField(
        max_length=40,
        blank=True,
        help_text="Value for tel: links, e.g. +12055550199. Auto-built from phone if empty.",
    )
    email = models.EmailField(
        help_text="Public contact email, e.g. info@alabamafencecompany.com",
    )
    address = models.TextField(
        help_text="Office address. One line per row (street, then city/state).",
    )
    hours = models.TextField(
        help_text="Business hours. One line per row (e.g. Mon–Sat… / Sunday: Closed).",
    )
    map_url = models.URLField(
        blank=True,
        help_text="“Open in Maps” link (Google Maps or similar).",
    )
    map_embed = models.TextField(
        blank=True,
        help_text="Optional full iframe HTML for the map. Leave blank to show placeholder.",
    )
    map_placeholder = models.CharField(
        max_length=160,
        blank=True,
        default="Map embed placeholder",
        help_text="Text shown in the map box when no embed is set.",
    )
    phone_note = models.CharField(
        max_length=120,
        blank=True,
        help_text="Small note under phone (e.g. “Call or text”).",
    )
    address_note = models.CharField(
        max_length=120,
        blank=True,
        help_text="Small note under address (e.g. “By appointment”).",
    )

    # —— Trust / stats strip ——
    stat_years = models.CharField(
        max_length=40,
        default="15+",
        help_text="e.g. 15+",
    )
    stat_years_label = models.CharField(
        max_length=80,
        default="Years experience",
        help_text="Label under the years number on trust strips.",
    )
    stat_projects = models.CharField(
        max_length=40,
        default="500+",
        help_text="e.g. 500+",
    )
    stat_projects_label = models.CharField(
        max_length=80,
        default="Projects completed",
        help_text="Label under the projects number on trust strips.",
    )
    stat_rating = models.CharField(
        max_length=40,
        default="4.9★",
        help_text="e.g. 4.9★",
    )
    stat_rating_label = models.CharField(
        max_length=80,
        default="Customer rating",
        help_text="Label under the rating on trust strips.",
    )
    stat_warranty = models.CharField(
        max_length=40,
        default="1-yr",
        help_text="e.g. 1-yr",
    )
    stat_warranty_label = models.CharField(
        max_length=80,
        default="Workmanship warranty",
        help_text="Label under the warranty value on trust strips.",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        verbose_name = "site settings"
        verbose_name_plural = "site settings"

    def __str__(self):
        return "Site settings"

    def save(self, *args, **kwargs):
        # Enforce a single row
        self.pk = 1
        if not self.phone_tel and self.phone:
            digits = "".join(ch for ch in self.phone if ch.isdigit())
            if digits and not digits.startswith("1") and len(digits) == 10:
                digits = "1" + digits
            if digits:
                self.phone_tel = f"+{digits}"
        super().save(*args, **kwargs)
        cache.delete(SITE_SETTINGS_CACHE_KEY)

    def delete(self, *args, **kwargs):
        # Singleton — do not delete
        pass

    @classmethod
    def get_solo(cls):
        """Return the single SiteSettings row, creating defaults if needed."""
        cached = cache.get(SITE_SETTINGS_CACHE_KEY)
        if cached is not None:
            return cached
        obj, _ = cls.objects.get_or_create(
            pk=1,
            defaults={
                "phone": "(205) 555-0199",
                "phone_tel": "+12055550199",
                "email": "info@alabamafencecompany.com",
                "address": "123 Placeholder Rd\nHuntsville, AL 35801",
                "hours": "Mon–Sat: 8:00 am – 6:00 pm\nSunday: Closed",
                "map_url": "https://maps.google.com",
                "map_placeholder": "Map embed placeholder",
                "phone_note": "Demo phone number",
                "address_note": "By appointment",
                "stat_years": "15+",
                "stat_years_label": "Years experience",
                "stat_projects": "500+",
                "stat_projects_label": "Projects completed",
                "stat_rating": "4.9★",
                "stat_rating_label": "Customer rating",
                "stat_warranty": "1-yr",
                "stat_warranty_label": "Workmanship warranty",
            },
        )
        cache.set(SITE_SETTINGS_CACHE_KEY, obj, 300)
        return obj

    @property
    def tel_href(self) -> str:
        """href for click-to-call links."""
        value = (self.phone_tel or "").strip()
        if not value:
            digits = "".join(ch for ch in self.phone if ch.isdigit())
            value = f"+{digits}" if digits else ""
        if not value:
            return "#"
        if value.startswith("tel:"):
            return value
        return f"tel:{value}"

    @property
    def mailto_href(self) -> str:
        return f"mailto:{self.email}" if self.email else "#"

    def address_lines(self):
        return [line.strip() for line in (self.address or "").splitlines() if line.strip()]

    def hours_lines(self):
        return [line.strip() for line in (self.hours or "").splitlines() if line.strip()]

    @property
    def hours_primary(self) -> str:
        lines = self.hours_lines()
        return lines[0] if lines else ""

    @property
    def hours_secondary(self) -> str:
        lines = self.hours_lines()
        return lines[1] if len(lines) > 1 else ""

    @property
    def hours_short(self) -> str:
        """Compact label for badges (first line)."""
        return self.hours_primary

    @property
    def trust_stats(self):
        """Ordered list of {value, label} for trust strips (home, about, services)."""
        return [
            {"value": self.stat_years, "label": self.stat_years_label},
            {"value": self.stat_projects, "label": self.stat_projects_label},
            {"value": self.stat_rating, "label": self.stat_rating_label},
            {"value": self.stat_warranty, "label": self.stat_warranty_label},
        ]


# Backwards-compatible alias (imports / older code)
ContactInfo = SiteSettings


class Testimonial(models.Model):
    """Customer review shown on home (and optionally elsewhere)."""

    quote = models.TextField(
        help_text="Review text shown in the testimonials carousel.",
    )
    author_name = models.CharField(
        max_length=120,
        help_text="Customer name, e.g. Jamie R.",
    )
    author_location = models.CharField(
        max_length=120,
        blank=True,
        help_text="e.g. Huntsville",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this review without deleting.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the review is created.",
    )

    class Meta:
        ordering = ["sort_order", "-created_at"]
        indexes = [
            models.Index(
                fields=["is_published", "sort_order"],
                name="testimonial_pub_sort_idx",
            ),
        ]

    def __str__(self):
        return f"{self.author_name} — {self.quote[:40]}"

    def attribution(self):
        if self.author_location:
            return f"{self.author_name}, {self.author_location}"
        return self.author_name

    def initials(self):
        parts = [
            p for p in (self.author_name or "").replace(".", " ").split() if p
        ]
        if not parts:
            return "?"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return (parts[0][0] + parts[-1][0]).upper()


class WhyChooseUs(models.Model):
    """Home “Why choose us” cards."""

    title = models.CharField(
        max_length=80,
        help_text="Card title on the home Why Choose Us section.",
    )
    description = models.CharField(
        max_length=255,
        help_text="Short supporting line under the title.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first.",
    )
    is_published = models.BooleanField(
        default=True,
        help_text="Uncheck to hide this card without deleting.",
    )

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "why choose us item"
        verbose_name_plural = "why choose us items"
        indexes = [
            models.Index(fields=["is_published", "sort_order"], name="whyus_pub_sort_idx"),
        ]

    def __str__(self):
        return self.title


class ProcessStep(models.Model):
    """Home “How it works” steps."""

    step_number = models.PositiveIntegerField(
        default=1,
        help_text="Step number shown in the circle (1, 2, 3…).",
    )
    title = models.CharField(
        max_length=80,
        help_text="Step title on home and About “How we work”.",
    )
    description = models.CharField(
        max_length=255,
        help_text="Short line under the step title.",
    )
    is_published = models.BooleanField(
        default=True,
        help_text="Uncheck to hide this step without deleting.",
    )

    class Meta:
        ordering = ["step_number", "id"]
        verbose_name = "process step"
        verbose_name_plural = "process steps"
        indexes = [
            models.Index(
                fields=["is_published", "step_number"],
                name="process_pub_num_idx",
            ),
        ]

    def __str__(self):
        return f"{self.step_number}. {self.title}"


class TeamMember(models.Model):
    """Person shown in the About “Our team” grid."""

    name = models.CharField(
        max_length=120,
        help_text="Person’s name shown on the About team card.",
    )
    role = models.CharField(
        max_length=120,
        help_text="Job title, e.g. Owner / Lead.",
    )
    bio = models.CharField(
        max_length=255,
        blank=True,
        help_text="One-line bio under the name.",
    )
    image = models.ImageField(
        upload_to="team/%Y/%m/",
        blank=True,
        null=True,
        help_text="Team photo. A placeholder is shown if empty.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this person without deleting.",
    )

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "team member"
        verbose_name_plural = "team members"
        indexes = [
            models.Index(fields=["is_published", "sort_order"], name="team_pub_sort_idx"),
        ]

    def __str__(self):
        return f"{self.name} ({self.role})"


class AboutPage(models.Model):
    """
    Singleton copy for About section headings/intros
    (team, specialties, how we work).
    """

    team_heading = models.CharField(
        max_length=120,
        default="The people behind the work",
        help_text="Heading for the Our team section on About.",
    )
    team_intro = models.CharField(
        max_length=320,
        blank=True,
        default="Real faces build trust. Swap placeholders for owner and crew photos when ready.",
        help_text="Optional intro under the team heading.",
    )
    specialties_heading = models.CharField(
        max_length=120,
        default="What we specialize in",
        help_text="Heading for the specialties / service-tags block on About.",
    )
    specialties_intro = models.CharField(
        max_length=320,
        blank=True,
        default="Residential and commercial fencing — without endless micro-categories.",
        help_text="Optional intro under the specialties heading.",
    )
    process_heading = models.CharField(
        max_length=120,
        default="How we work",
        help_text="Heading for the process steps on About.",
    )
    process_intro = models.CharField(
        max_length=320,
        blank=True,
        default="A simple process from first call to finished fence.",
        help_text="Optional intro under the process heading.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        verbose_name = "about page"
        verbose_name_plural = "about page"

    def __str__(self):
        return "About page"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        cache.delete(ABOUT_PAGE_CACHE_KEY)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def get_solo(cls):
        cached = cache.get(ABOUT_PAGE_CACHE_KEY)
        if cached is not None:
            return cached
        obj, _ = cls.objects.get_or_create(pk=1)
        cache.set(ABOUT_PAGE_CACHE_KEY, obj, 300)
        return obj
