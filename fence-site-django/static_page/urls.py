from django.urls import path

from . import views

app_name = "static_page"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("services/", views.ServicesView.as_view(), name="services"),
    path(
        "services/detail/",
        views.ServiceDetailView.as_view(),
        name="service_detail",
    ),
    path("gallery/", views.GalleryView.as_view(), name="gallery"),
    path("faq/", views.FaqView.as_view(), name="faq"),
    path("service-areas/", views.ServiceAreasView.as_view(), name="service_areas"),
    path(
        "service-areas/detail/",
        views.ServiceAreaDetailView.as_view(),
        name="service_area_detail",
    ),
]
