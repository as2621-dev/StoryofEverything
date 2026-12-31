"""Fourth round: second walking poses (legs together: two poses are enough for a walk), and edits of pictures of round three, once for each variant to choose from.   python -X utf8 jobs4.py  ->  stage4.json, stage34.json (both rounds in one turn on the card)"""
import json, pathlib
src = pathlib.Path("jobs.py").read_text(encoding="utf-8").split("# ---------------------------------------------------------------- opening: Babylon")[0]; exec(src)
def last(L, n): L[-1]["n"] = n
TWO = "Now he stands still in exact side view facing right, upright, both legs straight and close together, one directly behind the other, so that they look almost like one leg; both feet flat on the ground side by side. He has exactly two legs and two feet. "
g("pacer-b", "pacer-a", TWO + "The small wooden writing board is still in his hand.", seed=21); last(B, 3)
g("rope-b", "rope-a", TWO + "His hands hold the rope over his shoulder as before.", seed=22); last(B, 3)
g("surv-walk-b", "surv-walk-a", TWO + "The long wooden measuring rod lies on his shoulder as before.", seed=23); last(B, 3)
g("sailor-b", "sailor-a", TWO + "The canvas sack lies on his shoulder as before.", seed=24); last(B, 3)
f("look-far", STAND + "One man of ancient Babylon: short curly black beard, curly black hair with a narrow red band, light brown skin, a long cream robe down to his ankles with a red-brown edge, sandals. One hand shades his eyes, he looks into the far distance."); last(A, 2)
g("king-no", "king", "Now he refuses: he stands in exact side view facing right, both arms folded tightly in front of his chest, the hands hidden under the arms, his chin lifted, his eyes closed, an unhappy mouth.", seed=25); last(B, 3)
for v, q in (("", ""), ("2", "-2")):
    g(f"bessel{v}-sack", "bessel-boy" + q, "Now he walks to the right in exact side view with one step and carries one big heavy cream sack on his bent back with both hands. The school bag is gone.", seed=31); last(B, 2)
    g(f"bessel{v}-book", "bessel-boy" + q, "Now he sits on a wooden stool at a small wooden table in exact side view facing right and reads in a big open book that lies on the table. A candle burns on the table. The school bag is gone.", seed=32, w=1024, h=1024); last(B, 2)
    g(f"bessel{v}-octant", "bessel-boy" + q, "Now he stands in exact side view facing right, his head lifted, and holds a small wooden octant, a triangular instrument for sailors, up to his eye with both hands and looks through it up at the sky. The school bag is gone.", seed=33); last(B, 2)
FACE = "Edit this picture: {} The other eye stays wide open exactly as it is. Keep everything else exactly as it is, in the same place and size: the same head, hair, face, nose, closed mouth, yellow jacket and the same plain even bright green background, the same flat paper-cutout style."
for v, q in (("", ""), ("2", "-2"), ("3", "-3")):
    for s, t in (("l", "close the eye on the right side of the picture: only a closed eyelid as one simple curved dark line with lashes, the boy winks with this eye."), ("r", "close the eye on the left side of the picture: only a closed eyelid as one simple curved dark line with lashes, the boy winks with this eye.")):
        B.append(dict(name=f"f-kid-face{v}-{s}", refs=[f"raw/f-kid-face{q}.png"], w=1024, h=1024, seed=41, n=2, prompt=FACE.format(t)))
L = A + B; pathlib.Path("stage4.json").write_text(json.dumps(L, ensure_ascii=False, indent=0), encoding="utf-8"); three = json.loads(pathlib.Path("stage3.json").read_text(encoding="utf-8")); pathlib.Path("stage34.json").write_text(json.dumps(three + L, ensure_ascii=False, indent=0), encoding="utf-8"); print(len(L), "jobs,", sum(j.get("n", 1) for j in L), "pictures; with round three", sum(j.get("n", 1) for j in three + L))
