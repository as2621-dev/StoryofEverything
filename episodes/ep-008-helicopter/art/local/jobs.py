"""Leg positions that the first drawings do not have, made with the picture model on this PC (klein2.py from ep-007; nothing leaves the PC, no quota): the middle of a running step for the two brothers,
the boy with the kite, the test pilot and the three people with the blanket, and the same three people standing. Only the legs are drawn again (mask), so heads and hands stay exactly the same.
  uv run --no-project --with pillow python -X utf8 jobs.py   -> ref/*-mask.png, jobs.json;  then: uv run --script klein2.py jobs.json   -> raw/<name>.png, a second and third try beside it"""
import json, pathlib
from PIL import Image, ImageDraw
H = pathlib.Path(__file__).resolve().parent
ST = "Flat 2D paper-cutout illustration without outlines, soft flat shading, faint paper grain, on a plain even bright green background. No shadow on the ground, no text. "
MID = " This is the middle of a running step: {who} on one almost straight leg that is exactly under the body, and the other leg is bent sharply at the knee and swings forward close past it, with the knee in front and the foot behind, above the ground. The legs are close together, not spread. {two}"
MASK = {
    "bros": ((832, 992), [(0, 545), (150, 545), (155, 505), (400, 505), (405, 592), (832, 592), (832, 992), (0, 992)]),
    "kid": ((640, 864), [(0, 535), (640, 535), (640, 864), (0, 864)]),
    "pilot": ((992, 1216), [(0, 628), (992, 628), (992, 1216), (0, 1216)]),
    "beach": ((1200, 864), [(0, 535), (180, 535), (215, 528), (320, 515), (340, 578), (522, 578), (526, 614), (700, 614), (745, 580), (800, 580), (800, 642), (910, 652), (1000, 642), (1070, 592), (1200, 592), (1200, 864), (0, 864)]),
}
for n, (s, p) in MASK.items(): m = Image.new("L", s, 0); ImageDraw.Draw(m).polygon(p, fill=255); m.save(H / f"ref/{n}-mask.png")
P = {
    "bros": ST + "Two brothers with white shirts and braces, brown knee trousers, grey socks and brown boots run fast to the right and laugh; the taller one lifts one fist." + MID.format(who="each boy lands", two="Each boy has exactly two legs."),
    "kid": ST + "A boy with red hair, a red and white striped T-shirt, blue shorts and dark blue rubber boots runs fast to the left and laughs." + MID.format(who="he lands", two="He has exactly two legs."),
    "pilot": ST + "A pilot with a brown leather cap with goggles, a brown leather jacket, brown gloves, grey trousers and high dark brown boots runs fast to the right." + MID.format(who="he lands", two="He has exactly two legs."),
    "beach": ST + "A man with a flat cap, a dark blue jacket and brown trousers, a woman with a grey hat and a brown-grey coat, and a woman with a blue hat, a red coat and blue trousers carry a grey blanket and run fast to the left." + MID.format(who="each of them lands", two="Each person has exactly two legs and dark shoes."),
}
J = [{"name": f"{n}-mid", "image": f"ref/{n}.png", "mask": f"ref/{n}-mask.png", "w": MASK[n][0][0], "h": MASK[n][0][1], "seed": 5, "n": 3, "steps": 6, "prompt": P[n]} for n in MASK]
J.append({"name": "beach-stand", "refs": ["ref/beach.png"], "w": 1200, "h": 864, "seed": 5, "n": 3, "prompt": "The same three people as in the reference picture: the same faces in side view, the same hats, hair, coats, trousers and shoes, in exactly the same flat 2D paper-cutout style without outlines, on the same plain even bright green background. They have stopped running. Now all three stand still and upright on both feet, side by side and close together, turned to the left, and look to the left. The blanket is gone and their hands are empty: the man lets his arms hang down, the woman in the middle holds her hands together in front of her, the woman in the red coat lays one hand on her heart. Whole figures from the hats to the shoes, natural human proportions, two arms and two legs each, nothing else in the picture, no shadow on the ground, no text."})
(H / "jobs.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); print([(j["name"], j["n"]) for j in J])
