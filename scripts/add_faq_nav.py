from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

for path in ROOT.glob("*.html"):
    if path.name == "faq.html":
        continue
    text = path.read_text(encoding="utf-8")
    orig = text

    if 'data-nav href="faq.html"' not in text:
        text2 = re.sub(
            r'(<a data-nav href="about\.html" class="text-sm font-medium text-slate-700 hover:text-brand"\s*>\s*About</a\s*>\s*)\n(\s*)(<a data-nav href="contact\.html")',
            r'\1\n\2<a data-nav href="faq.html" class="text-sm font-medium text-slate-700 hover:text-brand"\n            >FAQ</a\n          >\n\2\3',
            text,
            count=1,
        )
        if text2 == text:
            text2 = re.sub(
                r'(>About</a\s*>\s*)\n(\s*)(<a data-nav href="contact\.html")',
                r'\1\n\2<a data-nav href="faq.html" class="text-sm font-medium text-slate-700 hover:text-brand"\n            >FAQ</a\n          >\n\2\3',
                text,
                count=1,
            )
        text = text2

    if 'href="faq.html" class="rounded-lg px-3' not in text:
        text = re.sub(
            r'(href="about\.html" class="rounded-lg px-3 py-2 text-sm font-medium hover:bg-stone-100"\s*>\s*About</a\s*>\s*)\n(\s*)(<a href="contact\.html" class="rounded-lg px-3)',
            r'\1\n\2<a href="faq.html" class="rounded-lg px-3 py-2 text-sm font-medium hover:bg-stone-100"\n            >FAQ</a\n          >\n\2\3',
            text,
            count=1,
        )

    if text != orig:
        path.write_text(text, encoding="utf-8")
        print("fixed", path.name)
    else:
        has = 'data-nav href="faq.html"' in text
        print("ok" if has else "MISS", path.name)
