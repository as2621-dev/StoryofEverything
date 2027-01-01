"""python -X utf8 build.py c0 [c1 ...]: the scenes of plan8.py -> cN/proj"""
import sys
from lib8 import build
from plan8 import P
from snd import assemble
import snd_a, snd_b, snd_c
SFX = assemble({"c0": snd_a.C0, "c1": snd_a.C1, "c2": snd_a.C2, "c3": snd_b.C3, "c4": snd_b.C4, "c5": snd_c.C5, "c6": snd_c.C6})
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], SFX.get(ch, ()))
