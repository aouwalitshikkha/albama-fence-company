"""Inject SEO <head> tags into all HTML pages."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://alabamafencecompany.com"
SITE_NAME = "Alabama Fence Company"
AUTHOR = "Alabama Fence Company"
OG_IMAGE = f"{SITE}/assets/og-default.jpg"
THEME = "#1b4332"

PAGES = {
    "index.html": {
        "title": "Alabama Fence Company | Fence Installation & Repair",
        "description": (
            "Quality fence installation and repair across North Alabama. "
            "Wood, vinyl, chain link, aluminum, gates. Free estimates. Licensed & insured."
        ),
        "path": "/",
        "type": "website",
    },
    "about.html": {
        "title": "About Us | Alabama Fence Company",
        "description": (
            "Meet Alabama Fence Company — local fence installers serving Huntsville, "
            "Madison, and North Alabama. Honest estimates, quality craftsmanship."
        ),
        "path": "/about.html",
        "type": "website",
    },
    "contact.html": {
        "title": "Free Estimate & Contact | Alabama Fence Company",
        "description": (
            "Request a free fence estimate in Alabama. Call, email, or send a message "
            "to Alabama Fence Company."
        ),
        "path": "/contact.html",
        "type": "website",
    },
    "services.html": {
        "title": "Fencing Services | Alabama Fence Company",
        "description": (
            "Wood, vinyl, chain link, aluminum, privacy, gates, repair, and commercial "
            "fencing in Alabama. Free estimates."
        ),
        "path": "/services.html",
        "type": "website",
    },
    "service-detail.html": {
        "title": "Custom Fencing Solutions | Alabama Fence Company",
        "description": (
            "Custom fence installation in Alabama. Free estimates. Quality materials "
            "and professional install."
        ),
        "path": "/service-detail.html",
        "type": "article",
    },
    "service-areas.html": {
        "title": "Service Areas | Alabama Fence Company",
        "description": (
            "Fence installation serving Huntsville, Madison, Decatur, Athens, and "
            "North Alabama. Free estimates."
        ),
        "path": "/service-areas.html",
        "type": "website",
    },
    "service-area-detail.html": {
        "title": "Fence Installation in Huntsville, AL | Alabama Fence Company",
        "description": (
            "Professional fence installation and repair in Huntsville, AL. Free estimates "
            "for homeowners and businesses."
        ),
        "path": "/service-area-detail.html",
        "type": "website",
    },
    "gallery.html": {
        "title": "Project Gallery | Alabama Fence Company",
        "description": (
            "View fence installation projects from Alabama Fence Company. Privacy, vinyl, "
            "chain link, gates, and more."
        ),
        "path": "/gallery.html",
        "type": "website",
    },
    "blog.html": {
        "title": "Fence Tips & Blog | Alabama Fence Company",
        "description": (
            "Fence installation tips, material guides, and local advice from Alabama Fence Company."
        ),
        "path": "/blog.html",
        "type": "website",
    },
    "faq.html": {
        "title": "FAQ | Alabama Fence Company",
        "description": (
            "Frequently asked questions about fence installation, costs, timelines, permits, "
            "and repairs in Alabama. Free estimates."
        ),
        "path": "/faq.html",
        "type": "website",
    },
    "blog-detail.html": {
        "title": "How to Prepare for Fence Installation | Alabama Fence Company",
        "description": (
            "Steps to prepare for fence installation in Alabama: property lines, utilities, "
            "yard prep, and what to expect."
        ),
        "path": "/blog-detail.html",
        "type": "article",
        "published": "2025-05-28T08:00:00+00:00",
        "modified": "2025-05-28T08:00:00+00:00",
        "reading": "5 minutes",
    },
}


def build_ld(page: str, meta: dict) -> str:
    url = SITE + meta["path"]
    if page == "index.html":
        data = {
            "@context": "https://schema.org",
            "@type": "HomeAndConstructionBusiness",
            "name": SITE_NAME,
            "url": SITE,
            "image": OG_IMAGE,
            "description": meta["description"],
            "telephone": "+1-205-555-0199",
            "email": "info@alabamafencecompany.com",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "123 Placeholder Rd",
                "addressLocality": "Huntsville",
                "addressRegion": "AL",
                "postalCode": "35801",
                "addressCountry": "US",
            },
            "areaServed": "North Alabama",
            "priceRange": "$$",
            "openingHoursSpecification": {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday",
                    "Saturday",
                ],
                "opens": "08:00",
                "closes": "18:00",
            },
        }
    elif page == "blog-detail.html":
        data = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": meta["title"],
            "description": meta["description"],
            "image": OG_IMAGE,
            "datePublished": meta.get("published"),
            "dateModified": meta.get("modified"),
            "author": {"@type": "Organization", "name": SITE_NAME},
            "publisher": {
                "@type": "Organization",
                "name": SITE_NAME,
                "logo": {
                    "@type": "ImageObject",
                    "url": f"{SITE}/assets/favicon.svg",
                },
            },
            "mainEntityOfPage": url,
        }
    elif page == "service-detail.html":
        data = {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": "Custom Fence Installation",
            "description": meta["description"],
            "provider": {
                "@type": "HomeAndConstructionBusiness",
                "name": SITE_NAME,
                "url": SITE,
            },
            "areaServed": "Alabama",
            "url": url,
        }
    elif page == "service-area-detail.html":
        data = {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": "Fence Installation in Huntsville, AL",
            "description": meta["description"],
            "provider": {
                "@type": "HomeAndConstructionBusiness",
                "name": SITE_NAME,
                "url": SITE,
            },
            "areaServed": {"@type": "City", "name": "Huntsville"},
            "url": url,
        }
    elif page == "contact.html":
        data = {
            "@context": "https://schema.org",
            "@type": "ContactPage",
            "name": meta["title"],
            "description": meta["description"],
            "url": url,
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE},
        }
    elif page == "faq.html":
        data = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "name": meta["title"],
            "description": meta["description"],
            "url": url,
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "What types of fences do you install?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "We install wood, vinyl, aluminum, ornamental, and chain-link fences for residential and commercial properties.",
                    },
                },
                {
                    "@type": "Question",
                    "name": "Do you offer free estimates?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Yes. Free estimates are available for most projects. Call or use the form on our website.",
                    },
                },
                {
                    "@type": "Question",
                    "name": "How long does fence installation usually take?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Most residential installs take about one to three days depending on length, material, terrain, and weather.",
                    },
                },
            ],
        }
    else:
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": meta["title"],
            "description": meta["description"],
            "url": url,
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE},
        }
    return json.dumps(data, indent=2, ensure_ascii=False)


def seo_block(page: str, meta: dict) -> str:
    url = SITE + meta["path"]
    og_type = meta["type"]
    title = meta["title"]
    desc = meta["description"]
    ld = build_ld(page, meta)

    article_extra = ""
    twitter_extra = ""
    if og_type == "article":
        if meta.get("published"):
            article_extra += (
                f'\n    <meta property="article:published_time" content="{meta["published"]}" />'
            )
        if meta.get("modified"):
            article_extra += (
                f'\n    <meta property="article:modified_time" content="{meta["modified"]}" />'
            )
        article_extra += (
            '\n    <meta property="article:publisher" content="https://www.facebook.com/" />'
        )
        if meta.get("reading"):
            twitter_extra = f"""
    <meta name="twitter:label1" content="Written by" />
    <meta name="twitter:data1" content="{AUTHOR}" />
    <meta name="twitter:label2" content="Est. reading time" />
    <meta name="twitter:data2" content="{meta["reading"]}" />"""

    rss = ""
    if page in ("blog.html", "blog-detail.html", "index.html"):
        rss = f"""
    <link rel="alternate" type="application/rss+xml" title="{SITE_NAME} Blog Feed" href="{SITE}/blog.html" />"""

    return f"""    <meta charset="UTF-8" />
    <meta http-equiv="X-UA-Compatible" content="IE=edge" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <!-- Favicons & PWA -->
    <link rel="icon" href="assets/favicon.svg" type="image/svg+xml" />
    <link rel="apple-touch-icon" href="assets/favicon.svg" />
    <link rel="manifest" href="site.webmanifest" />
    <meta name="theme-color" content="{THEME}" />
    <meta name="theme-color" media="(prefers-color-scheme: light)" content="{THEME}" />
    <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0d1b12" />
    <meta name="color-scheme" content="light" />
    <meta name="msapplication-TileColor" content="{THEME}" />

    <!-- Primary SEO -->
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta name="author" content="{AUTHOR}" />
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <meta name="googlebot" content="index, follow" />
    <link rel="canonical" href="{url}" />

    <!-- Open Graph -->
    <meta property="og:locale" content="en_US" />
    <meta property="og:type" content="{og_type}" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:site_name" content="{SITE_NAME}" />
    <meta property="og:image" content="{OG_IMAGE}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{SITE_NAME}" />
    <meta property="og:image:type" content="image/jpeg" />{article_extra}

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title}" />
    <meta name="twitter:description" content="{desc}" />
    <meta name="twitter:image" content="{OG_IMAGE}" />
    <meta name="twitter:site" content="@alabamafenceco" />
    <meta name="twitter:creator" content="@alabamafenceco" />{twitter_extra}

    <!-- Structured data -->
    <script type="application/ld+json">
{ld}
    </script>

    <!-- Performance hints -->
    <link rel="dns-prefetch" href="//cdn.jsdelivr.net" />
    <link rel="dns-prefetch" href="//fonts.googleapis.com" />
    <link rel="dns-prefetch" href="//fonts.gstatic.com" />
    <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />{rss}
