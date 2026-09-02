"""
Alabama Fence Company — REST API Documentation
===============================================

Base URL:  https://alabamafencecompany.com/api/v1/
Auth:      Token-based (DRF TokenAuthentication)
Format:    JSON (application/json)

Usage
-----
1. Get a token::

    POST /api/v1/auth/token/
    Content-Type: application/json

    {"username": "admin", "password": "your_password"}

    Response 200::

        {"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}

2. Use the token in every subsequent request::

    Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b

3. All endpoints require authentication (IsAuthenticated).
   Session auth is also accepted for the browsable API at /api/v1/.

Endpoints
---------
- GET    /api/v1/<resource>/        — list all (paginated, 50 per page)
- POST   /api/v1/<resource>/        — create
- GET    /api/v1/<resource>/<id>/   — retrieve
- PUT    /api/v1/<resource>/<id>/   — full update
- PATCH  /api/v1/<resource>/<id>/   — partial update
- DELETE /api/v1/<resource>/<id>/   — destroy

Singletons (no list/create, always pk=1):
- GET    /api/v1/<singleton>/       — retrieve
- PUT    /api/v1/<singleton>/       — full update
- PATCH  /api/v1/<singleton>/       — partial update

Pagination
----------
All list endpoints return::

    {
        "count": <total>,
        "next": "<url or null>",
        "previous": "<url or null>",
        "results": [<item>, ...]
    }

Override page size:  ?page_size=100  (max 100)
"""

import json
import sys

# ---------------------------------------------------------------------------
# Endpoint + field definitions (read from models at import time)
# ---------------------------------------------------------------------------

