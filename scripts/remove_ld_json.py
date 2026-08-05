"""Remove application/ld+json structured data blocks from HTML templates."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

pattern = re.compile(
    r"(?:\n\s*)?<!--\s*Structured data\s*-->\s*"
    r'<script type="application/ld\+json">.*?</script>\s*',
    re.DOTALL | re.IGNORECASE,
)
pattern_no_comment = re.compile(
    r'(?:\n\s*)?<script type="application/ld\+json">.*?</script>\s*',
    re.DOTALL | re.IGNORECASE,
)

paths = list(ROOT.glob("*.html"))
paths += list((ROOT / "fence-site-django" / "templates").glob("*.html"))

for path in sorted(set(paths)):
    text = path.read_text(encoding="utf-8")
    new = pattern.sub("\n", text)
    new = pattern_no_comment.sub("\n", new)
    new = re.sub(r"\n{3,}", "\n\n", new)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
        print(f"updated: {path.relative_to(ROOT)}")
    else:
        print(f"skip:    {path.relative_to(ROOT)}")
