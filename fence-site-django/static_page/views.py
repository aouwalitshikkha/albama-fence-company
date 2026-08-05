from django.views.generic import TemplateView


class HomeView(TemplateView):
    template_name = "index.html"


class AboutView(TemplateView):
    template_name = "about.html"


class ContactView(TemplateView):
    template_name = "contact.html"


class ServicesView(TemplateView):
    template_name = "services.html"


class GalleryView(TemplateView):
    template_name = "gallery.html"


class FaqView(TemplateView):
    template_name = "faq.html"


class ServiceAreasView(TemplateView):
    template_name = "service-areas.html"