"""


KEEP_PATTERNS = [
    r'<script src="https://cdn\.jsdelivr\.net/npm/@tailwindcss/browser@4"></script>',
    r'<style type="text/tailwindcss">[\s\S]*?</style>',
    r'<link rel="stylesheet" href="css/site\.css"\s*/>',
    r'<link rel="stylesheet" href="css/ckeditor-content\.css"\s*/>',
    r'<link\s+href="https://fonts\.googleapis\.com/css2\?family=Inter[^"]+"\s+rel="stylesheet"\s*/>',
]


def main() -> None:
    for page, meta in PAGES.items():
        path = ROOT / page
        text = path.read_text(encoding="utf-8")
        m = re.search(r"<head>\s*([\s\S]*?)\s*</head>", text, re.I)
        if not m:
            print("no head:", page)
            continue
        old_head = m.group(1)
        keep_parts = []
        for pat in KEEP_PATTERNS:
            km = re.search(pat, old_head)
            if km and km.group(0) not in keep_parts:
                keep_parts.append(km.group(0))
        new_head = seo_block(page, meta) + "\n    " + "\n    ".join(keep_parts) + "\n"
        new_text = text[: m.start()] + "<head>\n" + new_head + "</head>" + text[m.end() :]
        path.write_text(new_text, encoding="utf-8")
        print("updated", page)


if __name__ == "__main__":
    main()
