"""Replace hardcoded phone numbers with {{ contact.* }} in Django templates."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "templates"

pairs = [
    ('href="tel:+12055550199"', 'href="{{ contact.tel_href }}"'),
    ("(205) 555-0199", "{{ contact.phone }}"),
]

updated = 0
for path in sorted(ROOT.rglob("*.html")):
    text = path.read_text(encoding="utf-8")
    original = text
    for old, new in pairs:
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding="utf-8")
        updated += 1
        print(f"updated {path.relative_to(ROOT.parent)}")

print(f"done: {updated} file(s)")
