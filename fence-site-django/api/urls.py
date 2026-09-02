from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import ObtainAuthToken

from . import views

router = DefaultRouter()
router.register("categories", views.CategoryViewSet)
router.register("posts", views.PostViewSet)
router.register("service-categories", views.ServiceCategoryViewSet)
router.register("services", views.ServiceViewSet)
router.register("service-related-posts", views.ServiceRelatedPostViewSet)
router.register("service-faqs", views.ServiceFAQViewSet)
router.register("locations", views.LocationViewSet)
router.register("projects", views.ProjectViewSet)
router.register("estimate-requests", views.EstimateRequestViewSet)
router.register("faqs", views.FAQViewSet)
router.register("testimonials", views.TestimonialViewSet)
router.register("why-choose-us", views.WhyChooseUsViewSet)
router.register("process-steps", views.ProcessStepViewSet)
router.register("team-members", views.TeamMemberViewSet)

urlpatterns = [
    # Token auth
    path("auth/token/", ObtainAuthToken.as_view(), name="api-token"),
    # Singleton endpoints (no list/create — always pk=1)
    path("services-page/", views.ServicesPageView.as_view(), name="services-page"),
    path("site-settings/", views.SiteSettingsView.as_view(), name="site-settings"),
    path("about-page/", views.AboutPageView.as_view(), name="about-page"),
    # All router-generated CRUD routes
    path("", include(router.urls)),
]
