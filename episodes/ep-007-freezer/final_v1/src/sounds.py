"""python -X utf8 sounds.py: writes only cN/proj/sfx.json from plan7.py (the pictures stay as they are) and copies them, with plan.json, to final_v1/ep/build_r1 for tools/score_mix.py"""
import json, shutil
from lib7 import EP, LENG, MAN, R, TRIM
from plan7 import SFX
T = EP / "final_v1" / "ep" / "build_r1"; T.mkdir(exist_ok=True); shutil.copy(R / "plan.json", T / "plan.json"); n = 0
for ch, sfx in SFX.items():
    D, out = LENG[ch], []
    for q in sfx:
        t, name, g, note = q[:4]; assert name in MAN and name != "light_run" and -.01 <= t < D - .02, (ch, q); e = {"t": round(t, 3), "sfx": name, "note": note, "gain_db": g + TRIM.get(name, 0)}
        if len(q) > 4: assert q[4] > .3, (ch, q); e["dur"] = round(min(D + .4, t + q[4]) - t, 3)
        out.append(e)
    out.sort(key=lambda e: e["t"]); s = json.dumps(out, indent=1, ensure_ascii=False); n += len(out); (T / ch / "proj").mkdir(parents=True, exist_ok=True); print(ch, len(out))
    for f in (R / ch / "proj" / "sfx.json", T / ch / "proj" / "sfx.json"): f.write_text(s, encoding="utf-8")
print(n, "sounds")
