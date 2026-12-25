"""v8: read the whole revised script in one new take and verify each paragraph (does not touch narration.wav)."""
import sys, json, pathlib
sys.path.insert(0, "tools")
import tts_onetake as O
ep = pathlib.Path("episodes/ep-001-run-and-manhattan"); out = ep/"audio"/"onetake"
items, _ = O.paragraphs(ep)
chap = {s["id"]: s.get("chapter", s["id"]) for s in json.loads((ep/"sections.json").read_text())}
for n in map(int, sys.argv[1:]):
    w = O.get_take(out, n, items, chap, False, "primary")
    res = O.split_take(w, items)
    for (seg, l, t, r), it in zip(res, items):
        if r["flag"] != "ok" or "grew it were" in it["text"] or "Everything Interesting" in it["text"] or "worth it?" in it["text"]:
            print(n, r["index"], r["flag"], r["score"], r["wps"], round(len(seg)/O.SR,2), r["heard"])
