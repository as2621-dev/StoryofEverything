"""A shorter copy of a part, for review clips: python -X utf8 build_part.py c1 3   -> the first three scenes of c1, up to the start of the fourth"""
import sys
import lib6
from plan6 import P, SFX
ch, n = sys.argv[1], int(sys.argv[2]); end = P[ch][n]["start"]; c = next(c for c in lib6.PLAN if c["id"] == ch); c["frames"] = round(end * lib6.FPS) + 4; lib6.LENG[ch] = c["frames"] / lib6.FPS
lib6.build(ch, P[ch][:n], [q for q in SFX[ch] if q[0] < end])
