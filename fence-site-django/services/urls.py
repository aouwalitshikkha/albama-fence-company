from django.urls import path

from . import views

app_name = "services"

urlpatterns = [
    path("", views.ServiceListView.as_view(), name="home"),
    # Category or service by slug — e.g. /services/residential-services/ or /services/wood-fencing/
    path("<slug:slug>/", views.ServiceSlugView.as_view(), name="detail"),
]
