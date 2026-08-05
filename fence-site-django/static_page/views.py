from django.shortcuts import redirect
from django.views.generic import TemplateView

from .forms import EstimateRequestForm

SESSION_SUCCESS_KEY = "estimate_form_success"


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
        # One-shot success flag after redirect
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
            # Honeypot filled → pretend success, do not save (anti-spam)
            if form.is_honeypot_triggered():
                self.mark_success(request)
                return redirect(request.path)

            lead = form.save(commit=False)
            lead.source_page = request.path
            lead.save()
            self.mark_success(request)
            return redirect(request.path)

        context = self.get_context_data(estimate_form=form)
        # Don't pop success if we already consumed it — re-set false
        context["estimate_success"] = False
        return self.render_to_response(context)


class HomeView(EstimateFormMixin, TemplateView):
    template_name = "index.html"
    estimate_form_prefix = "hero"


class AboutView(EstimateFormMixin, TemplateView):
    template_name = "about.html"
    estimate_form_prefix = "about"


class ContactView(EstimateFormMixin, TemplateView):
    template_name = "contact.html"
    estimate_form_prefix = "contact"


class ServicesView(EstimateFormMixin, TemplateView):
    template_name = "services.html"
    estimate_form_prefix = "services"


class GalleryView(EstimateFormMixin, TemplateView):
    template_name = "gallery.html"
    estimate_form_prefix = "gallery"


class FaqView(EstimateFormMixin, TemplateView):
    template_name = "faq.html"
    estimate_form_prefix = "faq"


class ServiceAreasView(EstimateFormMixin, TemplateView):
    template_name = "service-areas.html"
    estimate_form_prefix = "areas"


class ServiceDetailView(EstimateFormMixin, TemplateView):
    """Placeholder service detail template until CMS services exist."""

    template_name = "service-detail.html"
    estimate_form_prefix = "service"
    estimate_form_initial = {"service": "other"}


class ServiceAreaDetailView(EstimateFormMixin, TemplateView):
    """Placeholder city detail template until CMS areas exist."""

    template_name = "service-area-detail.html"
    estimate_form_prefix = "area"
