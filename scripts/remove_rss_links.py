from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
pat = re.compile(
    r'\n?\s*<link rel="alternate" type="application/rss\+xml"[^>]*>\s*\n?',
    re.I,
)

paths = list(ROOT.glob("*.html"))
paths += list((ROOT / "fence-site-django" / "templates").glob("*.html"))

for path in paths:
    text = path.read_text(encoding="utf-8")
    new = pat.sub("\n", text)
    new = re.sub(r"\n{3,}", "\n\n", new)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
        print(f"updated: {path.relative_to(ROOT)}")
