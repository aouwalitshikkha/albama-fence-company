from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "caption", "is_published", "show_on_home", "sort_order")
    list_editable = ("is_published", "show_on_home", "sort_order")
    list_filter = ("is_published", "show_on_home")
    search_fields = ("title", "caption")
