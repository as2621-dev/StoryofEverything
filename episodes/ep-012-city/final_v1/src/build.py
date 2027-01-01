"""python -X utf8 build.py c0 [c1 ...]   the scenes of ep-012 (plan12.py) -> cN/proj"""
import sys
from lib12 import build
from plan12 import P, SFX
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], SFX.get(ch, ()))
