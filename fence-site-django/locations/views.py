from django.utils.decorators import method_decorator
from django.views.generic import DetailView, TemplateView

from services.models import Service
from static_page.http_cache import cache_anonymous_get
from static_page.views import EstimateFormMixin

from .models import Location


def published_locations():
    return Location.objects.filter(is_published=True).defer("body")


@method_decorator(cache_anonymous_get(120), name="dispatch")
class LocationListView(EstimateFormMixin, TemplateView):
    template_name = "service-areas.html"
    estimate_form_prefix = "areas"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        areas = list(published_locations())
        context["featured_areas"] = [area for area in areas if area.is_featured]
        context["all_areas"] = areas
        context["areas_count"] = len(areas)
        return context


@method_decorator(cache_anonymous_get(180), name="dispatch")
class LocationDetailView(EstimateFormMixin, DetailView):
    model = Location
    template_name = "service-area-detail.html"
    context_object_name = "area"
    slug_field = "slug"
    slug_url_kwarg = "slug"
    estimate_form_prefix = "area"

    def get_queryset(self):
        qs = Location.objects.all()
        if self.request.user.is_staff:
            return qs
        return qs.filter(is_published=True)

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["nearby_areas"] = Location.objects.filter(
            is_published=True
        ).exclude(pk=self.object.pk).only("id", "name", "slug", "state", "sort_order")[:8]
        context["area_services"] = (
            Service.objects.filter(is_published=True)
            .select_related("category")
            .defer("body", "overview", "best_for_items")
            .order_by("category__sort_order", "sort_order")[:9]
        )
        return context
