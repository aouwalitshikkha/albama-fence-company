from django.utils.decorators import method_decorator
from django.views.generic import ListView

from static_page.http_cache import cache_anonymous_get
from static_page.views import EstimateFormMixin

from .models import Project


def published_projects():
    return Project.objects.filter(is_published=True).only(
        "id", "title", "caption", "image", "sort_order", "created_at"
    )


@method_decorator(cache_anonymous_get(120), name="dispatch")
class ProjectListView(EstimateFormMixin, ListView):
    template_name = "gallery.html"
    estimate_form_prefix = "gallery"
    context_object_name = "gallery_items"
    paginate_by = 12

    def get_queryset(self):
        return published_projects()
