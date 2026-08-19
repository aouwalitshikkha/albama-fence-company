from pathlib import Path

root = Path(__file__).resolve().parents[1] / "templates"
pairs = [
    ("{% url 'static_page:services' %}", "{% url 'services:home' %}"),
    ("{% url 'static_page:service_areas' %}", "{% url 'locations:home' %}"),
    ("{% url 'static_page:gallery' %}", "{% url 'projects:home' %}"),
    ("{% url 'static_page:service_detail' %}", "{% url 'services:detail' %}"),
    ("{% url 'static_page:service_area_detail' %}", "{% url 'locations:detail' %}"),
]

for path in sorted(root.rglob("*.html")):
    text = path.read_text(encoding="utf-8")
    original = text
    for old, new in pairs:
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding="utf-8")
        print(f"updated {path.relative_to(root.parent)}")
