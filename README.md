# Alabama Fence Company — HTML Template

Static multi-page HTML site for **alabamafencecompany.com**.

All content is **placeholder**. Text logo. Demo phone: **(205) 555-0199**.

## Pages (lean set)

| File | Purpose |
|------|---------|
| `index.html` | Home — hero, estimate form, services preview, trust, gallery teaser |
| `services.html` | All services overview + cards |
| `service-detail.html` | Single service detail **template** (CKEditor body) |
| `service-area-detail.html` | Single city/area detail **template** (demo: Huntsville) |
| `blog.html` | Blog listing (featured + grid + pagination) |
| `blog-detail.html` | Single post template (CKEditor body) |
| `faq.html` | FAQ page with accordion + estimate form |
| `gallery.html` | Project photo placeholders |
| `service-areas.html` | City list for local SEO |
| `about.html` | Company story placeholders |
| `contact.html` | Free estimate form + contact info |

## Stack

- Plain HTML pages
- **Tailwind CSS v4 via CLI** (not CDN)
- Brand tokens in `src/css/input.css` → built to `css/main.css`
- `css/site.css` + `js/main.js` for menu, year, demo form
- SEO head tags on every page (canonical, Open Graph, Twitter, JSON-LD)

### Tailwind CLI

```powershell
npm install
npm run build:css    # one-shot → css/main.css
npm run watch:css    # rebuild while editing HTML
npm start            # local server :3000
```

| Path | Role |
|------|------|
| `src/css/input.css` | Source (`@import "tailwindcss"` + `@theme` brand colors) |
| `css/main.css` | Built stylesheet linked on every page |
| `css/site.css` | Extra non-utility styles |
| `css/ckeditor-content.css` | Article/CKEditor body styles |

### SEO / head tags

Each page includes relevant tags from [important SEO head tags](https://github.com/aouwalitshikkha/important-tags-for-seo-in-html-head/blob/main/main.html):

- charset, X-UA-Compatible, viewport
- favicon / apple-touch-icon / webmanifest / theme-color
- title, description, author, robots, canonical
- Open Graph + Twitter Card
- JSON-LD structured data (business, WebPage, Service, BlogPosting, ContactPage)
- dns-prefetch / preconnect
- RSS alternate on home + blog pages

Regenerate heads after content changes:

```bash
python scripts/inject_seo_heads.py
```

Replace `assets/og-default.jpg` with a real 1200×630 social share image when available (path is already referenced in meta tags).

## View locally

Open `index.html` in a browser, or serve the folder:

```bash
npx serve .
```

## Later (dynamic)

This layout is intentionally simple so you can convert pages into CMS/templates and generate service or city pages dynamically.

## Git

Always commit changes. Initial scaffold is committed as the HTML-only baseline.
