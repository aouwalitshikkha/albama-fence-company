from django.shortcuts import redirect
from django.views.generic import TemplateView

from .forms import EstimateRequestForm
from .models import AboutPage, FAQ, ProcessStep, TeamMember, Testimonial, WhyChooseUs

SESSION_SUCCESS_KEY = "estimate_form_success"


def _latest_blog_posts(limit=3):
    from blog.models import Post

    return (
        Post.objects.filter(status=Post.Status.PUBLISHED)
        .select_related("category")
        .order_by("-created_at")[:limit]
    )


class EstimateFormMixin:
    """
    POST free-estimate form on any marketing page.
    Saves EstimateRequest; no email sent.
    On success: hide form and show thank-you (session flag).
    """

    form_class = EstimateRequestForm
    success_message = (
        "Thank you! Your estimate request was received. We’ll follow up soon."
    )

    def get_id_prefix(self):
        return getattr(self, "estimate_form_prefix", "estimate")

    def get_form(self, data=None, files=None):
        initial = getattr(self, "estimate_form_initial", None) or {}
        prefix = self.get_id_prefix()
        kwargs = {"initial": initial, "id_prefix": prefix}
        if data is not None:
            return self.form_class(data, files=files, **kwargs)
        return self.form_class(**kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "estimate_form" not in context:
            context["estimate_form"] = self.get_form()
        context["estimate_form_prefix"] = self.get_id_prefix()
        context["estimate_success"] = bool(
            self.request.session.pop(SESSION_SUCCESS_KEY, False)
        )
        context["estimate_success_message"] = self.success_message
        return context

    def mark_success(self, request):
        request.session[SESSION_SUCCESS_KEY] = True

    def post(self, request, *args, **kwargs):
        form = self.get_form(data=request.POST, files=request.FILES)
        if form.is_valid():
            if form.is_honeypot_triggered():
                self.mark_success(request)
                return redirect(request.path)

            lead = form.save(commit=False)
            lead.source_page = request.path
            lead.save()
            self.mark_success(request)
            return redirect(request.path)

        context = self.get_context_data(estimate_form=form)
        context["estimate_success"] = False
        return self.render_to_response(context)


class HomeView(EstimateFormMixin, TemplateView):
    template_name = "index.html"
    estimate_form_prefix = "hero"

    def get_context_data(self, **kwargs):
        from locations.models import Location
        from projects.models import Project
        from services.models import Service

        context = super().get_context_data(**kwargs)
        context["latest_posts"] = _latest_blog_posts(3)
        context["home_services"] = (
            Service.objects.filter(is_published=True, show_on_home=True)
            .select_related("category")
            .order_by("category__sort_order", "sort_order")[:6]
        )
        context["home_gallery"] = Project.objects.filter(
            is_published=True, show_on_home=True
        )[:6]
        context["testimonials"] = Testimonial.objects.filter(is_published=True)[:9]
        context["why_choose_us"] = WhyChooseUs.objects.filter(is_published=True)
        context["process_steps"] = ProcessStep.objects.filter(is_published=True)
        context["home_faqs"] = FAQ.objects.filter(is_published=True).order_by(
            "sort_order", "id"
        )[:8]
        context["home_areas"] = Location.objects.filter(
            is_published=True, is_featured=True
        )[:6]
        return context


class AboutView(EstimateFormMixin, TemplateView):
    template_name = "about.html"
    estimate_form_prefix = "about"

    def get_context_data(self, **kwargs):
        from services.models import Service

        context = super().get_context_data(**kwargs)
        context["about_page"] = AboutPage.get_solo()
        context["team_members"] = TeamMember.objects.filter(is_published=True)
        context["about_services"] = (
            Service.objects.filter(is_published=True)
            .select_related("category")
            .order_by("category__sort_order", "sort_order")
        )
        context["process_steps"] = ProcessStep.objects.filter(is_published=True)
        return context


class ContactView(EstimateFormMixin, TemplateView):
    template_name = "contact.html"
    estimate_form_prefix = "contact"
    success_message = (
        "Thank you! Your message was received. We’ll get back to you soon."
    )

    def get_context_data(self, **kwargs):
        from locations.models import Location

        context = super().get_context_data(**kwargs)
        published = Location.objects.filter(is_published=True)
        featured = published.filter(is_featured=True)
        areas = featured if featured.exists() else published
        context["contact_areas"] = areas[:6]
        context["contact_areas_more"] = published.count() > len(context["contact_areas"])
        return context


class FaqView(EstimateFormMixin, TemplateView):
    template_name = "faq.html"
    estimate_form_prefix = "faq"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["faqs"] = FAQ.objects.filter(is_published=True).order_by(
            "sort_order", "id"
        )
        return context
