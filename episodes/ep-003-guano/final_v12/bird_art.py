"""The Peruvian booby and the Peruvian pelican for v12, in the flat cut-paper look of the film, made by Antigravity's image tool on a green ground:
python final_v12/bird_art.py [name ...] -> final_v12/art/<name>.png. The cormorant is publish/thumb_art/side-flat.png (thumb_art.py).
References, for anatomy only: ref-booby-cc0.jpg (iNaturalist observation 69494681, CC0), ref-pelican-cc0.jpg (Wikimedia Commons "Chilepelikan 3.JPG", CC0)."""
import concurrent.futures as cf, pathlib, sys
sys.path.insert(0, r"E:/Youtube/History of Old America/tools")
import agy_images as A
H = pathlib.Path(__file__).resolve().parent; ART = H / "art"; STYLE = (H.parent / "publish/thumb_art/side-flat.png").resolve()
FIRST = "the seabird of the FIRST attached picture (a photo: use it only for the bird's true anatomy and colours, never for its light or background). "
BOOBY = ("Subject: ONE Peruvian booby, " + FIRST + "True natural proportions: a slim upright body, a strong neck that flows into the body without any joint, a rounded head, a long, straight, pointed, cone-shaped blue-grey bill, a small dark eye. "
 "Head, neck, breast and belly are snow white; the back and the folded wing are dark chocolate brown, and many wing feathers have a thin white edge, so that the wing looks finely scalloped; long pointed wing tips, a pointed tail; two blue-grey webbed feet stand flat on one level line. "
 "POSE: exact side view facing LEFT, standing tall and calm, head up, bill level. ")
PELICAN = ("Subject: ONE Peruvian pelican, " + FIRST + "True natural proportions: a big, heavy, slightly tilted body, a long strong neck in an S-curve that flows into the body without any joint, a slim head with a pale yellow crown, a very long bill with its throat pouch, short strong legs. "
 "Head and neck are white, the bill is orange-yellow with a slate-grey pouch below it, the back is grey-brown, the folded wing has rows of long silver-grey feathers with dark edges, the belly is dark grey-brown; two dark grey webbed feet stand flat on one level line. "
 "POSE: exact side view facing LEFT, standing calmly, the head held high, the bill pointing forward and down to the left at about 35 degrees, clear of the breast, so that its whole length and the pouch can be seen. ")
LOOK = ("LOOK: a flat 2D cut-paper illustration in exactly the style, material and level of detail of the cormorant in the SECOND attached picture, as if both birds came from the same set: every shape is one piece of lightly textured paper with a crisp scissor-cut edge, a thin pale rim and a very small soft shadow on the piece below. "
 "Seen straight on, no perspective, no 3D modelling, about thirty well-drawn pieces. ")
END = ("The whole bird is visible, centred, and fills most of the image height, with a little free space above the head and below the feet. Nothing else in the picture: no ground, no rock, no second bird, no cormorant, no text, no border. "
 "The background is one perfectly flat, even, pure chroma green (#00FF00) without any shadow on it. No green on the bird.")
P = {"booby-1": (["ref-booby-cc0.jpg"], BOOBY), "booby-2": (["ref-booby-cc0.jpg"], BOOBY), "pelican-1": (["ref-pelican-cc0.jpg"], PELICAN), "pelican-2": (["ref-pelican-cc0.jpg"], PELICAN)}
def go(n):
    refs, p = P[n]
    for k in range(2):
        try: return n, A.generate_once(p + LOOK + END, [(ART / r).resolve() for r in refs] + [STYLE], ART / f"{n}.png")
        except Exception as e: err = str(e)[:400]
    return n, "FAILED " + err
if __name__ == "__main__":
    with cf.ThreadPoolExecutor(4) as ex:
        for x in ex.map(go, sys.argv[1:] or [n for n in P if not (ART / f"{n}.png").exists()]): print(*x, flush=True)
