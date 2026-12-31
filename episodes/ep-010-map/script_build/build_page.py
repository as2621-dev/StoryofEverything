"""script_v1.html: the reading page of tools/build_script_page.py, with the seven sketches of the document under the chapter names.

python episodes/ep-010-map/script_build/build_page.py <esbuild folder>   (doc_pictures.py makes the sketches)
"""
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE.parent / "script_v1.html"
subprocess.run([sys.executable, str(ROOT / "tools/build_script_page.py"), str(HERE.parent), "Story of Everything, Episode 10: The Map", str(OUT), "--lede",
                "How do you draw a map of a place where nobody can go?", "--note", (HERE / "note.html").read_text("utf-8").strip(), "--collection", "script-v1"], check=True, cwd=ROOT)
with tempfile.TemporaryDirectory() as tmp:
    preview = pathlib.Path(tmp) / "sketches.html"
    subprocess.run(["node", str(HERE / "doc_preview.js"), sys.argv[1], str(preview)], check=True)
    sketches = re.findall(r"<svg.*?</svg>", preview.read_text("utf-8"), re.S)
page = OUT.read_text("utf-8")
heads = re.findall(r'<h2 class="chapter">.*?</h2>', page)
assert len(heads) == len(sketches) == 7, (len(heads), len(sketches))
for head, svg in zip(heads, sketches):
    page = page.replace(head, f'{head}<figure class="pic">{re.sub(r" data-claude-text-id=.[^ >]*", "", svg)}</figure>', 1)
page = page.replace("</style>", """.pic { margin: 0 0 0 3.6rem; }
.pic svg { display: block; width: 100%; height: auto; }
@media (max-width: 480px) { .pic { margin-left: 0; } }
</style>""", 1)
OUT.write_text(page, "utf-8", newline="\n")
print("sketches:", page.count('class="pic"'), "size:", len(page.encode("utf-8")))
