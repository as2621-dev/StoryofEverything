"""Key art for the three thumbnails, for the picture model on this PC: the rich layered-paper look of the channel's earlier thumbnails (one big character on the right, calm dark sky on the left).
  uv run --no-project python -X utf8 thumb_jobs.py   -> later/5-thumbs.json (move it to queue/ for klein3.py); words are added by publish/thumbnail.html"""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
ST = ("A finished key illustration in exactly the same rich layered-paper craft, the same fine paper grain, the same warm light on the edges and the same deep navy-blue starry night background as the first reference picture, but with a different subject. No text, no letters, no numbers, no satellites, no phone. "
      "ONE clear subject, very large, in the RIGHT half of the picture; the LEFT half is only calm, dark, empty night sky with a few tiny stars. ")
J = [
 ("th-scribe", ["ref/th-captain.png"], "The subject: the head, chest and arms of a scribe in ancient Egypt, a friendly man of forty with brown skin, straight black hair cut at the chin with a short fringe, clean-shaven, in a plain white linen robe with a broad round collar of turquoise, blue and gold beads. With his right hand he presses a piece of round flat bread with a few green herbs against his own cheek. "
  "With wide astonished eyes and raised eyebrows he looks down to the left at one thin, bright, glowing light-blue wavy line that floats in the dark air in front of his chest, like the line on a screen of a hospital monitor. Its cold blue light falls on his face, his hand and his collar."),
 ("th-sleeper", ["ref/th-captain.png"], "The subject: a young man of twenty-five with short black hair and light-brown skin who is fast asleep. Only his head on a big soft white pillow and his shoulders under a dark-blue blanket are seen, from close by and from the side; he lies on his back, his face points up and is seen in profile, the top of the head to the right, eyes closed, a small happy smile. "
  "Four small round cream-coloured pads stick on his forehead, beside his eye and on his cheek, and thin red, blue and yellow wires run from them over the pillow to the right. A soft cold blue light falls on his face from above."),
 ("th-whale", ["ref/th-pigeon.png", "raw/whale.png"], "The subject: a huge friendly humpback whale, the same animal as in the second reference picture with correct natural anatomy, made in the rich layered-paper craft of the first reference picture; it swims through the night sky from right to left, softly glowing light blue, and fills the right two thirds of the picture. "
  "On its back sits a small nine-year-old girl with dark-brown shoulder-long hair in dull-red pajamas and holds on with both hands, laughing. Far below, along the bottom edge, the small dark roofs of a sleeping town with a few warm yellow windows."),
]
out = [dict(name=n, refs=r, w=1920, h=1088, seed=21, n=3, prompt=ST + p) for n, r, p in J]
(H / "later/5-thumbs.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8"); print(len(out), "thumbnail pictures,", sum(j["n"] for j in out), "tries")
