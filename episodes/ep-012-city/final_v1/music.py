"""Writes music_plan.json: which piece of our own score (score/README.md) plays from which paragraph on; inside a paragraph the time comes from the words, so it stays right when the voice changes.
  python -X utf8 final_v1/music.py"""
import json, pathlib, sys
EP = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(EP / "build_r1"))
W = json.loads((EP / "final_v1/film/audio/words.json").read_text(encoding="utf-8")); T = json.loads((EP / "final_v1/film/audio/timeline.json").read_text(encoding="utf-8"))
def at(p, first):
    """film time of these words in paragraph p"""
    q = next(x for x in T if x["index"] == p); L = [z for z in W if q["start"] - .1 <= z["s"] < q["end"]]; n = lambda s: "".join(c for c in s.lower() if c.isalnum()); f = [n(x) for x in first.split()]
    return next(round(L[i]["s"], 2) for i in range(len(L)) if [n(z["w"]) for z in L[i:i + len(f)]] == f)
C = [[0, "theme"], [1, "wonder"], [2, "rest"], [3, "excited"],
     [5, "everyday"], [7, "curious"], [8, "everyday"], [9, "curious"], [10, "everyday"], [10, "excited", at(10, "sometimes when")], [11, "wonder"], [12, "curious"],
     [13, "everyday"], [15, "curious"], [16, "tense"], [17, "everyday"], [18, "wonder"], [18, "tense", at(18, "but the villages")],
     [19, "everyday"], [21, "curious"], [22, "everyday"], [23, "curious"], [24, "excited"], [25, "wonder"], [25, "tense", at(25, "but all")],
     [26, "curious"], [28, "everyday"], [29, "excited"], [30, "curious"], [31, "wonder"], [31, "sad", at(31, "but then")],
     [32, "excited"], [34, "wonder"], [35, "curious"], [36, "everyday"], [37, "excited"], [37, "sad", at(37, "cyrus")], [38, "excited"], [39, "wonder"],
     [40, "everyday"], [41, "theme"], [42, "wonder"], [43, "everyday"], [44, "curious"], [45, "outro"], [46, "theme"]]
(EP / "music_plan.json").write_text('{"cues": [\n' + ",\n".join(" " + json.dumps(c) for c in C) + '\n], "end_up": 5}\n', encoding="utf-8"); print(len(C), "cues"); print([c for c in C if len(c) > 2])
