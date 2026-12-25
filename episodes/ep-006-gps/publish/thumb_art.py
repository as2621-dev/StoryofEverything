"""Key art for the thumbnails of The Dot (GPS): full scenes in the layered-paper look of the channel banner, made by Antigravity's image tool.
python thumb_art.py [name ...]   -> thumb_art/<name>.png (no text in the pictures; thumbnail.html adds it). The tool takes 3 reference pictures at most."""
import concurrent.futures as cf, pathlib, sys
sys.path.insert(0, r"E:/Youtube/History of Old America/tools")
import agy_images as A
H = pathlib.Path(__file__).resolve().parent; EP = H.parent; ROOT = EP.parents[1]; OUT = H / "thumb_art"; OUT.mkdir(exist_ok=True)
raw = lambda n: (EP / f"build_r1/art/raw/{n}.png").resolve()
RIGHT, PIGEON = (ROOT / "branding/art/wing-right.png").resolve(), (ROOT / "episodes/ep-004-cable/publish/thumb_art/pigeon.png").resolve()
STYLE = ("A finished, beautiful key illustration for a video, wide 16:9, in exactly the material and craft of the attached layered-paper pictures: "
 "a handmade diorama of many stacked sheets of thick textured paper, crisp scissor-cut edges with a thin pale rim, soft real shadows between the layers, fine paper grain, "
 "rich deep colours and glowing cinematic light. Take ONLY the material, craft and richness from the pigeon picture (and the landscape, if there is one), not their objects or layout. "
 "ONE clear subject, bold simple shapes that still read when the picture is as small as a postage stamp, strong contrast of light and dark, calm uncluttered space around the subject. "
 "Correct natural proportions. Absolutely no text, letters, numbers, labels, logos, arrows, frame or border. Keep the bottom right corner free of anything important. ")
SAT = ("like the GPS satellite on the left of the picture with the green ground: a box-shaped body wrapped in gold foil, a flat plate with a cluster of short white spikes (its antennas) on the side that points down to the Earth, and ONE long blue solar wing on the left and ONE on the right")
P = {
"captain": ([raw("officers"), raw("space"), PIGEON], "SCENE: a funny, proud portrait of an old sea captain of about the year 1700, made in the rich layered-paper craft of the pigeon picture. An invented man, not any real person. The captain is HUGE: head, chest and one raised hand fill the right half of the picture from the bottom edge almost to the top edge. "
 "He wears a big black three-cornered hat with a thin gold edge, a dark navy coat with gold buttons and a white neckcloth, as in the first attached picture; he has a weathered face, bushy grey eyebrows, a full grey beard made of many curled strips of cut paper. "
 "In his raised right hand, in front of his chest and tilted a little towards us, he holds a modern smartphone, held upright and seen from the front. The screen shows only a simple pale map with a few plain streets and, in the middle, ONE big bright blue dot with a thick white ring around it and a soft pale blue circle around that. The blue dot glows strongly and lights his beard, cheeks and hat from below with blue light. "
 "He stares down at the dot with wide, astonished eyes and raised eyebrows. "
 f"Behind him a deep navy night sky with fine stars and one large, bright golden star; far away in the upper left two small satellites cross the sky, each one exactly {SAT}. "
 "Warm golden light from the left on the edge of his hat and shoulder. Keep the lower left half of the picture calm dark sky with nothing in it."),
"blind": ([raw("space"), PIGEON, RIGHT], f"SCENE: one HUGE satellite high above the night side of the Earth, a funny calm character. It is built {SAT}. The gold body is big, right of the middle of the picture, about a third as wide as the picture; the two blue wings reach far out to both sides, the right one runs out of the picture. The whole satellite is tilted a little. "
 "On the front of its gold body it has two big, round, friendly eyes that are CLOSED: two large smooth eyelids of gold paper with one thick dark curved line of eyelashes each, like somebody who sleeps deeply and peacefully. No mouth, no nose, no hands. "
 "Along the bottom of the picture lies the curved edge of the Earth at night: dark blue land and sea of layered paper with small warm city lights, a thin turquoise line of air above it. In the lower right middle of the Earth, ONE single bright blue dot with a thick white ring and a soft pale blue circle around it shines clearly, far below the satellite. "
 "Deep navy sky with fine stars. Warm golden light on the gold body, cool blue rim light on the wings. Keep the left third of the picture calm dark sky: only the tip of the left wing may reach into it, in the upper part."),
"dot": ([raw("ship3"), PIGEON, RIGHT], "SCENE: night on the open sea. Instead of the moon, ONE enormous, perfectly round, bright BLUE disc rises out of the sea on the right side of the picture: the location dot of a phone map. It is a flat smooth disc of clear bright azure blue paper with a thick, clean white ring around its edge, and around that a wide, soft, pale blue circle of light on the navy sky. The disc with its white ring is about two thirds as high as the picture; its lowest part is hidden behind the waves. It is NOT a moon and NOT a planet: no craters, no clouds, no land on it, only clean plain blue. "
 "In front of the disc, exactly in its middle, sails the old three-masted wooden ship of the first attached picture, seen from the side, with all its cream sails set, crisp against the blue, about half as wide as the disc. "
 "The sea is made of many layers of dark teal and navy paper waves with thin white crests; the blue light of the disc lies on the water as a broad shining path towards us. Deep navy night sky with fine stars. "
 "Keep the whole left half of the picture calm dark sky and low dark sea with nothing in it."),
"gps": ([(OUT / "captain.png").resolve(), raw("space")], "Make the FIRST attached picture again, exactly the same in every respect: the same old captain with the same face, hat, beard, coat, hand and phone in the same place and size, the same dark navy paper sky, the same golden star, small stars, light and colours, wide 16:9. "
 "Change ONLY the two small satellites at the upper left: each one becomes a small GPS satellite like the one on the LEFT of the SECOND attached picture (the one with the green ground): a box-shaped body wrapped in gold foil, a flat white plate with a cluster of short white spikes under the body, and one long blue solar wing on each side. No round dish. "
 "They fly at the same two places, about one and a half times as large as the old ones, both tilted the same way, as crisp layered cut paper with a small soft shadow. No text, letters, numbers or logos."),
}
def go(n):
    key, _, take = n.partition("-"); refs, p = P[key]; err = ""
    for k in range(2):
        try: return n, A.generate_once(p if key == "gps" else STYLE + p, refs, OUT / f"{n}.png")
        except Exception as e: err = str(e)[:400]
    return n, "FAILED " + err
if __name__ == "__main__":
    todo = sys.argv[1:] or [n for n in P if not (OUT / f"{n}.png").exists()]
    with cf.ThreadPoolExecutor(3) as ex:
        for x in ex.map(go, todo): print(*x, flush=True)
