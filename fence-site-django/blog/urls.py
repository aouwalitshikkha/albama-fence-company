from django.urls import path

from .views import BlogDetailView, BlogHomeView

app_name = "blog"

urlpatterns = [
    # /blog/
    path("", BlogHomeView.as_view(), name="home"),
    # /blog/<slug>/
    path("<slug:slug>/", BlogDetailView.as_view(), name="detail"),
]
