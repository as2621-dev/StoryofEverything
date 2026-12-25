"""python -X utf8 build.py c0 [c1 ...] [-v]"""
import sys
from lib5 import build
from plan5 import P
for ch in [a for a in sys.argv[1:] if a.startswith("c")] or P: build(ch, P[ch], "-v" in sys.argv)
