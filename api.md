# Alabama Fence Company — REST API Documentation

Complete reference for the `alabamafencecompany.com` API.

- **Base URL:** `https://alabamafencecompany.com/api/v1/`
- **Auth:** DRF `TokenAuthentication` (also `SessionAuthentication` for the browsable API)
- **Format:** JSON (`application/json`)
- **Permission:** `IsAuthenticated` — every endpoint requires a valid token (or admin session)

---

## 1. Authentication

### 1.1 Get a token

```bash
curl -X POST https://alabamafencecompany.com/api/v1/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "your_user", "password": "your_password"}'
```

Response `200`:

```json
{ "token": "e14db67b28cfd72b647b1c1616dfdc7bca8dd2ca" }
```

### 1.2 Use the token

Send it as a header on every request:

```
Authorization: Token <token>
```

---

## 2. Pagination

All list endpoints are paginated (DRF `PageNumberPagination`, page size 50).

```json
{
  "count": 120,
  "next": "https://alabamafencecompany.com/api/v1/posts/?page=2",
  "previous": null,
  "results": [ /* ... */ ]
}
```

- Navigate with `?page=<n>`.
- Override page size with `?page_size=<n>` (max 100).

---

## 3. Common patterns

| Pattern | Endpoint shape | Example |
|---------|----------------|---------|
| CRUD resource | `/api/v1/<resource>/` | `/api/v1/posts/` |
| Detail | `/api/v1/<resource>/<id>/` | `/api/v1/posts/7/` |
| Singleton | `/api/v1/<singleton>/` | `/api/v1/site-settings/` |

CRUD resources support: `GET` (list), `POST` (create), `GET` (retrieve), `PUT` (replace), `PATCH` (partial update), `DELETE`.

Singletons support only `GET`, `PUT`, `PATCH` (always `pk=1`, no list/create/delete).

---

## 4. Endpoint index

| # | Endpoint | Type | Description |
|---|----------|------|-------------|
| 1 | `/auth/token/` | auth | Obtain API token |
| 2 | `/categories/` | crud | Blog categories |
| 3 | `/posts/` | crud | Blog posts |
| 4 | `/services-page/` | singleton | `/services/` intro copy |
| 5 | `/service-categories/` | crud | Service parent categories |
| 6 | `/services/` | crud | Individual services |
| 7 | `/service-related-posts/` | crud | Link blog posts to services |
| 8 | `/service-faqs/` | crud | FAQs on service pages |
| 9 | `/locations/` | crud | Service-area cities |
| 10 | `/projects/` | crud | Gallery photos |
| 11 | `/estimate-requests/` | crud | Lead form submissions |
| 12 | `/faqs/` | crud | Site-wide FAQ items |
| 13 | `/site-settings/` | singleton | Contact info + trust stats |
| 14 | `/testimonials/` | crud | Customer reviews |
| 15 | `/why-choose-us/` | crud | Home "Why choose us" cards |
| 16 | `/process-steps/` | crud | Home "How it works" steps |
| 17 | `/team-members/` | crud | About team grid |
| 18 | `/about-page/` | singleton | About section copy |

---

## 5. Field reference

### 5.1 Blog

#### `/categories/` — `categories/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `name` | string (max 100) | |
| `slug` | string (max 120, unique) | auto-generated if blank |
| `description` | string | optional |
| `meta_title` | string (max 255) | optional SEO title |
| `meta_description` | string (max 320) | optional |

#### `/posts/` — `posts/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `title` | string (max 255) | |
| `slug` | string (max 280, unique) | auto-generated if blank |
| `body` | string (HTML) | CKEditor content |
| `image` | file | optional image upload |
| `category` | integer | FK → category id, nullable |
| `status` | string | `draft` \| `published` |
| `learn_points` | string | optional, one per line |
| `meta_title` | string (max 255) | optional |
| `meta_description` | string (max 320) | optional |
| `created_at` | datetime | read-only |
| `updated_at` | datetime | read-only |

### 5.2 Services

#### `/services-page/` — singleton

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `intro_heading` | string (max 160) | |
| `intro_paragraph_1` | string | |
| `intro_paragraph_2` | string | optional |
| `updated_at` | datetime | read-only |

#### `/service-categories/` — `service-categories/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `name` | string (max 120) | |
| `slug` | string (max 140, unique) | auto-generated if blank |
| `short_description` | string | optional |
| `sort_order` | integer | default 0 |
| `is_published` | boolean | default true |
| `meta_title` | string (max 255) | optional |
| `meta_description` | string (max 320) | optional |

