from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent / "templates"
pat = re.compile(
    r'\n?\s*<meta property="og:url" content="[^"]*"\s*/?>\s*\n?',
    re.I,
)

for path in ROOT.glob("*.html"):
    if path.name == "base.html":
        continue
    text = path.read_text(encoding="utf-8")
    new = pat.sub("\n", text)
    new = re.sub(r"\n{3,}", "\n\n", new)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
        print(f"updated: {path.name}")
