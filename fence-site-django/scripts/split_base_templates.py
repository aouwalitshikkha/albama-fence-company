"""
Convert full-page templates into extends base.html with:
  - {% block seo_head %}  (Primary SEO + OG + Twitter + JSON-LD — unchanged)
  - {% block extra_head %} (page-only extras e.g. alternate RSS)
  - {% block extra_css %}  (e.g. ckeditor-content.css)
  - {% block content %}    (inner main markup only)
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "templates"
SKIP = {"base.html"}


def extract(html: str) -> dict[str, str]:
    # SEO block: Primary SEO through structured-data script (inclusive)
    seo_m = re.search(
        r"(<!-- Primary SEO -->.*?</script>\s*)",
        html,
        flags=re.DOTALL,
    )
    if not seo_m:
        raise ValueError("seo_head not found")

    seo_head = seo_m.group(1).rstrip() + "\n"

    # alternate RSS (page-specific)
    alt_m = re.search(
        r'(<link rel="alternate" type="application/rss\+xml"[^>]*>\s*)',
        html,
    )
    extra_head = (alt_m.group(1).rstrip() + "\n") if alt_m else ""

    # ckeditor css
    ck_m = re.search(
        r"(<link rel=\"stylesheet\" href=\"\{% static 'css/ckeditor-content\.css' %\}\" />\s*)",
        html,
    )
    extra_css = (ck_m.group(1).rstrip() + "\n") if ck_m else ""

    # main inner content
    main_m = re.search(r"<main>\s*(.*?)\s*</main>", html, flags=re.DOTALL)
    if not main_m:
        raise ValueError("main not found")
    content = main_m.group(1).rstrip() + "\n"

    return {
        "seo_head": seo_head,
        "extra_head": extra_head,
        "extra_css": extra_css,
        "content": content,
    }


def build_child(parts: dict[str, str]) -> str:
    lines = [
        "{% extends \"base.html\" %}",
        "{% load static %}",
        "",
        "{% block seo_head %}",
        parts["seo_head"].rstrip(),
        "{% endblock %}",
        "",
    ]
    if parts["extra_head"].strip():
        lines += [
            "{% block extra_head %}",
            parts["extra_head"].rstrip(),
            "{% endblock %}",
            "",
        ]
    if parts["extra_css"].strip():
        lines += [
            "{% block extra_css %}",
            parts["extra_css"].rstrip(),
            "{% endblock %}",
            "",
        ]
    lines += [
        "{% block content %}",
        parts["content"].rstrip(),
        "{% endblock %}",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    for path in sorted(ROOT.glob("*.html")):
        if path.name in SKIP:
            continue
        html = path.read_text(encoding="utf-8")
        if '{% extends "base.html" %}' in html or "{% extends 'base.html' %}" in html:
            print(f"skip (already extends): {path.name}")
            continue
        try:
            parts = extract(html)
        except ValueError as e:
            print(f"FAIL {path.name}: {e}")
            continue
        out = build_child(parts)
        path.write_text(out, encoding="utf-8", newline="\n")
        print(f"ok: {path.name} (seo {len(parts['seo_head'])} chars, content {len(parts['content'])} chars)")


if __name__ == "__main__":
    main()
