"""
Convert full-page templates into extends base.html with:
  - {% block seo_head %}  (SEO meta + optional page CSS e.g. ckeditor)
  - {% block content %}    (inner main markup only)
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "templates"
SKIP = {"base.html"}


def extract(html: str) -> dict[str, str]:
    # SEO block: Primary SEO through Twitter / RSS / page CSS before performance
    seo_m = re.search(
        r"(<!-- Primary SEO -->.*?)(?=\n\s*<!-- Performance|</head>)",
        html,
        flags=re.DOTALL,
    )
    if not seo_m:
        raise ValueError("seo_head not found")

    seo_head = seo_m.group(1).rstrip() + "\n"

    main_m = re.search(r"<main>\s*(.*?)\s*</main>", html, flags=re.DOTALL)
    if not main_m:
        raise ValueError("main not found")
    content = main_m.group(1).rstrip() + "\n"

    return {
        "seo_head": seo_head,
        "content": content,
    }


def build_child(parts: dict[str, str]) -> str:
    return "\n".join(
        [
            '{% extends "base.html" %}',
            "{% load static %}",
            "",
            "{% block seo_head %}",
            parts["seo_head"].rstrip(),
            "{% endblock %}",
            "",
            "{% block content %}",
            parts["content"].rstrip(),
            "{% endblock %}",
            "",
        ]
    )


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
