from django.contrib import admin

from .models import Location


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "state",
        "is_featured",
        "is_published",
        "sort_order",
    )
    list_editable = ("is_featured", "is_published", "sort_order")
    list_filter = ("is_featured", "is_published", "state")
    search_fields = ("name", "short_description", "body")
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        (None, {"fields": ("name", "slug", "state", "subtitle", "short_description")}),
        ("Detail page", {"fields": ("body",)}),
        (
            "Display",
            {"fields": ("is_featured", "is_published", "sort_order")},
        ),
        (
            "SEO",
            {
                "classes": ("collapse",),
                "fields": ("meta_title", "meta_description"),
            },
        ),
    )
