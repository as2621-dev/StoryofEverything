"""Every word of the new narration with its time -> audio/words.json ([{w, s, e}], seconds of audio/narration.wav). Each paragraph is heard by itself (local Whisper on the graphics card, never an API): on a long file Whisper repeats words at the edges of its 30 s windows.
  uvx --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" --with "google-genai>=2.32.0" --with numpy --with soundfile python -X utf8 final_v1/words.py"""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(R.parents[2] / "tools"))
import tts_onetake as O
A = R.parent / "audio"; x = O.load(A / "narration.wav", 16000); m = O.T.load_whisper(); out = []
for p in json.loads((A / "timeline.json").read_text(encoding="utf-8")):
    a, b = max(0, p["start"] - .1), p["end"] + .15; ss, _ = m.transcribe(x[int(a * 16000):int(b * 16000)], language="en", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    ws = [{"w": w.word.strip(), "s": round(a + float(w.start), 3), "e": round(a + float(w.end), 3)} for s in ss for w in s.words]; ws = [w for w in ws if w["s"] < p["end"] + .02]; out += ws
    if ws[-1]["w"].lower().strip(".") == "you" and ws[-2]["w"].lower() == "thank": out = out[:-2]; print("  thrown out: 'thank you' in the silence after paragraph", p["index"])
(A / "words.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8"); print(len(out), "words")
