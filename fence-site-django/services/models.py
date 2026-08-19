from ckeditor.fields import RichTextField
from django.core.cache import cache
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

SERVICES_PAGE_CACHE_KEY = "services_page_solo"


class ServicesPage(models.Model):
    """Singleton copy for the /services/ intro section."""

    intro_heading = models.CharField(
        max_length=160,
        default="Comprehensive Fence Solutions for Every Property",
        help_text="Heading in the intro block on /services/.",
    )
    intro_paragraph_1 = models.TextField(
        default=(
            "Choosing a fence is a real decision — privacy, budget, HOA rules, pets, and "
            "how the yard should look from the street all matter. We walk Alabama "
            "homeowners and businesses through each material, then install it cleanly "
            "with posts set true and a 1-year workmanship warranty."
        ),
        help_text="First paragraph under the intro heading.",
    )
    intro_paragraph_2 = models.TextField(
        blank=True,
        default=(
            "Below you will find every fence type we build, with the details that "
            "usually come up on an estimate: where it shines, how it holds up here, "
            "and who it is for. Pick a type to learn more or request a free quote."
        ),
        help_text="Optional second paragraph. Leave blank to hide it.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        verbose_name = "services page"
        verbose_name_plural = "services page"

    def __str__(self):
        return "Services page"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        cache.delete(SERVICES_PAGE_CACHE_KEY)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def get_solo(cls):
        cached = cache.get(SERVICES_PAGE_CACHE_KEY)
        if cached is not None:
            return cached
        obj, _ = cls.objects.get_or_create(pk=1)
        cache.set(SERVICES_PAGE_CACHE_KEY, obj, 300)
        return obj

    def intro_paragraphs(self):
        return [
            p for p in (self.intro_paragraph_1, self.intro_paragraph_2) if (p or "").strip()
        ]


class ServiceCategory(models.Model):
    """
    Parent service group, e.g. Residential, Commercial, Gate Services.
    Individual Service rows belong to one category.
    """

    name = models.CharField(
        max_length=120,
        help_text="Category name, e.g. Residential Services.",
    )
    slug = models.SlugField(
        max_length=140,
        unique=True,
        help_text="URL slug. Leave blank to auto-generate from the name.",
    )
    short_description = models.TextField(
        blank=True,
        help_text="Intro text under the category heading on the services page.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this category and its services on the site.",
    )
    meta_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional SEO title. Defaults to the category name.",
    )
    meta_description = models.CharField(
        max_length=320,
        blank=True,
        help_text="Optional SEO meta description. Defaults to the short description.",
    )

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "service category"
        verbose_name_plural = "service categories"
        indexes = [
            models.Index(
                fields=["is_published", "sort_order"],
                name="svc_cat_pub_sort_idx",
            ),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:140] or "category"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        # Same path shape as services: /services/residential-services/
        return reverse("services:detail", kwargs={"slug": self.slug})

    def published_services(self):
        return self.services.filter(is_published=True)


