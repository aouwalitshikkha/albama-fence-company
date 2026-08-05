"""Rewrite template static paths to Django {% static %} tags."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
templates = ROOT / "templates"

replacements = [
    (r'href="assets/favicon.svg"', 'href="{% static \'assets/favicon.svg\' %}"'),
    (r'href="site.webmanifest"', 'href="{% static \'site.webmanifest\' %}"'),
    (r'href="css/main.css"', 'href="{% static \'css/main.css\' %}"'),
    (r'href="css/site.css"', 'href="{% static \'css/site.css\' %}"'),
    (r'href="css/ckeditor-content.css"', 'href="{% static \'css/ckeditor-content.css\' %}"'),
    (r'src="js/main.js"', 'src="{% static \'js/main.js\' %}"'),
]

for path in sorted(templates.glob("*.html")):
    text = path.read_text(encoding="utf-8")
    original = text
    if "{% load static %}" not in text:
        text = re.sub(
            r"(<head[^>]*>)",
            r"\1\n    {% load static %}",
            text,
            count=1,
            flags=re.I,
        )
    for pat, rep in replacements:
        text = re.sub(pat, rep, text)
    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"updated: {path.name}")
    else:
        print(f"unchanged: {path.name}")
