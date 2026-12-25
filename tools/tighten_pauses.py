#!/usr/bin/env python3
"""Final-pass pacing (owner note 2026-12-21: "a few sections feel too slow"): cut over-long silences in the narration
down to the structure targets, and lengthen each chapter-title pause to TITLE_GAP, applying the SAME edits to the
picture, the paragraph timeline, the chapter plan and every sound-effect cue, so word sync is kept.
The speech itself is never stretched (owner rule 2026-11-18): only silence is removed or added, a whole number of
frames at a time, at the stillest moment of the picture inside that silence.

  python tools/tighten_pauses.py episodes/<ep> build_r5 <workdir>            # plan + edited audio inputs
  python tools/tighten_pauses.py episodes/<ep> build_r5 <workdir> --video    # also write <workdir>/video.mp4

<workdir>/ep is an edited copy of the episode's mix inputs, ready for `tools/sound_mix.py <workdir>/ep build_r5`;
<workdir>/edits.json lists every edit (frame, frames added/removed, kind, the picture's jump cost).
Chapter videos: the newest build/<ch>/chapter_vN.mp4 when present, else build/<ch>/proj/chapter.mp4.
"""
import json, math, pathlib, shutil, subprocess, sys
import numpy as np
import soundfile as sf

FPS, W, H = 30, 1920, 1080
TARGET = {"chapter": 3.0, "section": 1.6, "paragraph": 1.0, "sentence": 0.75, "title": 1.8}
MIN_FR = 3  # edits smaller than this (0.1 s) are skipped
JUMP_MAX = 0.8  # a cut whose picture jump (mean abs grey-level change, 0-255) exceeds this is shortened or skipped

ep, BUILD, work = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
work.mkdir(parents=True, exist_ok=True)
# an episode can set its own targets (episode.json "pause_targets"); they also win over the script's [PAUSE Ns] lengths
_own = json.loads((ep / "episode.json").read_text(encoding="utf-8")).get("pause_targets", {}) if (ep / "episode.json").exists() else {}
TARGET.update(_own)
KEEP = json.loads((ep / "episode.json").read_text(encoding="utf-8")).get("pause_keep", []) if _own else []  # pauses (old time, s) left alone
plan = json.loads((ep / BUILD / "plan.json").read_text())
tl = json.loads((ep / "audio" / "timeline.json").read_text())
chap = {x["id"]: x.get("chapter", x["id"]) for x in json.loads((ep / "sections.json").read_text())}

# ---- chapter videos, checked against the plan
vids = []
for c in plan:
    vs = sorted((ep / BUILD / c["id"]).glob("chapter_v*.mp4"), key=lambda q: int(q.stem.split("_v")[1]))
    f = vs[-1] if vs else ep / BUILD / c["id"] / "proj" / "chapter.mp4"  # the newest chapter_vN render
    n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
    if n != c["frames"]:
        sys.exit(f"{c['id']}: {f} has {n} frames, plan says {c['frames']}")
    vids.append(f)
(work / "concat.txt").write_text("".join(f"file '{f.resolve().as_posix()}'\n" for f in vids))
total_fr = sum(c["frames"] for c in plan)

