"""The birds for thumbnail A, made by Antigravity's image tool: python thumb_art.py [name ...] -> thumb_art/<name>.png. Single birds are on a flat green ground
(key_bird.py cuts them out); colony-* are full scenes with 20 to 30 birds.
References: ref-guanay-cc0.jpg (anatomy: "Cormorán Guanay Antofagasta.jpg", Wikimedia Commons, CC0) and ref-scene.png (thumbnail A without bird and title)."""
import concurrent.futures as cf, pathlib, sys
sys.path.insert(0, r"E:/Youtube/History of Old America/tools")
import agy_images as A
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]; OUT = H / "thumb_art"
PHOTO, SCENE, WING = (OUT / "ref-guanay-cc0.jpg").resolve(), (OUT / "ref-scene.png").resolve(), (ROOT / "branding/art/wing-right.png").resolve()
BIRD = ("Subject: ONE guanay cormorant, the seabird of the FIRST attached picture (a photo: use it only for the bird's true anatomy, never for its light or background). "
 "True, elegant, natural proportions: a tall upright body like a slim bottle, a long strong neck in a soft S-curve that flows into the body without any joint, a slim head with a short untidy crest at the back, "
 "a long, thin, straight, pale horn-coloured bill with a small hook at its tip, bare orange-red skin around the eye and a small bright round eye with a dark pupil. "
 "Blue-black head, neck, back and wing; one clean snow-white front that runs from the lower neck over the breast to the belly, and a small white patch on the chin. "
 "The folded wing lies close along the back and ends in long pointed feathers; a short stiff black tail reaches down behind the feet; two pink webbed feet stand flat on one level line. ")
POSE = {
 "side": "POSE: exact side view facing LEFT, standing tall and calm, head up, bill level, looking straight ahead to the left. ",
 "proud": "POSE: side view facing LEFT, very proud and a little smug: breast pushed out, neck stretched tall, the head tipped back so that the bill points up to the left at about 25 degrees, the eye half closed with a satisfied look. ",
}
FLAT = ("LOOK: flat 2D cut-paper illustration in exactly the material of the hill and the ship of the SECOND attached picture: every shape is one piece of lightly textured paper with a crisp scissor-cut edge, a thin pale rim and a very small soft shadow on the piece below. "
 "Seen straight on, no perspective, no 3D modelling. About thirty well-drawn pieces: the wing is four overlapping rows of long feathers in three slightly different blue-blacks and slates, the white front has a few feather-shaped notches along its edge, the head and neck are one smooth piece. "
 "The dark pieces are mid-dark slate blue, not black, so that the bird stays readable in front of a navy night sky. ")
RICH = ("LOOK: a finished, beautiful paper sculpture in exactly the material and craft of the birds and rocks in the SECOND attached picture: many stacked sheets of thick textured paper, crisp scissor-cut edges with a thin pale rim, soft real shadows between the layers, fine paper grain. Every feather of the wing is its own piece of cut paper; the neck and the white breast are overlapping rows of small paper feathers. "
 "Warm golden light from the left on the face, the bill and the white breast, a cool pale blue rim light along the back. The dark feathers are slate blue to blue-black with lighter edges, so that the bird stays readable in front of a navy night sky. ")
END = ("The whole bird is visible, centred, upright, and fills most of the image height, with a little free space above the head and below the feet. Nothing else in the picture: no ground, no rock, no second bird, no text, no border. "
 "The background is one perfectly flat, even, pure chroma green (#00FF00) without any shadow on it. No green on the bird.")
P = {"side-flat": ([PHOTO, SCENE], BIRD + POSE["side"] + FLAT + END), "proud-flat": ([PHOTO, SCENE], BIRD + POSE["proud"] + FLAT + END),
 "side-rich": ([PHOTO, WING], BIRD + POSE["side"] + RICH + END), "proud-rich": ([PHOTO, WING], BIRD + POSE["proud"] + RICH + END)}
