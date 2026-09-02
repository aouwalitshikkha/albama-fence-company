from rest_framework import serializers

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


# ---------------------------------------------------------------------------
# Blog
# ---------------------------------------------------------------------------

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = "__all__"


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------

class ServicesPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServicesPage
        fields = "__all__"


class ServiceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCategory
        fields = "__all__"


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = "__all__"


class ServiceRelatedPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRelatedPost
        fields = "__all__"


class ServiceFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceFAQ
        fields = "__all__"


# ---------------------------------------------------------------------------
# Locations
# ---------------------------------------------------------------------------

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = "__all__"


# ---------------------------------------------------------------------------
# Projects
# ---------------------------------------------------------------------------

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"


# ---------------------------------------------------------------------------
# Static pages
# ---------------------------------------------------------------------------

class EstimateRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateRequest
        fields = "__all__"
        read_only_fields = ["source_page", "created_at"]


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = "__all__"


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = "__all__"


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = "__all__"


class WhyChooseUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = WhyChooseUs
        fields = "__all__"


class ProcessStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcessStep
        fields = "__all__"


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = "__all__"


class AboutPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutPage
        fields = "__all__"
