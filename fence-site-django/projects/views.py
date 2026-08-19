from django.views.generic import TemplateView

from static_page.views import EstimateFormMixin

from .models import Project


def published_projects():
    return Project.objects.filter(is_published=True)


class ProjectListView(EstimateFormMixin, TemplateView):
    template_name = "gallery.html"
    estimate_form_prefix = "gallery"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Template expects gallery_items
        context["gallery_items"] = published_projects()
        return context
