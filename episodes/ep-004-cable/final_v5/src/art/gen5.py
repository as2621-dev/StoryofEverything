"""v5 paper art: three more pictures in the look of the v4 set (build_r4/art/gen.py holds the style text and the references).
python gen5.py name ...   -> raw/<name>.png; key5.py cuts them out."""
import importlib.util, pathlib, shutil, sys
H = pathlib.Path(__file__).resolve().parent; V4 = H.parents[1] / "build_r4/art"
s = importlib.util.spec_from_file_location("gen4", V4 / "gen.py"); g4 = importlib.util.module_from_spec(s); s.loader.exec_module(g4)
r = lambda n: ((H / "raw" / f"{n}.png") if (H / "raw" / f"{n}.png").exists() else V4 / "raw" / f"{n}.png").resolve()
P = {
"lab-man": (["newsboy", "ref-hand"], g4.G + "Subject: ONE engineer in his thirties in a 1960s laboratory, full figure from head to shoes, standing in exact SIDE VIEW facing RIGHT: short neat black hair, black-framed glasses, a long white laboratory coat over a slate-blue tie, dark grey trousers, black shoes. He leans forward a little and looks at something in front of him; his near arm is stretched straight forward to the right at the height of his waist, the hand open and level as if it rests on top of a box (do not draw the box or a table). Calm, curious expression, simple face in two or three flat skin tones. Correct natural anatomy. Only the man, nothing else. Centred, full body, filling the image height."),
"walk-man": (["lab-man", "newsboy"], g4.G + "Subject: the SAME man as in the first attached picture (same head, hair and glasses), now WALKING briskly to the RIGHT, exact side view, full figure from head to shoes, one leg in front and one behind in a clear walking step: he wears a dark slate-blue 1960s suit with a cream shirt and a dull brick-red tie and carries a brown leather briefcase in his near hand. Happy and excited, a small smile. Correct natural anatomy. Only the man, nothing else. Centred, full body, filling the image height."),
"glass-factory": (["ref-town", "city-hall"], g4.G + "Subject: ONE glass factory of the 1960s as a complete separate building, seen exactly straight-on: a long low hall of dull red-brown brick with a saw-tooth roof in slate grey, a row of tall windows with a warm yellow light behind them, one big open gate in the middle through which a glowing orange glass furnace is seen, a tall tapering brick chimney at the right end, and beside the gate a neat stack of wooden crates with pale blue glass bottles standing in them. No people, no cars, no trees, no ground, no signs, no smoke. The bottom of the building is one straight horizontal line. Centred, filling most of the image width."),
}
g4.P.update({k: ([], v[1]) for k, v in P.items()})
def go(n):
    refs, p = P[n]
    for k in range(3):
        try: return n, g4.A.generate_once(g4.STYLE + p, [r(x) for x in refs], H / "raw" / f"{n}.png")
        except Exception as e: err = str(e)[:300]
    return n, "FAILED " + err
if __name__ == "__main__":
    for n in sys.argv[1:]: print(*go(n), flush=True)
