"""The outline as a Word file: every picture above the words we say, a box for notes after each chapter. Opens in Google Docs, too.
uv run --no-project --with python-docx python make_docx.py <heaps.png from make_pdf.js> <out.docx>      (after build_outline.py; loaf.png has to lie next to heaps.png)"""
import pathlib
import re
import sys

from docx import Document
from docx.enum.text import WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import build_outline as B
from words import AGES, ASK, CH, DECIDED, GROW, HEAD, LEDE, NEW, SPARES, TITLE

heaps, out = sys.argv[1:3]
WIDE = Cm(17.4)
SOFT = RGBColor(0x5D, 0x50, 0x48)
d = Document()
s = d.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
s.left_margin = s.right_margin = Cm(1.8)
s.top_margin = s.bottom_margin = Cm(1.6)
# our font everywhere, also in viewers that prefer Word's own defaults
fonts = d.styles.element.find(".//" + qn("w:docDefaults")).find(".//" + qn("w:rFonts"))
fonts.attrib.clear()
for k in ("ascii", "hAnsi", "eastAsia", "cs"):
    fonts.set(qn("w:" + k), "Rubik")
for e in list(d.styles.element.iter(qn("w:link"))):
    e.getparent().remove(e)
d.core_properties.title, d.core_properties.author = "The City, outline 3", "Story of Everything Interesting"
for name, size, before, after in (("Normal", 12, 0, 7), ("Title", 25, 0, 6), ("Heading 1", 21, 0, 4), ("Heading 2", 13.5, 10, 2)):
    st = d.styles[name]
    st.font.name, st.font.size = "Rubik", Pt(size)
    st.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Rubik")
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        st.element.rPr.rFonts.attrib.pop(qn(k), None)
    st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(before), Pt(after)
    if name != "Normal":
        st.font.bold, st.font.color.rgb = True, RGBColor(0x2A, 0x23, 0x20)
d.styles["Normal"].paragraph_format.line_spacing = 1.25
for b in d.styles["Title"].element.iter(qn("w:pBdr")):
    b.getparent().remove(b)
    break


def para(text, soft=False, size=None, style=None):
    p = d.add_paragraph(style=style)
    for part in re.split(r"(<b>.*?</b>|<i>.*?</i>)", text):
        r = p.add_run(re.sub(r"</?[bi]>", "", part))
        r.bold, r.italic = part.startswith("<b>") or None, part.startswith("<i>") or None
        if soft:
            r.font.color.rgb = SOFT
        if size:
            r.font.size = Pt(size)
    return p


def picture(path, alt, wide=WIDE):
    p = d.add_paragraph()
    p.paragraph_format.space_after, p.paragraph_format.keep_with_next = Pt(3), True
    p.add_run().add_picture(str(path), width=wide)
    p._p.find(".//" + qn("wp:docPr")).set("descr", alt)


def notes(label):
    t = d.add_table(rows=1, cols=1)
    cell = t.cell(0, 0)
    fill = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", "FFF3C9")):
        fill.set(qn("w:" + k), v)
    cell._tc.get_or_add_tcPr().append(fill)
    r = cell.paragraphs[0].add_run(label)
    r.bold = True
    cell.add_paragraph()


def link(p, text, url):
    a = OxmlElement("w:hyperlink")
    a.set(qn("r:id"), d.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True))
    r = p.add_run(text)
    r.font.color.rgb, r.font.underline, r.font.size = RGBColor(0x8A, 0x3A, 0x1C), True, Pt(9.5)
    a.append(r._r)
    p._p.append(a)


def new_page():
    d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE) if d.element.body[-2].tag == qn("w:p") else d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


jpg = lambda name: pathlib.Path(heaps).with_name("loaf.png") if name == "heap" else B.WEB / f"{name}-1344.jpg"
para("Story of Everything · Episode 12 · The City, outline 3", soft=True)
d.add_paragraph(HEAD, style="Title")
para(LEDE)
para("You can type into this document: change the words directly, or write into the yellow boxes. Everything is saved by itself when you open it in Google Drive.")
d.add_heading("What you asked for, and where it is now", 2)
for _, h, x in NEW:
    para(f"<b>{h}.</b> " + x.replace(" Page 3 shows all eight of her.", " You see all eight of her below.").replace(" Page 2 shows how that works.", " The next part shows how that works."))
new_page()
d.add_heading("How we see more and more people", 1)
para(GROW[0])
para(GROW[1])
picture(heaps, "Seven heaps of wheat grains, from three grains 23,000 years ago to 8,200 grains today.")
d.add_heading("One girl, eight times", 1).paragraph_format.space_before = Pt(18)
picture(jpg("lineup"), B.ALT["lineup"])
para("From left to right: " + "; ".join(AGES) + ".", soft=True, size=10)
for nr, c in enumerate(CH):
    new_page()
    d.add_heading((f"{nr}. " if c["id"] not in ("opening", "end") else "") + c["h"], 1)
    if "q" in c:
        para(f"<b>{c['q']}</b>").paragraph_format.space_after = Pt(1)
    para(f"{c['when']} · {B.clock(c['a'])} to {B.clock(c['b'])}", soft=True, size=10.5)
    first = [p[2] for p in c["pics"]] + [len(c["text"])]
    for k, (name, under, start) in enumerate(c["pics"]):
        picture(jpg(name), B.ALT[name], Cm(14.2) if len(c["pics"]) > 1 else WIDE)  # so that the opening fits on one page
        para(under, soft=True, size=10)
        for x in c["text"][start:first[k + 1]]:
            para(x)
    notes("Your note on " + {"opening": "the opening", "end": "the end"}.get(c["id"], "this chapter") + ":")
new_page()
d.add_heading("What I need from you", 1)
for k, a in enumerate(ASK, 1):
    para(f"{k}. {a}")
para(TITLE)
notes("Your answer:")
d.add_heading("Other chapters you could swap in", 1).paragraph_format.space_before = Pt(18)
for h, w, x in SPARES:
    para(f"<b>{h}</b> ({w}). {x}")
d.add_heading("What I decided, and why", 1).paragraph_format.space_before = Pt(18)
for h, x in DECIDED:
    para(f"<b>{h}.</b> {x}")
new_page()
d.add_heading("Where the facts come from", 1)
for g in B.SRC:
    d.add_heading(g["part"], 2)
    p = d.add_paragraph()
    for k, l in enumerate(g["links"]):
        if k:
            p.add_run(" · ").font.size = Pt(9.5)
        link(p, l["name"], l.get("show", l["url"]))
d.save(out)
print(out, len(d.inline_shapes), "pictures")
