"""ep-006, new picture for shot 40 of cut v3 (owner's note of 2026-12-28: show the Soviet Union's symbol or something related when the narrator speaks of it).
Same generator and style text as gen9.py. python -X utf8 art/gen10.py soviet-kit   -> raw/soviet-kit.png"""
import importlib.util, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("gen9", H / "gen9.py"); g9 = importlib.util.module_from_spec(s); s.loader.exec_module(g9); g4 = g9.g4
P = {
"soviet-kit": (["lab-kit", "mit-kit"], g4.G + "Subject: the first satellite, October 1957. A cut-out sheet: exactly THREE SEPARATE subjects side by side in one row, " + g9.KIT +
  "FIRST, at the left, as tall as the image allows: the Soviet R-7 rocket of 1957 that carried Sputnik, standing exactly upright, straight-on side view, its whole length: a slim pale grey-white round body with a short smooth rounded nose cone at the top; around its lower two thirds FOUR long, smooth, pointed, carrot-shaped side boosters lean against it, so that the outline is slim at the top and wide like a skirt at the bottom; a few thin dark seam lines, dark grey engine bells at the very bottom. No launch tower, no flames, no letters, no numbers, no flag on it. "
  "SECOND, in the middle: the flag of the Soviet Union on a slim upright pale grey metal pole with a small golden ball on top; the pole stands at the LEFT and the cloth flies to the RIGHT in two soft waves: plain deep red cloth, and in its upper corner next to the pole a small golden crossed hammer and sickle with a small five-pointed star with a golden edge just above it. Nothing else on the cloth. "
  "THIRD, at the right, about a third of the image high: the round body of Sputnik only, WITHOUT any antennas or rods: one polished silver metal ball in straight-on view, with a thin raised ring with small bolts around its middle, tilted a little, and soft pale and dark blue-grey reflections."),
}
def go(n):
    refs, p = P[n]; err = ""
    for k in range(2):
        try: return n, g4.A.generate_once(g4.STYLE + p, [(H / "raw" / f"{x}.png").resolve() for x in refs], H / "raw" / f"{n}.png")
        except Exception as e: err = str(e)[:300]
    return n, "FAILED " + err
if __name__ == "__main__":
    for x in map(go, sys.argv[1:]): print(*x, flush=True)
