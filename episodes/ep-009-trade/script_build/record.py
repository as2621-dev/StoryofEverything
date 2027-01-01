"""Reads the whole script once (paid, no graphics card needed): audio/onetake/take_N.wav. The check with Whisper is tools/tts_onetake.py afterwards, behind the graphics-card lock.
  uvx --with "google-genai>=2.32.0" --with numpy --with soundfile python -X utf8 episodes/ep-009-trade/script_build/record.py 1"""
import json, pathlib, sys, time
E = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(E.parents[1] / "tools"))
import tts_onetake as O
items, _ = O.paragraphs(E); chap = {s["id"]: s["chapter"] for s in json.loads((E / "sections.json").read_text(encoding="utf-8"))}; t = time.time()
w = O.get_take(E / "audio/onetake", int(sys.argv[1]), items, chap, False, "primary"); i = O.sf.info(str(w)); print(w.name, round(i.duration, 1), "s of speech,", round(time.time() - t), "s to make, about $%.2f" % (i.duration * 25 * 9e-6))
