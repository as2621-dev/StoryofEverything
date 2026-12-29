"""ep-006, new picture for shot 10 of cut v3 (owner's note of 2026-12-29: the men on the two ships must not look the same, give them different clothes).
Same generator and style text as gen9.py. python -X utf8 art/gen11.py captain-sky [_suffix]   -> raw/captain-sky.png"""
import importlib.util, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; R2 = pathlib.Path(r"E:/Youtube/Story of Everything/episodes/ep-006-gps/build_r2/art/raw")
s = importlib.util.spec_from_file_location("gen9", H / "gen9.py"); g9 = importlib.util.module_from_spec(s); s.loader.exec_module(g9); g4 = g9.g4
P = {
"captain-sky": ([H / "raw/people.png", R2 / "officers.png"], g4.G + "Subject: exactly ONE man, alone, his whole figure from hat to shoes: the captain of a merchant sailing ship of three hundred years ago, who looks up at the stars. "
  "He stands like the sailor at the right in the first attached picture: the body in the same three-quarter view facing RIGHT, both feet on one level line, the head tipped back, the face in profile turned UP to the upper right, eyes open, calm and curious. Same clean line work and natural proportions as the people in the first attached picture. "
  "But he is clearly a DIFFERENT man in DIFFERENT clothes: about sixty years old, broad and a little stout, light peach skin, a big round nose, bushy grey eyebrows, clean-shaven, grey hair tied at the nape with a black ribbon. He wears a black three-cornered hat, a LONG dull brick-red coat that reaches down to his knees, with wide turned-up cuffs and a row of brass buttons, open over a cream waistcoat, a white neckcloth, dark brown knee breeches, cream-white stockings and black leather shoes with square brass buckles. "
  "One hand holds a closed brass telescope, hanging down at his side; the other hand is on his hip. "
  "No red cap, no blue jacket, no bare feet, no beard, no sword, no pipe, no ship, no rail, no ground, no second person. Correct natural anatomy, two arms, two hands, two legs. Centred, filling the image height, with a small gap above the hat and below the shoes."),
}
def go(n, x=""):
    refs, p = P[n]; err = ""
    for k in range(2):
        try: return n, g4.A.generate_once(g4.STYLE + p, [f.resolve() for f in refs], H / "raw" / f"{n}{x}.png")
        except Exception as e: err = str(e)[:300]
    return n, "FAILED " + err
if __name__ == "__main__":
    x = next((a for a in sys.argv[1:] if a.startswith("_")), "")
    for a in sys.argv[1:]:
        if not a.startswith("_"): print(*go(a, x), flush=True)