# 2026-12-24, second round: the owner wants 20 to 30 birds on the hill, not one. The full scenes (colony-*) were turned down: birds too big. Thumbnail A uses
# only the eight birds of sheet-poses (split_sheet.py cuts them out), small and at random places on the original hill.
ONE = (OUT / "proud-rich.png").resolve()
KEY = ("A finished, beautiful key illustration for a video, wide 16:9: a handmade diorama of many stacked sheets of thick textured paper, in exactly the material and craft of the rock, the sea and the birds in the THIRD attached picture: "
 "crisp scissor-cut edges with a thin pale rim, soft real shadows between the layers, fine paper grain, rich deep colours, glowing cinematic light. Take ONLY the material and the craft from the third picture, none of its objects. "
 "Bold simple shapes that still read when the picture is as small as a postage stamp, strong contrast of light and dark. Absolutely no text, letters, numbers, logos, frame or border. ")
LAYOUT = ("LAYOUT exactly as in the FIRST attached picture: a deep navy paper night sky; on the right side ONE big white hill that looks like a snowy mountain, built from thick white and cream paper layers that form ledges, with its foot in a dark blue paper sea; "
 "a small three-masted wooden sailing ship with cream sails at the lower left, beside the hill. The whole upper left half of the picture is calm, empty, dark sky with nothing in it. ")
KIND = ("Every bird is a guanay cormorant like the one in the SECOND attached picture: slim upright body, long neck, blue-black head, neck, back and wings, a clean snow-white front, orange-red skin around the eye, a long thin pale bill with a small hook, a short stiff tail, two pink webbed feet. "
 "Each bird is whole and correctly built (one head, one bill, two legs), made of layered cut-paper feathers, and stands clearly apart from its neighbours. ")
