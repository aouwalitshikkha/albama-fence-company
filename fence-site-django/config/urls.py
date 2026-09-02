"""
URL configuration for config project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("api.urls")),
    path("blog/", include("blog.urls")),
    path("services/", include("services.urls")),
    path("service-areas/", include("locations.urls")),
    path("gallery/", include("projects.urls")),
    # Marketing / static pages (home, about, contact, FAQ)
    path("", include("static_page.urls")),
]

# Serve media + project static assets in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    if settings.STATICFILES_DIRS:
        urlpatterns += static(
            settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0]
        )
