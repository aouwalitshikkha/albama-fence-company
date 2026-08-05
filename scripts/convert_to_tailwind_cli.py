"""
Replace Tailwind CDN + inline @theme with css/main.css (Tailwind CLI build)
in all root-level HTML files.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

# Remove browser CDN + @theme block
CDN_BLOCK = re.compile(
    r"\n\s*<script src=\"https://cdn\.jsdelivr\.net/npm/@tailwindcss/browser@4\"></script>\s*"
    r"<style type=\"text/tailwindcss\">.*?</style>",
    re.DOTALL,
)

# Drop jsDelivr hints (no longer needed)
JSDELIVR_DNS = re.compile(
    r"\n\s*<link rel=\"dns-prefetch\" href=\"//cdn\.jsdelivr\.net\" />"
)
JSDELIVR_PRECONNECT = re.compile(
    r"\n\s*<link rel=\"preconnect\" href=\"https://cdn\.jsdelivr\.net\" crossorigin />"
)

MAIN_CSS_LINK = '    <link rel="stylesheet" href="css/main.css" />'


def convert(html: str) -> str:
    if "css/main.css" in html and "@tailwindcss/browser" not in html:
        return html  # already converted

    out = CDN_BLOCK.sub("\n\n" + MAIN_CSS_LINK, html)
    out = JSDELIVR_DNS.sub("", out)
    out = JSDELIVR_PRECONNECT.sub("", out)

    # Ensure main.css is present once if CDN was already gone but theme remains
    if "@tailwindcss/browser" in out or 'type="text/tailwindcss"' in out:
        out = CDN_BLOCK.sub("\n\n" + MAIN_CSS_LINK, out)

    if "css/main.css" not in out and 'href="css/site.css"' in out:
        out = out.replace(
            '<link rel="stylesheet" href="css/site.css" />',
            MAIN_CSS_LINK + "\n    " + '<link rel="stylesheet" href="css/site.css" />',
        )

    return out


def main():
    files = sorted(ROOT.glob("*.html"))
    changed = []
    for path in files:
        original = path.read_text(encoding="utf-8")
        updated = convert(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed.append(path.name)
            print(f"updated: {path.name}")
        else:
            print(f"skip:    {path.name}")
    print(f"\nDone. {len(changed)} file(s) updated.")


if __name__ == "__main__":
    main()