LIGHT = ("Warm golden light from the left on the white hill, the breasts and the faces, a cool pale blue rim light along the dark backs, so that the birds on the summit stand out from the navy sky. ")
P.update({
 "colony-hill": ([SCENE, ONE, WING], KEY + LAYOUT + "THE BIRDS ARE THE SUBJECT: a noisy colony of about 25 seabirds stands all over the white hill, from its summit down to the water. " + KIND +
  "Four or five stand on the summit against the dark sky, the others in loose uneven rows on the ledges of the white slope. All are about the same size, each about one sixth of the picture height. Natural variety: most stand upright and look left or right, two stretch their necks up, two hold their wings half open to dry, one preens, one looks at us. "
  "Between the birds the white of the hill stays clearly visible, so that it still reads as a white mountain covered with dark birds. " + LIGHT),
 "colony-depth": ([SCENE, ONE, WING], KEY + LAYOUT + "THE BIRDS ARE THE SUBJECT: a colony of about 25 seabirds, seen from low down among them. In front, along the lower right, five large birds stand on a white paper ledge, each about 40 percent of the picture height; behind them about twenty more stand on the ledges of the white hill, smaller and smaller towards the summit, the last ones on the top against the dark sky. " + KIND +
  "Natural variety: most look left or right, some stretch their necks up, one holds its wings half open, the largest one in front turns its head and looks straight at us with a proud, slightly offended look. "
  "The white hill stays clearly visible between and above the birds, so that it still reads as a white mountain. " + LIGHT),
 "colony-stare": ([SCENE, ONE, WING], KEY + LAYOUT + "THE BIRDS ARE THE SUBJECT, and the picture is funny: a colony of about 25 seabirds stands in uneven rows on the ledges of the white hill, from its summit down to the water, and EVERY bird has turned its head and stares at us, very serious and a little offended, as if we had just interrupted them. " + KIND +
  "Bodies upright, some turned a little left, some a little right, heads in three-quarter view with both the bill and the eye clearly visible. All are about the same size, each about one sixth of the picture height. "
  "Between the birds the white of the hill stays clearly visible, so that it still reads as a white mountain covered with dark birds. " + LIGHT),
 "colony-same": ([SCENE, ONE], "Make the FIRST attached picture again, exactly the same in every respect: the same navy paper sky, the same white layered paper hill in the same place and size, the same sailing ship and the same paper sea, wide 16:9, flat cut-paper look, seen straight on. "
  "Add ONE thing: a colony of about 25 seabirds standing all over the white hill. " + KIND + "They stand on the edges of the hill's paper layers, layer by layer: four on the summit against the dark sky, about five on each layer below. All are the same size, each about one sixth of the picture height, with a small soft shadow on the white paper behind them. "
  "Natural variety: most look left, some look right, two stretch their necks up, two hold their wings half open to dry, one preens. No text, letters or numbers. The upper left half of the picture stays empty dark sky."),
 "sheet-poses": ([PHOTO, ONE], "A reference sheet with EIGHT separate birds in two rows of four, all in exactly the layered cut-paper look of the SECOND attached picture, all the same size, each whole and clearly apart from the others with free space around it. "
  "The first picture is a photo: use it only for the true anatomy. " + KIND + "Side views unless stated. Top row, from left to right: 1 standing tall, looking left; 2 standing relaxed with an S-shaped neck, looking left; 3 neck stretched straight up, bill pointing up; 4 head turned back over its shoulder, preening its back. "
  "Bottom row: 5 wings half open to dry, seen from the front, head to the left; 6 leaning forward and calling with an open bill, looking left; 7 standing, body to the left but the head turned to look at us; 8 resting with the neck drawn in, looking left. "
  "The background is one perfectly flat, even, pure chroma green (#00FF00) without any shadow, ground or line on it. No green on the birds, no text, no numbers."),
})
# second pass on colony-depth: a richer ship and sea, and white that looks like snow at first glance (also turned down)
DEPTH = (OUT / "colony-depth.png").resolve()
SHIP = ("SHIP: at the same place at the lower left, a little larger than now, a beautifully made layered-paper model in the craft of the SECOND attached picture: a three-masted wooden sailing ship of the 1850s, seen exactly from the side, sailing to the right; "
 "dark brown hull made of several paper planks with one golden stripe, three straight masts, each with three cream square sails slightly filled by the wind, a bowsprit with one triangular sail in front, a few thin rigging lines. Its hull sits in the water behind a small wave. "
 "SEA: calm dark blue paper waves in many thin layers with fine pale cut edges, in the craft of the sea in the second picture, but dark and quiet, so that the birds stay the stars. ")
AGAIN = "Make the FIRST attached picture again: the same composition and size of everything, the same white island, the same crowd of birds in the same places, poses and sizes, the same navy paper night sky, the same warm light from the left, wide 16:9. "
LAST = "The whole upper left half of the picture stays calm, empty, dark sky. Absolutely no text, letters, numbers, logos, frame or border."
P.update({
 "colony-ship": ([DEPTH, WING], AGAIN + "Change ONLY the small ship and the sea. " + SHIP + LAST),
 "colony-snow": ([DEPTH, WING], AGAIN + "Change ONLY two things. ONE, the ship and the sea. " + SHIP + "TWO, the white on the island looks at first glance like deep fresh SNOW: thick, soft, rounded white paper layers lie on the summit and on every ledge, hang a little over the edges and run down the cliffs in broad white tongues; "
  "between them only a few narrow edges of warm grey-beige rock show. The birds stay exactly as they are, sharp and dark against the white. " + LAST),
})
def go(n):
    refs, p = P[n]
    for k in range(2):
        try: return n, A.generate_once(p, refs, OUT / f"{n}.png")
        except Exception as e: err = str(e)[:400]
    return n, "FAILED " + err
if __name__ == "__main__":
    todo = sys.argv[1:] or [n for n in P if not (OUT / f"{n}.png").exists()]
    with cf.ThreadPoolExecutor(4) as ex:
        for x in ex.map(go, todo): print(*x, flush=True)
