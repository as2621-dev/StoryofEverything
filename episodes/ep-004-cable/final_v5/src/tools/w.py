"""Every new word with its refined time in the part:  python -X utf8 tools/w.py c5 36 41   (paragraphs from..to)   [old]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from lib5 import OLDW, NEWW, OLD0, NEW0
o = sys.argv[-1] == "old"; D, O = (OLDW, OLD0) if o else (NEWW, NEW0); a = [x for x in sys.argv[1:] if x != "old"]
for p in range(int(a[1]), int(a[-1]) + 1): s, t = D[p]; print(f"p{p}:", " ".join(f"{w}@{'?' if x is None else round(x - O[a[0]], 2)}" for w, x in zip(s, t)))
