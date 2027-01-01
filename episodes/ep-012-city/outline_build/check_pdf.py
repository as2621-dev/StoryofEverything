"""Is every word really on the pages of the finished PDF? It reads the PDF itself, because the page in the browser can look right while the PDF is cut off.
uv run --no-project --with pymupdf python check_pdf.py ../outline.pdf"""
import html
import re
import sys
import unicodedata

import pymupdf

from words import AGES, ASK, CH, DECIDED, GROW, HEAD, HEAPS, LEDE, NEW, SPARES, TITLE, VIEWS


def flat(s):  # no tags, no spaces, no joined letters like "fi"
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", html.unescape(re.sub(r"<[^>]+>", "", s))))


pages = [flat(p.get_text()) for p in pymupdf.open(sys.argv[1])]
want = [HEAD, LEDE, TITLE, *GROW, *AGES, *ASK]
want += [x for p, h, t in NEW for x in (h, t)] + [x for s in SPARES for x in s] + [x for d in DECIDED for x in d]
want += [f"{v['when']}. {v['stand']}" for v in VIEWS] + [v["at"] for v in VIEWS] + [x for h in HEAPS for x in h]
for c in CH:
    want += [c["h"], c["when"], *c["text"], *(p[1] for p in c["pics"]), *([c["q"]] if "q" in c else [])]
lost = [w for w in want if not any(flat(w) in p for p in pages)]
for w in lost:
    print("NOT IN THE PDF:", w[:110])
print(len(pages), "pages,", len(want), "pieces of text,", len(lost), "missing or cut off")
sys.exit(bool(lost))