ENDPOINTS = {
    # ── Auth ──────────────────────────────────────────────────────────
    "auth/token/": {
        "methods": ["POST"],
        "type": "auth",
        "description": "Obtain API token. Send username + password.",
        "request": {"username": "string", "password": "string"},
        "response": {"token": "string"},
    },

    # ── Blog ──────────────────────────────────────────────────────────
    "categories/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Blog categories.",
        "fields": {
            "id": "integer (read-only)",
            "name": "string (max 100)",
            "slug": "string (max 120, unique)",
            "description": "string (optional)",
            "meta_title": "string (optional, max 255)",
            "meta_description": "string (optional, max 320)",
        },
    },
    "posts/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Blog posts.",
        "fields": {
            "id": "integer (read-only)",
            "title": "string (max 255)",
            "slug": "string (max 280, unique)",
            "body": "string (HTML — CKEditor content)",
            "image": "file (image upload, optional)",
            "category": "integer (FK to category id, nullable)",
            "status": "string (draft | published)",
            "learn_points": "string (optional, one per line)",
            "meta_title": "string (optional, max 255)",
            "meta_description": "string (optional, max 320)",
            "created_at": "datetime (read-only)",
            "updated_at": "datetime (read-only)",
        },
    },

    # ── Services ──────────────────────────────────────────────────────
    "services-page/": {
        "methods": ["GET", "PUT", "PATCH"],
        "type": "singleton",
        "description": "Services page intro section (singleton — always pk=1).",
        "fields": {
            "id": "integer (read-only)",
            "intro_heading": "string (max 160)",
            "intro_paragraph_1": "string (text)",
            "intro_paragraph_2": "string (optional, text)",
            "updated_at": "datetime (read-only)",
        },
    },
    "service-categories/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Service parent categories (Residential, Commercial, etc.).",
        "fields": {
            "id": "integer (read-only)",
            "name": "string (max 120)",
            "slug": "string (max 140, unique)",
            "short_description": "string (optional)",
            "sort_order": "integer (default 0)",
            "is_published": "boolean (default true)",
            "meta_title": "string (optional, max 255)",
            "meta_description": "string (optional, max 320)",
        },
    },
    "services/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Individual services under a category.",
        "fields": {
            "id": "integer (read-only)",
            "category": "integer (FK to service-category id)",
            "name": "string (max 120)",
            "slug": "string (max 140, unique)",
            "short_description": "string",
            "overview": "string (optional, paragraphs)",
            "best_for": "string (optional, max 255)",
            "features": "string (optional, one per line)",
            "badge": "string (optional, max 40)",
            "image": "file (image upload, optional)",
            "body": "string (optional, HTML — CKEditor content)",
            "best_for_items": "string (optional, Title | Description per line)",
            "form_service_key": "string (optional, maps to form choice)",
            "is_published": "boolean (default true)",
            "show_on_home": "boolean (default true)",
            "sort_order": "integer (default 0)",
            "meta_title": "string (optional, max 255)",
            "meta_description": "string (optional, max 320)",
            "created_at": "datetime (read-only)",
            "updated_at": "datetime (read-only)",
        },
    },
    "service-related-posts/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Through-model: link blog posts to services.",
        "fields": {
            "id": "integer (read-only)",
            "service": "integer (FK to service id)",
            "post": "integer (FK to post id)",
            "sort_order": "integer (default 0)",
        },
    },
    "service-faqs/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "FAQs shown on service detail pages.",
        "fields": {
            "id": "integer (read-only)",
            "service": "integer (FK to service id)",
            "question": "string (max 255)",
            "answer": "string (text)",
            "sort_order": "integer (default 0)",
            "is_published": "boolean (default true)",
            "open_by_default": "boolean (default false)",
            "created_at": "datetime (read-only)",
            "updated_at": "datetime (read-only)",
        },
    },

    # ── Locations ─────────────────────────────────────────────────────
    "locations/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Service area cities / regions.",
        "fields": {
            "id": "integer (read-only)",
            "name": "string (max 120)",
            "slug": "string (max 140, unique)",
            "state": "string (max 40, default 'Alabama')",
            "subtitle": "string (optional, max 200)",
            "short_description": "string",
            "body": "string (optional, HTML — CKEditor content)",
            "is_featured": "boolean (default false)",
            "is_published": "boolean (default true)",
            "sort_order": "integer (default 0)",
            "meta_title": "string (optional, max 255)",
            "meta_description": "string (optional, max 320)",
            "created_at": "datetime (read-only)",
            "updated_at": "datetime (read-only)",
        },
    },

    # ── Projects / Gallery ────────────────────────────────────────────
    "projects/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Gallery project photos.",
        "fields": {
            "id": "integer (read-only)",
            "title": "string (max 160)",
            "caption": "string (optional, max 255)",
            "image": "file (image upload, optional)",
            "is_published": "boolean (default true)",
            "show_on_home": "boolean (default true)",
            "sort_order": "integer (default 0)",
            "created_at": "datetime (read-only)",
        },
    },

    # ── Static pages ──────────────────────────────────────────────────
    "estimate-requests/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Lead / free-estimate form submissions.",
        "fields": {
            "id": "integer (read-only)",
            "name": "string (max 120)",
            "phone": "string (max 40)",
            "email": "string (optional, email)",
            "service": "string (optional, choices: wood | vinyl | chain_link | aluminum | gates | repair | other)",
            "message": "string (optional)",
            "source_page": "string (read-only, set automatically)",
            "created_at": "datetime (read-only)",
        },
    },
    "faqs/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Site-wide FAQ items.",
        "fields": {
            "id": "integer (read-only)",
            "question": "string (max 255)",
            "answer": "string (text)",
            "sort_order": "integer (default 0)",
            "is_published": "boolean (default true)",
            "open_by_default": "boolean (default false)",
            "created_at": "datetime (read-only)",
            "updated_at": "datetime (read-only)",
        },
    },
    "site-settings/": {
        "methods": ["GET", "PUT", "PATCH"],
        "type": "singleton",
        "description": "Contact details + trust stats (singleton — always pk=1).",
        "fields": {
            "id": "integer (read-only)",
            "phone": "string (max 40)",
            "phone_tel": "string (max 40, optional)",
            "email": "string (email)",
            "address": "string (text)",
            "hours": "string (text)",
            "map_url": "string (URL, optional)",
            "map_embed": "string (optional, iframe HTML)",
            "map_placeholder": "string (max 160)",
            "phone_note": "string (max 120, optional)",
            "address_note": "string (max 120, optional)",
            "stat_years": "string (max 40)",
            "stat_years_label": "string (max 80)",
            "stat_projects": "string (max 40)",
            "stat_projects_label": "string (max 80)",
            "stat_rating": "string (max 40)",
            "stat_rating_label": "string (max 80)",
            "stat_warranty": "string (max 40)",
            "stat_warranty_label": "string (max 80)",
            "updated_at": "datetime (read-only)",
        },
    },
    "testimonials/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Customer review quotes.",
        "fields": {
            "id": "integer (read-only)",
            "quote": "string (text)",
            "author_name": "string (max 120)",
            "author_location": "string (max 120, optional)",
            "is_published": "boolean (default true)",
            "sort_order": "integer (default 0)",
            "created_at": "datetime (read-only)",
        },
    },
    "why-choose-us/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Home 'Why choose us' cards.",
        "fields": {
            "id": "integer (read-only)",
            "title": "string (max 80)",
            "description": "string (max 255)",
            "sort_order": "integer (default 0)",
            "is_published": "boolean (default true)",
        },
    },
    "process-steps/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "Home 'How it works' steps.",
        "fields": {
            "id": "integer (read-only)",
            "step_number": "integer",
            "title": "string (max 80)",
            "description": "string (max 255)",
            "is_published": "boolean (default true)",
        },
    },
    "team-members/": {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
        "type": "crud",
        "description": "About page team grid.",
        "fields": {
            "id": "integer (read-only)",
            "name": "string (max 120)",
            "role": "string (max 120)",
            "bio": "string (max 255, optional)",
            "image": "file (image upload, optional)",
            "sort_order": "integer (default 0)",
            "is_published": "boolean (default true)",
        },
    },
    "about-page/": {
        "methods": ["GET", "PUT", "PATCH"],
        "type": "singleton",
        "description": "About page section headings / intros (singleton — always pk=1).",
        "fields": {
            "id": "integer (read-only)",
            "team_heading": "string (max 120)",
            "team_intro": "string (max 320, optional)",
            "specialties_heading": "string (max 120)",
            "specialties_intro": "string (max 320, optional)",
            "process_heading": "string (max 120)",
            "process_intro": "string (max 320, optional)",
            "updated_at": "datetime (read-only)",
        },
    },
}


