from django.contrib import admin
from django.shortcuts import redirect

from .models import (
    AboutPage,
    EstimateRequest,
    FAQ,
    ProcessStep,
    SiteSettings,
    TeamMember,
    Testimonial,
    WhyChooseUs,
)


@admin.register(EstimateRequest)
class EstimateRequestAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "phone",
        "email",
        "service",
        "source_page",
        "created_at",
    )
    list_filter = ("service", "created_at")
    search_fields = ("name", "phone", "email", "message", "source_page")
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = (
        "question",
        "sort_order",
        "is_published",
        "open_by_default",
        "updated_at",
    )
    list_editable = ("sort_order", "is_published", "open_by_default")
    list_filter = ("is_published",)
    search_fields = ("question", "answer")
    ordering = ("sort_order", "id")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (None, {"fields": ("question", "answer")}),
        (
            "Display",
            {
                "fields": (
                    "sort_order",
                    "is_published",
                    "open_by_default",
                )
            },
        ),
        (
            "Timestamps",
            {
                "classes": ("collapse",),
                "fields": ("created_at", "updated_at"),
            },
        ),
    )


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Singleton admin: contact details + trust stats in one place."""

    fieldsets = (
        (
            "Phone & email",
            {
                "fields": (
                    "phone",
                    "phone_tel",
                    "phone_note",
                    "email",
                )
            },
        ),
        (
            "Address & hours",
            {
                "fields": (
                    "address",
                    "address_note",
                    "hours",
                )
            },
        ),
        (
            "Map",
            {
                "fields": (
                    "map_url",
                    "map_embed",
                    "map_placeholder",
                ),
                "description": (
                    "Paste a Google Maps iframe into Map embed, or leave blank "
                    "to show the placeholder text. Map URL is used for “Open in Maps”."
                ),
            },
        ),
        (
            "Trust stats",
            {
                "description": (
                    "Numbers shown on home, about, and other marketing strips "
                    "(years, projects, rating, warranty)."
                ),
                "fields": (
                    ("stat_years", "stat_years_label"),
                    ("stat_projects", "stat_projects_label"),
                    ("stat_rating", "stat_rating_label"),
                    ("stat_warranty", "stat_warranty_label"),
                ),
            },
        ),
        (
            "Timestamps",
            {
                "classes": ("collapse",),
                "fields": ("updated_at",),
            },
        ),
    )
    readonly_fields = ("updated_at",)

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSettings.get_solo()
        return redirect("admin:static_page_sitesettings_change", obj.pk)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "author_location", "is_published", "sort_order")
    list_editable = ("is_published", "sort_order")
    search_fields = ("quote", "author_name", "author_location")


@admin.register(WhyChooseUs)
class WhyChooseUsAdmin(admin.ModelAdmin):
    list_display = ("title", "sort_order", "is_published")
    list_editable = ("sort_order", "is_published")


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ("title", "step_number", "is_published")
    list_editable = ("step_number", "is_published")
    list_display_links = ("title",)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "is_published", "sort_order")
    list_editable = ("is_published", "sort_order")
    search_fields = ("name", "role", "bio")


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    fieldsets = (
        (
            "Our team",
            {"fields": ("team_heading", "team_intro")},
        ),
        (
            "What we specialize in",
            {"fields": ("specialties_heading", "specialties_intro")},
        ),
        (
            "How we work",
            {"fields": ("process_heading", "process_intro")},
        ),
        (
            "Timestamps",
            {"classes": ("collapse",), "fields": ("updated_at",)},
        ),
    )
    readonly_fields = ("updated_at",)

    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = AboutPage.get_solo()
        return redirect("admin:static_page_aboutpage_change", obj.pk)