def decode(scale, pix):
    cmd = ["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "concat.txt")]
    if scale: cmd += ["-vf", f"scale={scale[0]}:{scale[1]}"]
    return subprocess.Popen(cmd + ["-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE, bufsize=1 << 24)

# ---- low-res picture for choosing where to cut
lw, lh = 96, 54
p = decode((lw, lh), "gray"); lo = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, lh, lw).astype(np.int16); p.wait()
assert len(lo) == total_fr, (len(lo), total_fr)
diff = np.r_[0, np.abs(lo[1:] - lo[:-1]).mean((1, 2))]

# ---- speech segments from the narration's energy (10 ms, 3% of peak, gaps under 0.25 s merged)
vo, SR = sf.read(ep / "audio" / "narration.wav", always_2d=True, dtype="float32")
m = vo.mean(1); hop = SR // 100; nh = len(m) // hop
r = np.sqrt((m[:nh * hop].reshape(nh, hop) ** 2).mean(1)); on = np.flatnonzero(r > r.max() * 0.03)
segs, s0, pv = [], on[0], on[0]
for k in on[1:]:
    if k - pv > 25: segs.append((s0 / 100, (pv + 1) / 100)); s0 = k
    pv = k
segs.append((s0 / 100, (pv + 1) / 100))

def para_at(t):
    return max([p for p in tl if p["start"] <= t], key=lambda p: p["start"], default=tl[0])

titles = {p["index"] for p in tl if p["text"].startswith("Chapter")}
# scripted pauses ([PAUSE Ns] after a paragraph in script_annotated.md) keep their written length: never cut below it
import re
scripted, last = {}, ""
for line in (ep / "script_annotated.md").read_text(encoding="utf-8").splitlines():
    t = line.strip(); mm = re.match(r"\[PAUSE ([\d.]+)s\]", t)
    if mm and last:
        tail = last[-40:]
        for q in tl:
            if q["text"].rstrip().endswith(tail): scripted[q["index"]] = float(mm.group(1))
    elif t and not t.startswith("[") and not t.startswith("#"): last = t
edits, seen_title = [], set()
for (a0, g0), (g1, b1) in zip(segs, segs[1:]):
    gap = g1 - g0
    if any(g0 - 0.1 <= t <= g1 + 0.1 for t in KEEP): continue
    lp, rp = para_at(g0), para_at(g1 + 0.3)
    tgt = None
    if lp["index"] in titles and lp is rp and g0 < lp["start"] + 3.5 and lp["index"] not in seen_title:
        # the pause after the title line is the LONGEST gap in its first 3.5 s (the comma pause is shorter)
        cand = [(b - a, a) for (_, a), (b, _) in zip(segs, segs[1:]) if lp["start"] <= a < lp["start"] + 3.5]
        if max(cand)[1] != g0: continue
        kind = "title"; seen_title.add(lp["index"])
    elif lp is rp: kind = "sentence"
    elif chap[lp["section"]] != chap[rp["section"]]: kind = "chapter"
    elif lp["section"] != rp["section"]: kind = "section"
    else: kind = "paragraph"
    if not _own and kind != "title" and lp is not rp and lp["index"] in scripted and abs(g0 - lp["end"]) < 0.8:
        tgt = max(scripted[lp["index"]], TARGET[kind]); kind = "scripted-" + kind
    d = round(((tgt if tgt is not None else TARGET[kind]) - gap) * FPS)
    if kind != "title" and d > 0: continue          # only titles are lengthened
    if abs(d) < MIN_FR: continue
    lo_f, hi_f = math.ceil((g0 + 0.12) * FPS), math.floor((g1 - 0.12) * FPS)
    if d < 0:
        n = min(-d, hi_f - lo_f)
        # remove frames [s, s+n): the visible jump is frame s-1 -> frame s+n; shorten the cut until it is invisible
        while n >= MIN_FR:
            best = min(range(lo_f, hi_f - n + 1), key=lambda s: np.abs(lo[s - 1] - lo[s + n]).mean())
            cost = float(np.abs(lo[best - 1] - lo[best + n]).mean())
            if cost <= JUMP_MAX: break
            n -= 2
        if n < MIN_FR: continue
        edits.append({"frame": best, "n": -n, "kind": kind, "gap": round(gap, 2), "t": round(best / FPS, 3), "jump": round(cost, 2)})
    else:
        # the silence goes in at the stillest frame of the gap; the PICTURE holds the title card's last frame before
        # the card fades (the card can fade just before or inside the gap), so the card stays up through the pause
        f = min(range(lo_f, hi_f), key=lambda f: diff[f] + diff[f + 1])
        # card frame: as it looks 0.3 s before the title line ends; hold the last frame still close to it
        k0 = round((g0 - 0.3) * FPS); hv = k0
        while hv + 1 <= f and np.abs(lo[hv + 1] - lo[k0]).mean() < 3: hv += 1
        edits.append({"frame": f + 1, "vframe": hv + 1, "n": d, "kind": kind, "gap": round(gap, 2), "t": round((f + 1) / FPS, 3), "hold": hv, "jump": 0.0})
edits.sort(key=lambda e: e["frame"])

def tmap(t):
    """old time -> new time"""
    out = t
    for e in edits:
        x0 = e["frame"] / FPS
        if e["n"] < 0:
            x1 = x0 + (-e["n"]) / FPS
            if t >= x1: out -= (-e["n"]) / FPS
            elif t > x0: out -= t - x0
        elif t >= x0: out += e["n"] / FPS
    return out

new_total = total_fr + sum(e["n"] for e in edits)
(work / "edits.json").write_text(json.dumps({"edits": edits, "old_frames": total_fr, "new_frames": new_total,
                                             "saved_s": round(-sum(e["n"] for e in edits) / FPS, 2)}, indent=1))
by = {}
for e in edits: by.setdefault(e["kind"], [0, 0.0]); by[e["kind"]][0] += 1; by[e["kind"]][1] += e["n"] / FPS
print("edits:", {k: (v[0], round(v[1], 2)) for k, v in by.items()}, "| frames", total_fr, "->", new_total,
      f"({(new_total - total_fr) / FPS:+.2f} s) | worst jump", max(e["jump"] for e in edits))

# ---- edited mix inputs
E = work / "ep"
if E.exists(): shutil.rmtree(E)
(E / "audio").mkdir(parents=True); (E / BUILD).mkdir(parents=True)
shutil.copytree(ep / "audio" / "music_r3", E / "audio" / "music_r3")
for f in ["sections.json", "episode.json"]:
    if (ep / f).exists(): shutil.copy(ep / f, E / f)
if (ep / "audio" / "verify.json").exists(): shutil.copy(ep / "audio" / "verify.json", E / "audio" / "verify.json")
# narration: remove / insert samples, last edit first, with 5 ms fades at each cut
fade = int(0.005 * SR); y = vo.copy()
for e in sorted(edits, key=lambda e: -e["frame"]):
    a = round(e["frame"] / FPS * SR)
    if e["n"] < 0:
        b = round((e["frame"] - e["n"]) / FPS * SR)
        y[a - fade:a] *= np.linspace(1, 0, fade)[:, None]; y[b:b + fade] *= np.linspace(0, 1, fade)[:, None]
        y = np.concatenate([y[:a], y[b:]])
    else:
        y = np.concatenate([y[:a], np.zeros((round(e["n"] / FPS * SR), y.shape[1]), y.dtype), y[a:]])
sf.write(E / "audio" / "narration.wav", y, SR, subtype="FLOAT")
(E / "audio" / "timeline.json").write_text(json.dumps([dict(p, start=round(tmap(p["start"]), 3), end=round(tmap(p["end"]), 3)) for p in tl], indent=1))
# plan: chapter boundaries through the map, whole frames
bounds = [round(tmap(c["start_frame"] / FPS) * FPS) for c in plan] + [new_total]
nplan = []
for i, c in enumerate(plan):
    nplan.append(dict(c, start=round(bounds[i] / FPS, 3), start_frame=bounds[i], frames=bounds[i + 1] - bounds[i],
                      duration=round((bounds[i + 1] - bounds[i]) / FPS, 3)))
(E / BUILD / "plan.json").write_text(json.dumps(nplan, indent=1))
for c, nc in zip(plan, nplan):
    f = ep / BUILD / c["id"] / "proj" / "sfx.json"
    if not f.exists(): continue
    cues = json.loads(f.read_text(encoding="utf-8"))
    for q in cues:
        q["t"] = round(tmap(c["start_frame"] / FPS + q["t"]) - nc["start_frame"] / FPS, 3)
    (E / BUILD / c["id"] / "proj").mkdir(parents=True)
    (E / BUILD / c["id"] / "proj" / "sfx.json").write_text(json.dumps(cues, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", E)

# ---- edited picture
if "--video" in sys.argv:
    fsz = W * H * 3
    dec = decode(None, "rgb24")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                            "-r", str(FPS), str(work / "video.mp4")], stdin=subprocess.PIPE, bufsize=1 << 24)
    cut, ins = {}, {}
    for e in edits:
        if e["n"] < 0:
            for k in range(e["frame"], e["frame"] - e["n"]): cut[k] = True
        else: ins[e.get("vframe", e["frame"])] = e["n"]
    written, prev = 0, None
    for i in range(total_fr):
        fr = dec.stdout.read(fsz)
        assert len(fr) == fsz, i
        if i in ins:  # hold the previous frame
            for _ in range(ins[i]): enc.stdin.write(prev); written += 1
        if i not in cut: enc.stdin.write(fr); written += 1
        prev = fr
    enc.stdin.close(); enc.wait(); dec.wait()
    assert written == new_total, (written, new_total)
    print("wrote", work / "video.mp4", written, "frames")
