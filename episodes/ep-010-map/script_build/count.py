"""Counts words, sentence lengths and forbidden words in a narration file. Code counts, not the model.

python episodes/ep-010-map/script_build/count.py <file.md>
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
text = pathlib.Path(sys.argv[1]).read_text("utf-8")
WORD = r"[A-Za-z0-9'’]+(?:-[A-Za-z0-9]+)*"
scenes = re.findall(r"^## (.*?)\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
total = pauses = 0
for title, body in scenes:
    pauses += sum(float(x) for x in re.findall(r"\[PAUSE ([\d.]+)s\]", body))
    body = re.sub(r"\[[^\]]*\]", "", body)
    n = len(re.findall(WORD, body))
    total += n
    lens = [len(re.findall(WORD, s)) for s in re.split(r"(?<=[.?!])[\"”]?\s+", body.strip()) if s.strip()]
    runs = [i for i in range(len(lens) - 3) if len(set(lens[i:i + 4])) == 1]
    print(f"{title:24s} {n:4d} words  longest {max(lens):2d}  {lens}{'  SAME LENGTH x4' if runs else ''}")
print(f"total {total} words, scripted pauses {pauses:.1f} s, about {total / 152:.1f} minutes at the pace of our finished films (152 words a minute, pauses inside)")
bad = ["imagine", "picture this", "here is the thing", "but wait", "hold on", "little did", "in other words", "turns out to be true", "remember", "incredible", "amazing",
       "brilliant", "genius", "unfortunately", "however", "furthermore", "and then,", "journey", "fascinating", "literally", "angle", "latitude", "meridian", "circumference",
       "projection", "parallax", "triangulation", "sonar", "tectonic", "rift", "catalogue", "must have", "sort of", "stuff", "a bunch of", "—", "–", ";", "!", " (", "don't", "doesn't",
       "isn't", "it's", "didn't", "that's", "wasn't", "couldn't"]
spoken = " ".join(re.sub(r"\[[^\]]*\]", "", b) for _, b in scenes)
hits = [b for b in bad if (re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", spoken.lower()) if b[0].isalpha() else b in spoken)]
print("forbidden:", hits or "none")
starts = re.findall(r"(?:^|(?<=[.?!] )|(?<=[.?!]\" )|(?<=\n))(So|But|And|Now)\b", spoken)
print("sentences that start with:", {w: starts.count(w) for w in ("So", "But", "And", "Now")})
