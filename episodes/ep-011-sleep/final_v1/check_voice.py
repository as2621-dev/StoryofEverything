"""Local Whisper (large-v3, this PC) on the finished mix and on the clean narration, paragraph by paragraph: does music or an effect cover a word?
  uv run --no-project --python 3.12 --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" --with numpy python -X utf8 final_v1/check_voice.py [paragraph ...]   (with numbers: only these, the other rows of intelligibility.json stay)"""
import difflib, glob, json, os, pathlib, re, subprocess, sys, tempfile
for sp in sys.path:
    for b in glob.glob(os.path.join(sp, "nvidia", "*", "bin")): os.environ["PATH"] = b + os.pathsep + os.environ["PATH"]; os.add_dll_directory(b)
import numpy as np
from faster_whisper import WhisperModel
F = pathlib.Path(__file__).resolve().parent; tl = json.loads((F / "film" / "audio" / "timeline.json").read_text(encoding="utf-8")); m = WhisperModel("large-v3", device="cuda", compute_type="float16")
load = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
A, B = load(F / "film" / "audio" / "narration.wav"), load(pathlib.Path(tempfile.gettempdir()) / "slp/mix/mix.wav"); norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split(); rows = []
only = [int(x) for x in sys.argv[1:]]; J = F / "intelligibility.json"
for p in tl:
    if only and p["index"] not in only: continue
    a, b = (" ".join(s.text.strip() for s in m.transcribe(x[int(max(0, p["start"] - .2) * 16000):int((p["end"] + .3) * 16000)], language="en", beam_size=5)[0]) for x in (A, B))
    r = lambda u, v: round(difflib.SequenceMatcher(None, norm(u), norm(v)).ratio(), 3); q = difflib.SequenceMatcher(None, norm(a), norm(b))
    d = [(" ".join(norm(a)[i:j]), " ".join(norm(b)[k:l])) for op, i, j, k, l in q.get_opcodes() if op != "equal"]; rows.append(dict(i=p["index"], mix_vs_clean=r(a, b), mix_vs_script=r(p["text"], b), diff=d, mix=b))
    if d: print(p["index"], r(a, b), d)
if only: old = {r["i"]: r for r in json.loads(J.read_text(encoding="utf-8"))}; old.update({r["i"]: r for r in rows}); rows = [old[i] for i in sorted(old)]
J.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(rows), "paragraphs; mix = clean in", sum(not x["diff"] for x in rows), "; lowest mix vs clean", min(x["mix_vs_clean"] for x in rows), "; lowest mix vs script", min((x["mix_vs_script"], x["i"]) for x in rows))
