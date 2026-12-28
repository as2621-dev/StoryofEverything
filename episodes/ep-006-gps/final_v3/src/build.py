"""python -X utf8 build.py c0 [c1 ...]"""
import sys
from lib6 import build
from plan6 import P, SFX
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], SFX.get(ch, ()))
