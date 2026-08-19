from django.urls import path

from . import views

app_name = "locations"

urlpatterns = [
    path("", views.LocationListView.as_view(), name="home"),
    path("<slug:slug>/", views.LocationDetailView.as_view(), name="detail"),
]