# ---------------------------------------------------------------------------
# Example requests
# ---------------------------------------------------------------------------

EXAMPLES = """
Examples
--------

1. Get token::

    curl -X POST https://alabamafencecompany.com/api/v1/auth/token/ \\
         -H "Content-Type: application/json" \\
         -d '{"username": "admin", "password": "your_password"}'

    Response::

        {"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}

2. List all published posts::

    curl -H "Authorization: Token <token>" \\
         https://alabamafencecompany.com/api/v1/posts/

3. Create a new FAQ::

    curl -X POST https://alabamafencecompany.com/api/v1/faqs/ \\
         -H "Authorization: Token <token>" \\
         -H "Content-Type: application/json" \\
         -d '{
            "question": "How long does installation take?",
            "answer": "Most residential fences are completed in 1-3 days.",
            "sort_order": 1,
            "is_published": true
         }'

4. Update a service (PATCH — partial)::

    curl -X PATCH https://alabamafencecompany.com/api/v1/services/3/ \\
         -H "Authorization: Token <token>" \\
         -H "Content-Type: application/json" \\
         -d '{"badge": "Popular", "sort_order": 2}'

5. Delete a location::

    curl -X DELETE https://alabamafencecompany.com/api/v1/locations/5/ \\
         -H "Authorization: Token <token>"

6. Update singleton (site settings)::

    curl -X PATCH https://alabamafencecompany.com/api/v1/site-settings/ \\
         -H "Authorization: Token <token>" \\
         -H "Content-Type: application/json" \\
         -d '{"phone": "(205) 555-9999"}'

7. Upload image with a project::

    curl -X POST https://alabamafencecompany.com/api/v1/projects/ \\
         -H "Authorization: Token <token>" \\
         -F "title=New Fence in Huntsville" \\
         -F "caption=Huntsville, AL · Wood privacy" \\
         -F "image=@fence-photo.jpg"

8. Filter by query parameter (DRF built-in)::

    curl -H "Authorization: Token <token>" \\
         "https://alabamafencecompany.com/api/v1/posts/?status=published"

    curl -H "Authorization: Token <token>" \\
         "https://alabamafencecompany.com/api/v1/services/?is_published=true&show_on_home=true"
"""


# ---------------------------------------------------------------------------
# CLI — print documentation
# ---------------------------------------------------------------------------

def print_docs():
    """Print full API documentation to stdout."""
    print(__doc__)
    print("Endpoint Reference")
    print("=" * 70)

    for path, info in ENDPOINTS.items():
        url = f"/api/v1/{path}"
        methods = " | ".join(info["methods"])
        print(f"\n{url}")
        print(f"  Methods:   {methods}")
        print(f"  Type:      {info['type']}")
        print(f"  {info['description']}")

        fields = info.get("fields")
        if fields:
            print(f"  Fields:")
            for name, spec in fields.items():
                print(f"    {name:28s} {spec}")

        req = info.get("request")
        if req:
            print(f"  Request body:")
            for name, spec in req.items():
                print(f"    {name:28s} {spec}")

        resp = info.get("response")
        if resp:
            print(f"  Response body:")
            for name, spec in resp.items():
                print(f"    {name:28s} {spec}")

    print("\n" + "=" * 70)
    print(EXAMPLES)

    # Also dump JSON reference
    print("=" * 70)
    print("JSON Reference (machine-readable)")
    print("=" * 70)
    print(json.dumps(ENDPOINTS, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if "--json" in sys.argv:
        print(json.dumps(ENDPOINTS, indent=2, ensure_ascii=False))
    else:
        print_docs()
