"""Template context processors for marketing / static pages."""

from .models import SiteSettings


def contact_info(request):
    """
    Expose site-wide settings in every template.

    - ``site_settings`` — full settings (contact + trust stats)
    - ``contact`` — same object (alias for phone/email/address/hours/map)
    """
    settings = SiteSettings.get_solo()
    return {
        "site_settings": settings,
        "contact": settings,
    }
