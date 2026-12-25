"""Compare full takes: pace, level and pitch per paragraph, leftovers after the last word.  uvx --with numpy --with soundfile python takes.py"""
import json, pathlib, re, difflib, sys
import numpy as np, soundfile as sf
EP = pathlib.Path(__file__).resolve().parents[2]; O = EP / "audio" / "onetake"; sys.path.insert(0, str(EP.parents[1] / "tools"))
NUM = {"1850": "eighteen fifty"}
def f0(x, sr):
    # autocorrelation pitch on voiced 40 ms frames
    n = int(.04 * sr); out = []
    for i in range(0, len(x) - n, int(.02 * sr)):
        w = x[i:i + n] - x[i:i + n].mean(); e = np.sqrt((w ** 2).mean())
        if e < .02: continue
        r = np.correlate(w, w, "full")[n - 1:]; lo, hi = int(sr / 260), int(sr / 65); k = lo + np.argmax(r[lo:hi])
        if r[k] > .5 * r[0]: out.append(sr / k)
    return np.median(out) if out else 0
import tts_onetake as T
items, _ = T.paragraphs(EP); res = {}
for n in (6, 7, 8):
    segs = T.split_take(O / f"take_{n}.wav", items); rows = []
    for (seg, lead, tail, rep), it in zip(segs, items):
        w = len(it["text"].split()); lv = 10 * np.log10((seg[np.abs(seg) > .01] ** 2).mean() + 1e-12); rows.append((60 * w / (len(seg) / T.SR), lv, f0(seg[: 12 * T.SR], T.SR), rep["heard"]))
    res[n] = rows; L = [r for r, it in zip(rows, items) if len(it["text"].split()) >= 12]
    p, l, f = (np.array([r[k] for r in L]) for k in range(3)); d = np.abs(np.diff(p))
    print(f"take {n}: pace {p.mean():.0f} wpm sd {p.std():.0f} min {p.min():.0f} max {p.max():.0f} | step between neighbours mean {d.mean():.0f} max {d.max():.0f} | level sd {l.std():.2f} dB range {np.ptp(l):.1f} | pitch {f.mean():.0f} Hz sd {f.std():.1f} range {np.ptp(f):.0f} | first 10 vs last 10: pace {p[:10].mean():.0f}/{p[-10:].mean():.0f} level {l[:10].mean():.1f}/{l[-10:].mean():.1f} pitch {f[:10].mean():.0f}/{f[-10:].mean():.0f}")
print("\n idx words " + "  ".join(f"t{n}: wpm  dB   Hz" for n in res))
for k, it in enumerate(items): print(f"{k:3d} {len(it['text'].split()):4d}   " + "  ".join(f"{res[n][k][0]:4.0f} {res[n][k][1]:6.1f} {res[n][k][2]:4.0f}   " for n in res), it["text"][:46])
print("\nrush = words spoken above 190 wpm, weighted; jumps = neighbours that differ by more than 45 wpm")
for n, rows in res.items():
    w = np.array([len(it["text"].split()) for it in items]); p = np.array([r[0] for r in rows]); big = w >= 12
    print(f"take {n}: rush {((p - 190).clip(0) * w)[big].sum() / w.sum():.2f}  paragraphs over 190: {[(k, round(p[k])) for k in np.flatnonzero(big & (p > 190))]}  jumps {[(k, round(p[k]), round(p[k + 1])) for k in range(len(p) - 1) if big[k] and big[k + 1] and abs(p[k + 1] - p[k]) > 45]}")
print("\nseconds of speech per part of the film")
sec = {}
for k, it in enumerate(items): sec.setdefault(it["section"], []).append(k)
print("take  " + "  ".join(f"{s:>5s}" for s in sec) + "   sum")
for n, rows in res.items():
    d = [len(it["text"].split()) / r[0] * 60 for it, r in zip(items, rows)]; print(f"  {n}   " + "  ".join(f"{sum(d[k] for k in ks):5.1f}" for ks in sec.values()) + f"  {sum(d):6.1f}")
for k in range(28, 55): print(k, " ".join(f"{res[n][k][0]:5.0f}" for n in res), items[k]["text"][:60])
