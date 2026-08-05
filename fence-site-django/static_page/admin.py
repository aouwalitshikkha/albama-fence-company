from django.contrib import admin

from .models import EstimateRequest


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
