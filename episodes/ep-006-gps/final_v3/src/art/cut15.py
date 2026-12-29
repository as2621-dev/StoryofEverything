"""Cut the captain for shot 10 (gen11.py) out of his ground -> ../shared/assets/v6/captain-sky.webp, and add him to v6/sizes.js. Same way as cut9.py.
  uv run --no-project --with pillow --with numpy --with scipy python -X utf8 art/cut15.py [raw name]"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; RAW = sys.argv[1] if len(sys.argv) > 1 else "captain-sky"
exec(compile((H / "cut9.py").read_text(encoding="utf-8").split("med = lambda")[0].replace("__file__", repr(str(H / "cut9.py"))), "cut9", "exec"), globals())
D = line_of(RAW); f, a, old = key(RAW); old = main_part(old); P = parts(old, 1, 5); g, b = peel(f, a * P[0], D); BOX = write(g, b, "captain-sky", 1.6)
t = (OUT / "sizes.js").read_text(encoding="utf-8"); add = {"captain-sky": ["v6/captain-sky.webp", *Image.open(OUT / "captain-sky.webp").size]}
t = "".join(l + "\n" for l in t.splitlines() if '"captain-sky"' not in l) + "Object.assign(window.V4_SIZES, " + json.dumps(add) + ");\n"; (OUT / "sizes.js").write_text(t, encoding="utf-8", newline="\n"); print(add)
