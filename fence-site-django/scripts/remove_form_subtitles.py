from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent / "templates"

patterns = [
    re.compile(
        r'\n\s*<p class="mt-1 text-sm text-slate-500">'
        r"Tell us about your project and we will follow up soon\.</p>\s*"
    ),
    re.compile(
        r"\n\s*<p class=\"mt-2 text-sm text-slate-500\">\s*"
        r"Fill out the form and we.?ll get back to you with a free estimate\.\s*"
        r"</p>\s*",
        re.I | re.S,
    ),
    re.compile(
        r"\n\s*Fill out the form and we.?ll get back to you with a free estimate\.\s*\n",
        re.I,
    ),
]

for path in ROOT.rglob("*.html"):
    text = path.read_text(encoding="utf-8")
    new = text
    for pat in patterns:
        new = pat.sub("\n", new)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")
        print(f"updated: {path.relative_to(ROOT.parent)}")
