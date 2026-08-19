# Fence Site Django

Django backend for **Alabama Fence Company** — project `config`, apps `blog` + `static_page`.

## Setup

```powershell
cd fence-site-django
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_blog
python manage.py seed_faqs
python manage.py runserver
```

| URL | Purpose |
|-----|---------|
| `/` | Marketing home (latest posts teaser) |
| `/blog/` | Blog list (filter `?category=slug`, paginated) |
| `/blog/<slug>/` | Blog post detail |
| `/admin/` | Manage posts, FAQs, site settings, leads |

## Apps

| Package | Role |
|---------|------|
| `config` | Project settings, root URLs |
| `blog` | Category/Post models, list + detail |
| `services` | Service model, `/services/` list + detail |
| `locations` | Location model, `/service-areas/` list + detail |
| `projects` | Project (gallery) model, `/gallery/` |
| `static_page` | Home/about/contact/FAQ, estimate form, site settings |

## Blog models

- **Category** — name, slug, description, SEO  
- **Post** — title, slug, body (CKEditor), image, status, learn_points, SEO, timestamps  
- Author is hardcoded as “Alabama Fence Company” in templates  
- Read time is calculated from body word count (~200 wpm)  
- Excerpt is derived from body (or meta description for SEO)

Publish posts in admin with status **Published**.

## Static & media

```python
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```
