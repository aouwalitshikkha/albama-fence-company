"""Replace static data-demo-form blocks with Django include partial."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent / "templates"

# Match entire form from <form data-demo-form ...> through </form>
FORM_RE = re.compile(
    r"<form\s+data-demo-form\b[^>]*>[\s\S]*?</form>",
    re.IGNORECASE,
)

INCLUDE = '{% include "includes/estimate_form.html" %}'

# Pages that use estimate forms (blog + static templates)
FILES = [
    "index.html",
    "about.html",
    "contact.html",
    "services.html",
    "gallery.html",
    "faq.html",
    "blog.html",
    "service-areas.html",
    "service-detail.html",
    "service-area-detail.html",
]


def main() -> None:
    for name in FILES:
        path = ROOT / name
        if not path.exists():
            print(f"missing: {name}")
            continue
        text = path.read_text(encoding="utf-8")
        new, n = FORM_RE.subn(INCLUDE, text)
        if n:
            path.write_text(new, encoding="utf-8", newline="\n")
            print(f"updated: {name} ({n} form(s))")
        else:
            print(f"no form: {name}")


if __name__ == "__main__":
    main()
