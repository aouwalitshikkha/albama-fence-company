from django.contrib import admin
from django.shortcuts import redirect

from .models import Service, ServiceCategory, ServiceFAQ, ServiceRelatedPost, ServicesPage


class ServiceRelatedPostInline(admin.TabularInline):
    """Choose blog posts related to this service."""

    model = ServiceRelatedPost
    extra = 1
    fields = ("post", "sort_order")
    autocomplete_fields = ("post",)
    ordering = ("sort_order", "id")
    verbose_name = "related blog post"
    verbose_name_plural = "related blog posts (leave empty → 3 random posts on site)"


class ServiceFAQInline(admin.TabularInline):
    model = ServiceFAQ
    extra = 1
    fields = ("question", "answer", "sort_order", "is_published", "open_by_default")
    ordering = ("sort_order", "id")


@admin.register(ServiceFAQ)
class ServiceFAQAdmin(admin.ModelAdmin):
    list_display = ("question", "service", "sort_order", "is_published", "open_by_default")
    list_editable = ("sort_order", "is_published")
    list_filter = ("service", "is_published")
    search_fields = ("question", "answer", "service__name")
    autocomplete_fields = ("service",)
    ordering = ("service", "sort_order", "id")


@admin.register(ServicesPage)
class ServicesPageAdmin(admin.ModelAdmin):
    fieldsets = (
        (
            "Intro (on /services/)",
            {
                "description": "Heading and paragraphs above the fence-type list.",
                "fields": (
                    "intro_heading",
                    "intro_paragraph_1",
                    "intro_paragraph_2",
                ),
            },
        ),
        (
            "Timestamps",
            {"classes": ("collapse",), "fields": ("updated_at",)},
        ),
    )
    readonly_fields = ("updated_at",)

    def has_add_permission(self, request):
        return not ServicesPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = ServicesPage.get_solo()
        return redirect("admin:services_servicespage_change", obj.pk)


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_published", "sort_order")
    list_editable = ("is_published", "sort_order")
    list_filter = ("is_published",)
    search_fields = ("name", "short_description")
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        (None, {"fields": ("name", "slug", "short_description")}),
        ("Display", {"fields": ("is_published", "sort_order")}),
        (
            "SEO",
            {
                "classes": ("collapse",),
                "fields": ("meta_title", "meta_description"),
            },
        ),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "slug",
        "is_published",
        "show_on_home",
        "sort_order",
        "badge",
    )
    list_editable = ("is_published", "show_on_home", "sort_order")
    list_filter = ("category", "is_published", "show_on_home")
    search_fields = ("name", "short_description", "overview", "body")
    prepopulated_fields = {"slug": ("name",)}
    autocomplete_fields = ("category",)
    inlines = [ServiceFAQInline, ServiceRelatedPostInline]
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "category",
                    "name",
                    "slug",
                    "badge",
                    "short_description",
                    "overview",
                    "image",
                )
            },
        ),
        (
            "Card details",
            {"fields": ("best_for", "features", "form_service_key")},
        ),
        ("Detail page", {"fields": ("body", "best_for_items")}),
        (
            "Display",
            {"fields": ("is_published", "show_on_home", "sort_order")},
        ),
        (
            "SEO",
            {
                "classes": ("collapse",),
                "fields": ("meta_title", "meta_description"),
            },
        ),
    )
