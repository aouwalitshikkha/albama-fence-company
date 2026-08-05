"""Remove shared SEO tags from page templates (now live in base.html)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent / "templates"

COMMON = {
    '<meta name="author" content="Alabama Fence Company" />',
    '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />',
    '<meta name="googlebot" content="index, follow" />',
    '<meta property="og:locale" content="en_US" />',
    '<meta property="og:site_name" content="Alabama Fence Company" />',
    '<meta property="og:image" content="https://alabamafencecompany.com/assets/og-default.jpg" />',
    '<meta property="og:image:width" content="1200" />',
    '<meta property="og:image:height" content="630" />',
    '<meta property="og:image:alt" content="Alabama Fence Company" />',
    '<meta property="og:image:type" content="image/jpeg" />',
    '<meta name="twitter:card" content="summary_large_image" />',
    '<meta name="twitter:site" content="@alabamafenceco" />',
    '<meta name="twitter:creator" content="@alabamafenceco" />',
    '<meta name="twitter:image" content="https://alabamafencecompany.com/assets/og-default.jpg" />',
}

COMMENT_ONLY = re.compile(
    r"^\s*<!--\s*(Primary SEO|Open Graph|Twitter Card)\s*-->\s*$"
)


def clean_seo_block(block: str) -> str:
    out_lines = []
    for line in block.splitlines():
        stripped = line.strip()
        if stripped in COMMON:
            continue
        if COMMENT_ONLY.match(line):
            continue
        out_lines.append(line)
    # Drop leading/trailing empty lines; collapse 3+ blanks to 1 blank
    text = "\n".join(out_lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip("\n")
    return text + "\n" if text else ""


def main() -> None:
    for path in sorted(ROOT.glob("*.html")):
        if path.name == "base.html":
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(
            r"(\{% block seo_head %\})(.*?)(\{% endblock %\})",
            text,
            flags=re.DOTALL,
        )
        if not m:
            print(f"skip (no seo_head): {path.name}")
            continue
        cleaned = clean_seo_block(m.group(2))
        new_text = text[: m.start(2)] + "\n" + cleaned + text[m.end(2) :]
        if new_text != text:
            path.write_text(new_text, encoding="utf-8", newline="\n")
            print(f"updated: {path.name}")
        else:
            print(f"unchanged: {path.name}")


if __name__ == "__main__":
    main()
