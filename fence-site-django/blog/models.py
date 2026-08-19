import math
import re

from ckeditor.fields import RichTextField
from django.db import models
from django.urls import reverse
from django.utils.html import strip_tags
from django.utils.text import slugify

# Average adult reading speed (words per minute)
WORDS_PER_MINUTE = 200


def estimate_read_time_minutes(html: str) -> int:
    """Estimate minutes from plain-text word count of HTML content."""
    text = strip_tags(html or "")
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return 1
    words = len(text.split())
    return max(1, math.ceil(words / WORDS_PER_MINUTE))


class Category(models.Model):
    """Optional blog category (e.g. Tips & guides)."""

    name = models.CharField(
        max_length=100,
        help_text="Category name shown on the blog list and post cards.",
    )
    slug = models.SlugField(
        max_length=120,
        unique=True,
        help_text="URL slug. Leave blank to auto-generate from the name.",
    )
    description = models.TextField(
        blank=True,
        help_text="Optional short description of this category.",
    )
    meta_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional SEO title; defaults to category name.",
    )
    meta_description = models.CharField(
        max_length=320,
        blank=True,
        help_text="Optional SEO meta description; defaults to description.",
    )

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]
        indexes = [
            models.Index(fields=["name"], name="blog_cat_name_idx"),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_seo_title(self):
        return self.meta_title or self.name

    def get_seo_description(self):
        return self.meta_description or self.description


class Post(models.Model):
    """
    Blog post: title, slug, body (CKEditor), image, category, status, SEO.
    Author is hardcoded in templates. Read time is derived from body length.
    """

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    title = models.CharField(
        max_length=255,
        help_text="Post title shown on the blog list and detail page.",
    )
    slug = models.SlugField(
        max_length=280,
        unique=True,
        help_text="URL slug. Leave blank to auto-generate from the title.",
    )
    body = RichTextField(
        help_text="Full article content (django-ckeditor RichTextField).",
    )
    image = models.ImageField(
        upload_to="blog/%Y/%m/",
        blank=True,
        null=True,
        help_text="Optional featured / OG image.",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="posts",
        help_text="Optional category for filtering on the blog list.",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
        help_text="Only Published posts appear on the site.",
    )
    learn_points = models.TextField(
        blank=True,
        help_text="One takeaway per line for the 'What you'll learn' box.",
    )
    meta_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional SEO title; defaults to post title.",
    )
    meta_description = models.CharField(
        max_length=320,
        blank=True,
        help_text="Optional SEO meta description.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Set automatically when the post is created.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Set automatically on each save.",
    )

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status", "-created_at"], name="blog_post_status_created_idx"),
            models.Index(
                fields=["status", "category", "-created_at"],
                name="blog_post_status_cat_idx",
            ),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:250] or "post"
            slug = base
            n = 1
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                n += 1
                slug = f"{base}-{n}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:detail", kwargs={"slug": self.slug})

    @property
    def is_published(self):
        return self.status == self.Status.PUBLISHED

    @property
    def read_time_minutes(self) -> int:
        """Minutes to read, calculated from body content length."""
        return estimate_read_time_minutes(self.body)

    def get_learn_points_list(self):
        """Return non-empty learn points as a list of strings."""
        if not self.learn_points:
            return []
        return [line.strip() for line in self.learn_points.splitlines() if line.strip()]

    def get_seo_title(self):
        return self.meta_title or self.title

    def get_seo_description(self):
        if self.meta_description:
            return self.meta_description
        return self.get_excerpt(160)

    def get_excerpt(self, max_length=160):
        """Plain-text excerpt for cards and meta description."""
        if self.meta_description:
            text = self.meta_description.strip()
            if len(text) <= max_length:
                return text
            return text[: max_length - 3].rstrip() + "..."
        if "body" in self.get_deferred_fields():
            return ""
        text = strip_tags(self.body or "")
        text = re.sub(r"\s+", " ", text).strip()
        if len(text) <= max_length:
            return text
        return text[: max_length - 3].rstrip() + "..."
