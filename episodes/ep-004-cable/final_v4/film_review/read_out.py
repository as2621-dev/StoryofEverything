import json,sys,pathlib
for p in sys.argv[1:]:
    f=pathlib.Path(f"out_{p}.jsonl"); r=None
    for ln in f.read_text(encoding="utf-8",errors="replace").splitlines():
        try: d=json.loads(ln)
        except Exception: continue
        if d.get("event")=="result": r=d["result"]
    print(f"\n===== part {p}: {r and r.get('status')}"); print(r and r.get("response"))
