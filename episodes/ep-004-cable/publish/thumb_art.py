"""Key art for the second set of thumbnails: full scenes in the layered-paper look of the channel banner, made by Antigravity's image tool.
python thumb_art.py [name ...]   -> thumb_art/<name>.png (no text in the pictures; thumbnail2.html adds it)"""
import concurrent.futures as cf, pathlib, sys
sys.path.insert(0, r"E:/Youtube/History of Old America/tools")
import agy_images as A
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; ROOT = EP.parents[1]; OUT = H / "thumb_art"; OUT.mkdir(exist_ok=True)
raw = lambda n: next(p for p in (EP / f"build_r5/art/raw/{n}.png", EP / f"build_r4/art/raw/{n}.png") if p.exists()).resolve()
LEFT, RIGHT = (ROOT / "branding/art/wing-left.png").resolve(), (ROOT / "branding/art/wing-right.png").resolve()
STYLE = ("A finished, beautiful key illustration for a video, wide 16:9, in exactly the material and craft of the attached layered-paper landscapes: "
 "a handmade diorama of many stacked sheets of thick textured paper, crisp scissor-cut edges with a thin pale rim, soft real shadows between the layers, fine paper grain, "
 "rich deep colours and glowing cinematic light. Take ONLY the material, craft and richness from the attached landscapes, not their objects or layout. "
 "ONE clear subject, bold simple shapes that still read when the picture is as small as a postage stamp, strong contrast of light and dark, calm uncluttered space around the subject. "
 "Correct natural proportions. Absolutely no text, letters, numbers, labels, logos, arrows, frame or border. Keep the bottom right corner free of anything important. ")
P = {
"whale": ([LEFT, RIGHT], "SCENE: the deep sea near the sea floor, seen from the side. One very large sperm whale glides calmly from right to left through the middle of the picture, its whole body visible, about half as wide as the picture, dark slate-blue with paler paper folds, a small calm eye. "
 "Far below the whale one single slim cable lies on the pale sandy sea floor and runs in one gentle curve across the whole width of the picture, from the left edge to the right edge. The cable is thin compared with the whale and shines with warm golden light along its whole length; its glow lights the sand around it and the belly of the whale from below. "
 "Small paper rocks and a few low sea plants on the floor, a few tiny fish. Layer after layer of blue paper water behind, turquoise near the top with soft shafts of light from the far surface, deep navy at the sides. The gold of the cable is the only warm colour. "
 "Keep the top quarter of the picture calm open water with nothing in it."),
"pigeon": ([raw("pigeon-stand"), LEFT, RIGHT], "SCENE: a funny, proud portrait of the homing pigeon of the first attached picture (same blue-grey bird, dark neck with a green and violet shimmer, round orange eye), made in the rich layered-paper craft of the other two pictures. The pigeon is HUGE: head and chest fill the right half of the picture from the bottom edge almost to the top edge. "
 "It faces the viewer in three-quarter view and looks straight at us with one big bright orange eye, chest out, very serious. It holds a small folded cream-coloured letter with a red wax seal crosswise in its beak. Every feather is a separate piece of cut paper. "
 "Behind it a deep navy night sky with fine stars, and far away in the upper left three small modern satellites, each with one long blue solar panel, crossing the sky in a line. Warm golden light from the lower left on the bird's chest and face, cool blue rim light on its back. "
 "Keep the left half of the picture calm dark sky, apart from the three small satellites near the top edge."),
"deep": ([raw("great-eastern"), LEFT, RIGHT], "SCENE: a cut through the ocean from the surface to the floor, two miles deep. At the top right, on a narrow strip of sea with thin white wave lines under a glowing golden and peach dawn sky, floats the giant iron steamship of 1866 from the first attached picture (black hull, five funnels, six masts, big paddle wheel), seen exactly from the side, about a third as wide as the picture. "
 "From its front end one thin pale rope drops straight down through the whole height of the picture, through eight wavy layers of paper water that go from bright turquoise at the top to nearly black navy at the bottom. On the dark sea floor at the very bottom an iron hook with five claws hangs on the end of the rope and has just caught one slim cable, and at that spot a warm golden light shines out and lights the sand. "
 "The depth is the subject: the ship is small, the water is enormous. The sky and the ship take only the top quarter. Keep the left half of the water calm and empty."),
"globe": ([(H / "globe_ref.png").resolve(), LEFT, RIGHT], "SCENE: the Earth seen from space at night, one huge round globe that fills the picture from top to bottom, its centre a little right of the middle, with the ATLANTIC OCEAN in its centre. Follow the first attached picture exactly for the shape and place of the continents and for the course of the lines: North America upper left, South America lower left, Europe upper right, Africa right. "
 "The land is made of thick layered paper in dark sage green and sand with small warm city lights along the coasts; the ocean is deep layered teal and navy paper with fine white wave lines. The lines of the first picture are slim cables lying on the sea floor: they shine bright gold, start and end at the coasts, and their glow lights the water around them. "
 "Around the globe a thin turquoise shimmer of air, then a deep navy sky with fine stars. No satellites, no clouds."),
"starlinks": ([(OUT / "pigeon.png").resolve(), raw("starlink")], "Make the FIRST attached picture again, exactly the same in every respect: the same paper pigeon with the same letter in the same place and size, the same dark navy paper sky, stars, light and colours, wide 16:9. "
 "Change ONLY the three small satellites at the upper left: each one becomes a Starlink internet satellite like the one in the SECOND attached picture: one small, thin, flat rectangular body and, rising from it, ONE single long blue solar panel made of a row of rectangular cells, like a tall sail. No second wing, no dish, no gold foil. "
 "They fly in a line at the same three places, a little larger than the old ones, all tilted the same way, as crisp layered cut paper with a small soft shadow. No text, letters, numbers or logos."),
}
def go(n):
    refs, p = P[n]
    for k in range(2):
        try: return n, A.generate_once((p if n == "starlinks" else STYLE + p), refs, OUT / f"{n}.png")
        except Exception as e: err = str(e)[:400]
    return n, "FAILED " + err
if __name__ == "__main__":
    todo = sys.argv[1:] or [n for n in P if not (OUT / f"{n}.png").exists()]
    with cf.ThreadPoolExecutor(4) as ex:
        for x in ex.map(go, todo): print(*x, flush=True)
