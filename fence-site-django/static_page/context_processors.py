"""Template context: site navigation (single source of truth for menu links)."""

from django.urls import reverse


def main_nav(request):
    """
    Build nav items with resolved URLs and active flag.
    Edit this list to change header + footer menus site-wide.
    """
    path = request.path
    # Normalize trailing slash for comparisons (Django APPEND_SLASH style)
    if len(path) > 1 and path.endswith("/"):
        path_cmp = path
    else:
        path_cmp = path if path.endswith("/") or path == "/" else path + "/"

    definitions = [
        {"label": "Home", "url_name": "static_page:home", "match": "exact"},
        {"label": "Services", "url_name": "static_page:services", "match": "prefix"},
        {"label": "Gallery", "url_name": "static_page:gallery", "match": "exact"},
        {"label": "Blog", "url_name": "blog:home", "match": "prefix"},
        {
            "label": "Service Areas",
            "url_name": "static_page:service_areas",
            "match": "prefix",
        },
        {"label": "About", "url_name": "static_page:about", "match": "exact"},
        {"label": "FAQ", "url_name": "static_page:faq", "match": "exact"},
        {"label": "Contact", "url_name": "static_page:contact", "match": "exact"},
    ]

    nav = []
    for item in definitions:
        url = reverse(item["url_name"])
        url_cmp = url if url.endswith("/") or url == "/" else url + "/"

        if item["match"] == "exact":
            active = path_cmp == url_cmp or path == url
        else:
            # prefix: /blog/ matches /blog/ and /blog/slug/
            if url in ("/", ""):
                active = path_cmp == "/"
            else:
                active = path == url or path.startswith(url)

        nav.append(
            {
                "label": item["label"],
                "url_name": item["url_name"],
                "url": url,
                "active": active,
            }
        )

    return {"main_nav": nav}
