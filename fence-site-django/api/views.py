from rest_framework import generics, viewsets

from blog.models import Category, Post
from locations.models import Location
from projects.models import Project
from services.models import (
    Service,
    ServiceCategory,
    ServiceFAQ,
    ServiceRelatedPost,
    ServicesPage,
)
from static_page.models import (
    AboutPage,
    EstimateRequest,
    FAQ,
    ProcessStep,
    SiteSettings,
    TeamMember,
    Testimonial,
    WhyChooseUs,
)

from .serializers import (
    AboutPageSerializer,
    CategorySerializer,
    EstimateRequestSerializer,
    FAQSerializer,
    LocationSerializer,
    PostSerializer,
    ProcessStepSerializer,
    ProjectSerializer,
    ServiceCategorySerializer,
    ServiceFAQSerializer,
    ServiceRelatedPostSerializer,
    ServicesPageSerializer,
    ServiceSerializer,
    SiteSettingsSerializer,
    TeamMemberSerializer,
    TestimonialSerializer,
    WhyChooseUsSerializer,
)


# ---------------------------------------------------------------------------
# Helper: always returns pk=1 for singleton models
# ---------------------------------------------------------------------------

class SingletonMixin:
    def get_object(self):
        cls = self.get_queryset().model
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------

class ServicesPageView(SingletonMixin, generics.RetrieveUpdateAPIView):
    queryset = ServicesPage.objects.all()
    serializer_class = ServicesPageSerializer


class ServiceCategoryViewSet(viewsets.ModelViewSet):
    queryset = ServiceCategory.objects.all()
    serializer_class = ServiceCategorySerializer


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer


class ServiceRelatedPostViewSet(viewsets.ModelViewSet):
    queryset = ServiceRelatedPost.objects.all()
    serializer_class = ServiceRelatedPostSerializer


class ServiceFAQViewSet(viewsets.ModelViewSet):
    queryset = ServiceFAQ.objects.all()
    serializer_class = ServiceFAQSerializer


# ---------------------------------------------------------------------------
# Locations
# ---------------------------------------------------------------------------

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer


# ---------------------------------------------------------------------------
# Projects
# ---------------------------------------------------------------------------

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


# ---------------------------------------------------------------------------
# Static pages
# ---------------------------------------------------------------------------

class EstimateRequestViewSet(viewsets.ModelViewSet):
    queryset = EstimateRequest.objects.all()
    serializer_class = EstimateRequestSerializer


class FAQViewSet(viewsets.ModelViewSet):
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer


class SiteSettingsView(SingletonMixin, generics.RetrieveUpdateAPIView):
    queryset = SiteSettings.objects.all()
    serializer_class = SiteSettingsSerializer


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class WhyChooseUsViewSet(viewsets.ModelViewSet):
    queryset = WhyChooseUs.objects.all()
    serializer_class = WhyChooseUsSerializer


class ProcessStepViewSet(viewsets.ModelViewSet):
    queryset = ProcessStep.objects.all()
    serializer_class = ProcessStepSerializer


class TeamMemberViewSet(viewsets.ModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer


class AboutPageView(SingletonMixin, generics.RetrieveUpdateAPIView):
    queryset = AboutPage.objects.all()
    serializer_class = AboutPageSerializer
