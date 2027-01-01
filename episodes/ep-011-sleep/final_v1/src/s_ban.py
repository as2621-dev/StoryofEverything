"""The channel intro's object for this film: the small toy whale, registered where ban.js looks for it. python -X utf8 s_ban.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent / "shared/assets"; s = (R / "s/sizes.js").read_text(encoding="utf-8"); w, h = re.search(r'"s/whale-toy": \["s/whale-toy.webp", (\d+), (\d+)\]', s).groups()
f = R / "ban/sizes.js"; t = f.read_text(encoding="utf-8")
if "whale-toy" not in t: f.write_text(t.rstrip() + f'\nObject.assign(window.V4_SIZES, {{"ban/whale-toy": ["s/whale-toy.webp", {w}, {h}]}});\n', encoding="utf-8", newline="\n"); print("registered", w, h)
