"""What local Whisper hears in a file, against the script.  uvx --with numpy --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" python -X utf8 hear.py <audio> [out.json]"""
import difflib, glob, json, os, pathlib, re, site, subprocess, sys
import numpy as np
for sp in site.getsitepackages():
    for d in glob.glob(os.path.join(sp, "nvidia", "*", "bin")): os.add_dll_directory(d); os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel
EP = pathlib.Path(__file__).resolve().parents[2]; f = sys.argv[1]; N = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("-", " ").replace(",", ""))
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32)
segs, _ = WhisperModel("large-v3", device="cuda", compute_type="float16").transcribe(pcm, language="en", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
w = [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2)} for s in segs for x in s.words]
if len(sys.argv) > 2: pathlib.Path(sys.argv[2]).write_text(json.dumps(w), encoding="utf-8")
tl = json.loads((EP / "final_v5" / "ep" / "audio" / "timeline.json").read_text(encoding="utf-8")); s = [(t, p["index"]) for p in tl for t in N(p["text"])]; h = [(t, k) for k, x in enumerate(w) for t in N(x["w"])]
bad = 0
for t, i, j, k, l in difflib.SequenceMatcher(None, [t for t, _ in s], [t for t, _ in h], autojunk=False).get_opcodes():
    a, b = " ".join(x for x, _ in s[i:j]), " ".join(x for x, _ in h[k:l])
    if t == "equal" or re.fullmatch(r"[\d ]+(th|st)?", b) or a.replace(" ", "") == b.replace(" ", "").replace("'", ""): continue
    bad += 1; print("%7.1f p%s %r -> %r" % (w[h[min(k, len(h) - 1)][1]]["s"], s[min(i, len(s) - 1)][1], a, b))
print(len(s), "script words,", len(h), "heard,", bad, "differences")
