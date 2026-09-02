from django.db.models import Prefetch
from django.http import Http404
from django.utils.decorators import method_decorator
from django.views import View
from django.views.generic import DetailView, TemplateView

from static_page.http_cache import cache_anonymous_get
from static_page.views import EstimateFormMixin

from .models import Service, ServiceCategory, ServiceFAQ, ServicesPage


def published_services():
    return (
        Service.objects.filter(is_published=True)
        .select_related("category")
        .defer("body", "best_for_items")
    )


def published_categories():
    return ServiceCategory.objects.filter(is_published=True).prefetch_related(
        Prefetch(
            "services",
            queryset=(
                Service.objects.filter(is_published=True)
                .select_related("category")
                .defer("body", "best_for_items")
            ),
            to_attr="published_service_list",
        )
    )


def _category_list_context(active_slug=""):
    """Shared context for full list or single-category services page."""
    categories = published_categories()
    if active_slug:
        categories = categories.filter(slug=active_slug)
    category_blocks = []
    for cat in categories:
        services = getattr(cat, "published_service_list", None)
        if services is None:
            services = list(cat.services.filter(is_published=True))
        if services or active_slug:
            category_blocks.append({"category": cat, "services": services})
    return {
        "category_blocks": category_blocks,
        "active_category": active_slug,
        "services_page": ServicesPage.get_solo(),
    }


@method_decorator(cache_anonymous_get(120), name="dispatch")
class ServiceListView(EstimateFormMixin, TemplateView):
    """/services/ — all parent categories with their child services."""

    template_name = "services.html"
    estimate_form_prefix = "services"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(_category_list_context())
        return context


class ServiceCategoryDetailView(EstimateFormMixin, TemplateView):
    """/services/<category-slug>/ — one parent category and its services.

    Reached only through ``ServiceSlugView`` (which is the cached entry
    point), so it does not apply its own page cache.
    """

    template_name = "services.html"
    estimate_form_prefix = "services"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(_category_list_context(active_slug=self.kwargs["slug"]))
        return context


class ServiceDetailView(EstimateFormMixin, DetailView):
    """/services/<service-slug>/ — single service detail (body content on this page).

    Reached only through ``ServiceSlugView`` (which is the cached entry
    point), so it does not apply its own page cache.
    """

    model = Service
    template_name = "service-detail.html"
    context_object_name = "service"
    slug_field = "slug"
    slug_url_kwarg = "slug"
    estimate_form_prefix = "service"

    def get_queryset(self):
        qs = Service.objects.select_related("category").prefetch_related(
            Prefetch(
                "faqs",
                queryset=ServiceFAQ.objects.filter(is_published=True),
                to_attr="faq_list",
            )
        )
        if self.request.user.is_staff:
            return qs
        return qs.filter(is_published=True)

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().post(request, *args, **kwargs)

    def get_form(self, data=None, files=None):
        service = getattr(self, "object", None)
        if service is None:
            try:
                service = self.get_object()
                self.object = service
            except Exception:
                service = None
        if service and service.form_service_key:
            self.estimate_form_initial = {"service": service.form_service_key}
        return super().get_form(data=data, files=files)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = self.object
        related_qs = (
            published_services()
            .filter(category_id=service.category_id)
            .exclude(pk=service.pk)
        )
        related = list(related_qs[:3])
        if len(related) < 3:
            extra = list(
                published_services()
                .exclude(pk=service.pk)
                .exclude(pk__in=[r.pk for r in related])[: 3 - len(related)]
            )
            related = related + extra
        context["related_services"] = related
        context["related_posts"] = service.get_related_blog_posts(limit=3)
        return context


@method_decorator(cache_anonymous_get(180), name="dispatch")
class ServiceSlugView(View):
    """
    Shared /services/<slug>/ route:
    1. If slug is a parent category → category listing page
    2. Else if slug is a service → service detail page
    3. Else 404
    """

    def dispatch(self, request, *args, **kwargs):
        slug = kwargs.get("slug", "")
        published = {} if request.user.is_staff else {"is_published": True}

        if ServiceCategory.objects.filter(slug=slug, **published).only("id").exists():
            return ServiceCategoryDetailView.as_view()(request, *args, **kwargs)

        if Service.objects.filter(slug=slug, **published).only("id").exists():
            return ServiceDetailView.as_view()(request, *args, **kwargs)

        raise Http404("No service or category matches the given query.")
