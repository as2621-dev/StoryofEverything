"""python -X utf8 tryout.py name[:seconds] ...: scenes of t0/ put together as a part of their own, to look at them (bash snap.sh t0 ...)"""
import sys, lib8
S = [(a.split(":")[0], float(a.split(":")[1]) if ":" in a else 6.0) for a in sys.argv[1:]]; D = sum(s for _, s in S)
lib8.PLAN.append({"id": "t0", "frames": round(D * 30), "start_frame": 0, "sections": []}); lib8.LENG["t0"] = D; t, L = 0, []
for n, s in S: L.append(lib8.N(n, t, wipe=0)); t += s
lib8.build("t0", L)
