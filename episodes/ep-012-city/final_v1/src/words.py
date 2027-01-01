"""the words of a part with their times: python -X utf8 words.py c0"""
import sys
from lib12 import EPW, TL, CH, LENG, START
for ch in sys.argv[1:]:
    print(f"== {ch} {LENG[ch]:.2f} s, starts at {START[ch]:.2f}")
    for p in TL:
        if CH[p["section"]] == ch: print(f"[{p['index']} {p['section']}] " + " ".join(f"{w}@{a:.1f}" if i % 3 == 0 or a - EPW[p['index']][i - 1][2] > .3 else w for i, (w, a, b) in enumerate(EPW[p["index"]])) + f" |{EPW[p['index']][-1][2]:.1f}")
