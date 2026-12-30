"""python -X utf8 build.py c0 [c1 ...]"""
import sys
from lib7 import build
from plan7 import P, SFX
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], SFX.get(ch, ()))