#### `/services/` — `services/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `category` | integer | FK → service-category id (required) |
| `name` | string (max 120) | |
| `slug` | string (max 140, unique) | auto-generated if blank |
| `short_description` | string | |
| `overview` | string | optional, blank line = new paragraph |
| `best_for` | string (max 255) | optional |
| `features` | string | optional, one per line |
| `badge` | string (max 40) | optional |
| `image` | file | optional image upload |
| `body` | string (HTML) | optional CKEditor content |
| `best_for_items` | string | optional, `Title \| Description` per line |
| `form_service_key` | string (max 40) | optional, maps to form choice |
| `is_published` | boolean | default true |
| `show_on_home` | boolean | default true |
| `sort_order` | integer | default 0 |
| `meta_title` | string (max 255) | optional |
| `meta_description` | string (max 320) | optional |
| `created_at` | datetime | read-only |
| `updated_at` | datetime | read-only |

#### `/service-related-posts/` — `service-related-posts/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `service` | integer | FK → service id |
| `post` | integer | FK → post id |
| `sort_order` | integer | default 0 |

#### `/service-faqs/` — `service-faqs/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `service` | integer | FK → service id |
| `question` | string (max 255) | |
| `answer` | string | |
| `sort_order` | integer | default 0 |
| `is_published` | boolean | default true |
| `open_by_default` | boolean | default false |
| `created_at` | datetime | read-only |
| `updated_at` | datetime | read-only |

### 5.3 Locations

#### `/locations/` — `locations/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `name` | string (max 120) | city name |
| `slug` | string (max 140, unique) | auto-generated if blank |
| `state` | string (max 40) | default `Alabama` |
| `subtitle` | string (max 200) | optional |
| `short_description` | string | |
| `body` | string (HTML) | optional CKEditor content |
| `is_featured` | boolean | default false |
| `is_published` | boolean | default true |
| `sort_order` | integer | default 0 |
| `meta_title` | string (max 255) | optional |
| `meta_description` | string (max 320) | optional |
| `created_at` | datetime | read-only |
| `updated_at` | datetime | read-only |

### 5.4 Projects (gallery)

#### `/projects/` — `projects/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `title` | string (max 160) | |
| `caption` | string (max 255) | optional |
| `image` | file | optional image upload |
| `is_published` | boolean | default true |
| `show_on_home` | boolean | default true |
| `sort_order` | integer | default 0 |
| `created_at` | datetime | read-only |

### 5.5 Static pages

#### `/estimate-requests/` — `estimate-requests/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `name` | string (max 120) | |
| `phone` | string (max 40) | |
| `email` | string | optional |
| `service` | string | `wood` \| `vinyl` \| `chain_link` \| `aluminum` \| `gates` \| `repair` \| `other` |
| `message` | string | optional |
| `source_page` | string | read-only (set automatically) |
| `created_at` | datetime | read-only |

#### `/faqs/` — `faqs/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `question` | string (max 255) | |
| `answer` | string | |
| `sort_order` | integer | default 0 |
| `is_published` | boolean | default true |
| `open_by_default` | boolean | default false |
| `created_at` | datetime | read-only |
| `updated_at` | datetime | read-only |

#### `/site-settings/` — singleton

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `phone` | string (max 40) | |
| `phone_tel` | string (max 40) | `tel:` link value, auto-built if empty |
| `email` | string | |
| `address` | string | one line per row |
| `hours` | string | one line per row |
| `map_url` | string (URL) | optional |
| `map_embed` | string | optional iframe HTML |
| `map_placeholder` | string (max 160) | |
| `phone_note` | string (max 120) | optional |
| `address_note` | string (max 120) | optional |
| `stat_years` / `stat_years_label` | string (max 40 / 80) | |
| `stat_projects` / `stat_projects_label` | string (max 40 / 80) | |
| `stat_rating` / `stat_rating_label` | string (max 40 / 80) | |
| `stat_warranty` / `stat_warranty_label` | string (max 40 / 80) | |
| `updated_at` | datetime | read-only |

#### `/testimonials/` — `testimonials/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `quote` | string | |
| `author_name` | string (max 120) | |
| `author_location` | string (max 120) | optional |
| `is_published` | boolean | default true |
| `sort_order` | integer | default 0 |
| `created_at` | datetime | read-only |

#### `/why-choose-us/` — `why-choose-us/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `title` | string (max 80) | |
| `description` | string (max 255) | |
| `sort_order` | integer | default 0 |
| `is_published` | boolean | default true |