class Service(models.Model):
    """Child service under a parent category (e.g. Vinyl under Residential)."""

    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.PROTECT,
        related_name="services",
        help_text="Parent category: Residential, Commercial, Gate Services, etc.",
    )
    name = models.CharField(
        max_length=120,
        help_text="Service name shown on cards and the detail page, e.g. Wood Fencing.",
    )
    slug = models.SlugField(
        max_length=140,
        unique=True,
        help_text="URL slug. Leave blank to auto-generate from the name.",
    )
    short_description = models.TextField(
        help_text="Card blurb on services list and home preview.",
    )
    overview = models.TextField(
        blank=True,
        help_text="Longer 2–3 paragraph description on the /services/ listing. Separate paragraphs with a blank line.",
    )
    best_for = models.CharField(
        max_length=255,
        blank=True,
        help_text="Short line under Best for, e.g. Backyard privacy · pets",
    )
    features = models.TextField(
        blank=True,
        help_text="One feature tag per line (e.g. High privacy).",
    )
    badge = models.CharField(
        max_length=40,
        blank=True,
        help_text="Optional badge on card, e.g. Popular.",
    )
    image = models.ImageField(
        upload_to="services/%Y/%m/",
        blank=True,
        null=True,
        help_text="Photo for the services list and detail page. Placeholder if empty.",
    )
    body = RichTextField(
        blank=True,
        help_text="Full detail page content (CKEditor).",
    )
    best_for_items = models.TextField(
        blank=True,
        help_text="Detail “Best for” cards: Title | Description per line.",
    )
    form_service_key = models.CharField(
        max_length=40,
        blank=True,
        help_text="Maps to estimate form service choice (wood, vinyl, …).",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this service without deleting.",
    )
    show_on_home = models.BooleanField(
        default=True,
        help_text="Include in home services preview.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first within the category.",
    )
    meta_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional SEO title. Defaults to the service name.",
    )
    meta_description = models.CharField(
        max_length=320,
        blank=True,
        help_text="Optional SEO meta description. Defaults to the short description.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the service is created.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        ordering = ["category__sort_order", "sort_order", "name"]
        indexes = [
            models.Index(
                fields=["is_published", "show_on_home", "sort_order"],
                name="svc_pub_home_sort_idx",
            ),
            models.Index(
                fields=["is_published", "category", "sort_order"],
                name="svc_pub_cat_sort_idx",
            ),
        ]

    def __str__(self):
        return f"{self.name} ({self.category.name})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:140] or "service"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("services:detail", kwargs={"slug": self.slug})

    def get_features_list(self):
        if not self.features:
            return []
        return [line.strip() for line in self.features.splitlines() if line.strip()]

    def get_overview_paragraphs(self):
        text = (self.overview or "").strip() or (self.short_description or "").strip()
        if not text:
            return []
        text = text.replace("\r\n", "\n")
        parts = [p.strip() for p in text.split("\n\n") if p.strip()]
        if len(parts) == 1:
            lines = [ln.strip() for ln in parts[0].split("\n") if ln.strip()]
            if len(lines) > 1:
                return lines
        return parts

    def get_best_for_items(self):
        items = []
        for line in (self.best_for_items or "").splitlines():
            line = line.strip()
            if not line:
                continue
            if "|" in line:
                title, desc = line.split("|", 1)
                items.append({"title": title.strip(), "description": desc.strip()})
            else:
                items.append({"title": line, "description": ""})
        return items

    def get_seo_title(self):
        return self.meta_title or self.name

    def get_seo_description(self):
        return self.meta_description or self.short_description

    def get_related_blog_posts(self, limit=3):
        """
        Blog posts chosen in admin for this service.
        If none are linked (or none published), return up to `limit` random published posts.
        """
        from blog.models import Post

        selected = list(
            Post.objects.filter(
                status=Post.Status.PUBLISHED,
                service_links__service=self,
            )
            .select_related("category")
            .defer("body", "learn_points")
            .order_by("service_links__sort_order", "-created_at")[:limit]
        )
        if selected:
            return selected
        return list(
            Post.objects.filter(status=Post.Status.PUBLISHED)
            .select_related("category")
            .defer("body", "learn_points")
            .order_by("-created_at")[:limit]
        )


class ServiceRelatedPost(models.Model):
    """
    Through model: pick blog posts related to a service (admin tabular inline).
    """

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="related_post_links",
        help_text="Service that should show this related post.",
    )
    post = models.ForeignKey(
        "blog.Post",
        on_delete=models.CASCADE,
        related_name="service_links",
        help_text="Blog post to list under Related articles on the service page.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first.",
    )

    class Meta:
        ordering = ["sort_order", "id"]
        unique_together = [("service", "post")]
        verbose_name = "related blog post"
        verbose_name_plural = "related blog posts"

    def __str__(self):
        return f"{self.service.name} → {self.post.title}"


class ServiceFAQ(models.Model):
    """FAQ shown on a single service / fencing detail page."""

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="faqs",
        help_text="Service page this FAQ appears on.",
    )
    question = models.CharField(
        max_length=255,
        help_text="Question shown in the accordion on the service detail page.",
    )
    answer = models.TextField(
        help_text="Plain text. Shown under the question on the service page.",
    )
    sort_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )
    is_published = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Uncheck to hide this FAQ without deleting.",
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
        unique_together = [("service", "question")]
        verbose_name = "service FAQ"
        verbose_name_plural = "service FAQs"
        indexes = [
            models.Index(
                fields=["service", "is_published", "sort_order"],
                name="svc_faq_pub_sort_idx",
            ),
        ]

    def __str__(self):
        return f"{self.service.name}: {self.question}"
