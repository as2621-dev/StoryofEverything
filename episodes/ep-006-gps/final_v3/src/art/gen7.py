"""ep-006, new pictures for shot 1 of cut v3 (owner's note of 2026-12-28): the girl as a jointed paper puppet, her own hand with the phone, and her back.
Same generator and style text as gen6.py (ep-004's gen.py). python -X utf8 art/gen7.py name ...   -> raw/<name>.png"""
import concurrent.futures as cf, importlib.util, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; V4 = pathlib.Path(r"E:/Youtube/Story of Everything/episodes/ep-004-cable/build_r4/art")
s = importlib.util.spec_from_file_location("gen4", V4 / "gen.py"); g4 = importlib.util.module_from_spec(s); s.loader.exec_module(g4)
GIRL = "the SAME young woman as in the first attached picture (same face, same short dark bob hair, same mustard-yellow jacket, same slate-grey backpack, same light peach skin)"
P = {
"girl-kit": (["girl-ref"], g4.G + "Subject: " + GIRL + ", taken apart into the separate pieces of a jointed paper puppet for animation. A cut-out sheet: exactly FOUR SEPARATE pieces side by side in one row, with wide empty gaps of the flat background between them; nothing touches or overlaps, nothing is cut off by the image edge, no dividing lines, no frames, no pins, no labels. Every piece keeps the colours, the clean line work and the three-quarter view facing RIGHT of the first attached picture, and all pieces are drawn at the same scale. "
  "FIRST piece, at the left: her HEAD only, with hair and a short bare neck: eyes open, looking ahead to the right, a light friendly smile. "
  "SECOND piece: her TORSO only: the closed mustard-yellow jacket with collar, zip and one slanted pocket, and the slate-grey backpack on her back with both shoulder straps. NO head, NO arms, NO hands and NO legs: where an arm would begin, the side of the jacket is smooth plain mustard-yellow, because the arms are separate pieces; it ends below in the straight lower hem of the jacket. "
  "THIRD piece: ONE of her ARMS only, hanging straight down: a long mustard-yellow sleeve with a rounded shoulder end at the top and a cuff, and below it her small relaxed hand with the fingers pointing down. "
  "FOURTH piece, at the right: ONE of her LEGS only, straight down: a long dark blue trouser leg with a rounded hip end at the top, a bit of bare ankle and one white sneaker that points to the RIGHT."),
"girl-phone": (["girl-ref", "phone-hand"], g4.G + "A cut-out sheet: exactly TWO SEPARATE subjects side by side, with a wide empty gap of the flat background between them; nothing touches or overlaps, no dividing lines, no frames. "
  "LEFT half: the RIGHT hand of " + GIRL + ", holding a modern smartphone upright, straight-on front view, in exactly the composition of the second attached picture: the forearm comes up from the BOTTOM edge of the image, the fingers hold the phone from behind and show at its left side, the thumb rests at its right side. But it is HER hand: a slim young woman's hand with slender fingers and short plain nails, light peach skin, and the sleeve is her MUSTARD-YELLOW jacket sleeve with its cuff. The phone has a thin dark slate frame with rounded corners and one completely plain, empty, flat pale cream screen, a perfect upright rectangle with rounded corners. The hand and phone fill the full image height. "
  "RIGHT half: the same young woman seen FROM BEHIND, over her right shoulder, as in an over-the-shoulder shot: the back of her head with the short dark bob hair, her face turned away from us to the right so that only a little of her cheek and ear shows at the right side of the hair, the collar and both shoulders of the mustard-yellow jacket, and the top half of the slate-grey backpack on her back with its two straps. She is cut off in one straight horizontal line by the lower image edge at the middle of the back. No arms or hands in front of her, no phone in this half. She fills the full image height."),
}
SAILOR = "the SAME sailor of three hundred years ago as in the first attached picture (same face, same red knitted cap, same dark blue shirt-jacket, same wide cream trousers, bare feet, same skin colour)"
P["sailor-kit"] = (["sailor-ref", "girl-kit"], g4.G + "Subject: " + SAILOR + ", taken apart into the separate pieces of a jointed paper puppet for animation, laid out like the pieces in the second attached picture. A cut-out sheet: exactly FIVE SEPARATE pieces side by side in one row, with wide empty gaps of the flat background between them; nothing touches or overlaps, nothing is cut off by the image edge, no dividing lines, no frames, no pins, no labels. Every piece keeps the colours and the clean line work of the first attached picture, faces RIGHT, and all pieces are drawn at the same scale. "
  "FIRST piece, at the left: his HEAD only, with the red cap and a short bare neck: he looks straight ahead to the right, level, eyes open, calm. "
  "SECOND piece: his TORSO only: the dark blue shirt-jacket with its row of buttons and its collar. NO head, NO arms, NO hands and NO legs: where an arm would begin, the side of the jacket is smooth plain dark blue, because the arms are separate pieces; it ends below in the straight lower hem of the jacket. "
  "THIRD piece: ONE of his ARMS only, hanging straight down: a long dark blue sleeve with a rounded shoulder end at the top, and below it his relaxed hand with the fingers pointing down. "
  "FOURTH piece: ONE of his LEGS only, straight down: a long wide cream trouser leg with a rounded hip end at the top, a bit of bare ankle and one bare foot that points to the RIGHT. "
  "FIFTH piece, at the right: ONE of his HANDS only, open and flat, held level with the palm down and the fingers together pointing to the RIGHT, as when a man shades his eyes, with a bit of the dark blue cuff at its left end.")
def go(n):
    refs, p = P[n]; err = ""
    for k in range(2):
        try: return n, g4.A.generate_once(g4.STYLE + p, [(H / "raw" / f"{x}.png").resolve() for x in refs], H / "raw" / f"{n}{sys.argv[2] if len(sys.argv) > 2 and sys.argv[2].startswith('_') else ''}.png")
        except Exception as e: err = str(e)[:300]
    return n, "FAILED " + err
if __name__ == "__main__":
    with cf.ThreadPoolExecutor(4) as ex:
        for x in ex.map(go, [a for a in sys.argv[1:] if not a.startswith("_")]): print(*x, flush=True)
