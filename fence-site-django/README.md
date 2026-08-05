# Fence Site Django

Django backend for **Alabama Fence Company** — project `config`, app `blog`.

## Setup

```powershell
cd fence-site-django
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Blog list API-style route: `/blog/` (views ready; add templates when designing)
- Blog detail: `/blog/<slug>/`
- Admin: `/admin/`

## Apps

| Package | Role |
|---------|------|
| `config` | Project settings, root URLs |
| `blog` | Post/Category models, list + detail views |

## Models

- **Category** — name, slug, description, meta_title, meta_description  
- **Post** — title, slug, body (`ckeditor.fields.RichTextField`), image, status, learn_points, SEO, `created_at` / `updated_at`  
- Author is hardcoded in the frontend when you add templates  
- Read time is calculated from body word count (~200 wpm)  

Publish posts in admin with status **Published**.

## Static & media

```python
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```
