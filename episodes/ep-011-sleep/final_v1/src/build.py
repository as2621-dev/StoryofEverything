"""python -X utf8 build.py [c0 c1 ...]: writes the parts of plan.py as HyperFrames projects cN/proj"""
import sys
from lib import build
from plan import P, SFX
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], SFX.get(ch, ()))
