"""One more picture (or a new version) for stage2.json: order(name, text, space=..., seed=.., n=..). An old picture of that name moves to raw_old/."""
import json, pathlib, shutil
H = pathlib.Path(__file__).resolve().parent; F = H / "stage2.json"; MARK = "nothing else in the picture. "; A = {x["name"]: x for x in json.loads((H / "stage1.json").read_text(encoding="utf-8"))}
def order(name, text, like=None, space="with empty space on all sides", **k):
    s2 = json.loads(F.read_text(encoding="utf-8")); x = dict(A[like or name]); p = x["prompt"]; x["name"] = name
    x["prompt"] = p[:p.index(MARK) + len(MARK)].replace("with empty space on all sides", space) + text; x.update(k); names = [y["name"] for y in s2]
    if name in names: s2[names.index(name)] = x
    else: s2.append(x)
    q = H / f"raw/{name}.png"; i = 1
    while (H / f"raw_old/{name}.{i}.png").exists(): i += 1
    if q.exists(): shutil.move(q, H / f"raw_old/{name}.{i}.png")
    F.write_text(json.dumps(s2, ensure_ascii=False, indent=1), encoding="utf-8"); print(len(s2), "jobs, last:", name)