#### `/process-steps/` — `process-steps/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `step_number` | integer | |
| `title` | string (max 80) | |
| `description` | string (max 255) | |
| `is_published` | boolean | default true |

#### `/team-members/` — `team-members/`

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `name` | string (max 120) | |
| `role` | string (max 120) | |
| `bio` | string (max 255) | optional |
| `image` | file | optional image upload |
| `sort_order` | integer | default 0 |
| `is_published` | boolean | default true |

#### `/about-page/` — singleton

| Field | Type | Notes |
|-------|------|-------|
| `id` | integer | read-only |
| `team_heading` | string (max 120) | |
| `team_intro` | string (max 320) | optional |
| `specialties_heading` | string (max 120) | |
| `specialties_intro` | string (max 320) | optional |
| `process_heading` | string (max 120) | |
| `process_intro` | string (max 320) | optional |
| `updated_at` | datetime | read-only |

---

## 6. Examples

### 6.1 Get token

```bash
curl -X POST https://alabamafencecompany.com/api/v1/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "your_password"}'
```

### 6.2 List posts

```bash
curl -H "Authorization: Token <token>" \
  https://alabamafencecompany.com/api/v1/posts/
```

### 6.3 Create a blog category

```bash
curl -X POST https://alabamafencecompany.com/api/v1/categories/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"name": "Fence Care", "slug": "fence-care", "description": "Maintenance guides"}'
```

### 6.4 Create a published post

```bash
curl -X POST https://alabamafencecompany.com/api/v1/posts/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{
        "title": "How to Stain a Wood Fence",
        "slug": "how-to-stain-wood-fence",
        "body": "<p>Intro paragraph...</p>",
        "category": 1,
        "status": "published",
        "learn_points": "Pick a dry day\nUse a quality stain"
      }'
```

### 6.5 Create a service category + service

```bash
curl -X POST https://alabamafencecompany.com/api/v1/service-categories/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"name": "Residential", "slug": "residential", "short_description": "Home fencing"}'

curl -X POST https://alabamafencecompany.com/api/v1/services/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{
        "category": 1,
        "name": "Wood Fencing",
        "slug": "wood-fencing",
        "short_description": "Classic privacy",
        "overview": "Paragraph one.\n\nParagraph two.",
        "features": "High privacy\nStainable",
        "form_service_key": "wood",
        "is_published": true,
        "show_on_home": true
      }'
```

### 6.6 Create a location

```bash
curl -X POST https://alabamafencecompany.com/api/v1/locations/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{
        "name": "Huntsville",
        "slug": "huntsville",
        "state": "Alabama",
        "short_description": "Fence installation in Huntsville, AL.",
        "is_featured": true,
        "is_published": true
      }'
```

### 6.7 Upload a project image (multipart)

```bash
curl -X POST https://alabamafencecompany.com/api/v1/projects/ \
  -H "Authorization: Token <token>" \
  -F "title=Backyard Privacy Fence" \
  -F "caption=Huntsville, AL - Wood privacy" \
  -F "image=@/path/to/fence-photo.jpg"
```

### 6.8 Create an FAQ

```bash
curl -X POST https://alabamafencecompany.com/api/v1/faqs/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"question": "How long does installation take?", "answer": "1-3 days", "sort_order": 1}'
```

### 6.9 Update site settings (singleton, PATCH)

```bash
curl -X PATCH https://alabamafencecompany.com/api/v1/site-settings/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"phone": "(256) 555-0147", "email": "info@alabamafencecompany.com"}'
```

### 6.10 Update a service (partial)

```bash
curl -X PATCH https://alabamafencecompany.com/api/v1/services/3/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"badge": "Popular", "sort_order": 2}'
```

### 6.11 Delete a location

```bash
curl -X DELETE https://alabamafencecompany.com/api/v1/locations/5/ \
  -H "Authorization: Token <token>"
```

### 6.12 Filter by query parameter (DRF built-in)

```bash
curl -H "Authorization: Token <token>" \
  "https://alabamafencecompany.com/api/v1/posts/?status=published"

curl -H "Authorization: Token <token>" \
  "https://alabamafencecompany.com/api/v1/services/?is_published=true&show_on_home=true"
```

---

## 7. Errors

- `401 Unauthorized` — missing or invalid token.
- `404 Not Found` — resource does not exist.
- `400 Bad Request` — validation error; the body lists field errors:

```json
{ "slug": ["categories with this slug already exists."] }
```
