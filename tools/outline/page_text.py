"""python tools/outline/page_text.py <outline.html> <out.md>: only the words of the page, for a critic or a fact check."""
import html
import pathlib
import re
import sys

s = pathlib.Path(sys.argv[1]).read_text("utf-8")
s = re.sub(r"<(style|script|svg|textarea|head).*?</\1>", " ", s, flags=re.S)
s = re.sub(r"</(p|h1|h2|h3|h4|li|figcaption|div|section|header|dt|dd|summary|article)>", "\n", s)
s = re.sub(r"<br\s*/?>", "\n", s)
s = html.unescape(re.sub(r"<[^>]+>", " ", s))
s = re.sub(r"[ \t]+", " ", s)
s = re.sub(r" ?\n[ \n]*", "\n", s).strip() + "\n"
pathlib.Path(sys.argv[2]).write_text(s, "utf-8", newline="\n")
print(len(s), "characters,", len(s.split()), "words")
