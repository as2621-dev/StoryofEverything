"""python -X utf8 add_redo.py list.json : put new prompts (name, seed, text; size and references from the first list) into redo.json"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; A = {j["name"]: j for f in ("stage1.json", "stage2.json") for j in json.loads((H / f).read_text(encoding="utf-8"))}; f = H / "redo.json"; R = {j["name"]: j for j in json.loads(f.read_text(encoding="utf-8"))} if f.exists() else {}
P = "Flat 2D paper-cutout illustration in exactly the same style as the reference picture, but of a completely different place: flat muted colours, very faint paper grain, clean scissor-cut edges, soft simple shading. A quiet, empty, deserted place that fills the whole frame to all four edges, seen straight from the side at eye level. "
for n, seed, text, *more in json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")): R[n] = {**A[n], **(more[0] if more else {}), "seed": seed, "prompt": (P if n.startswith("b-") else "") + text}
f.write_text(json.dumps(list(R.values()), indent=1, ensure_ascii=False), encoding="utf-8"); print(len(R), "to do again:", " ".join(R))
