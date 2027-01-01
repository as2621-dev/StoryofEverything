"""Lead pictures of Wikipedia pages (only files on Commons, so with a free licence) -> photos/<name>.jpg, SHAPE references only."""
import json, pathlib, sys, time, urllib.error, urllib.parse, urllib.request
UA = {"User-Agent": "reference-finder/1.0"}
def get(u):
    for _ in range(12):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(int(e.headers.get("retry-after") or 20) + 3)
    raise RuntimeError("still refused")
for a in sys.argv[1:]:
    name, title = a.split("=", 1)
    try:
        d = json.loads(get("https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(title, safe="")))
        src = d.get("originalimage", {}).get("source", "").split("?")[0]; th = d.get("thumbnail", {}).get("source", "").split("?")[0].replace("/330px-", "/1280px-")
        if "/commons/" not in src: print(name, "NO FREE PICTURE", src, flush=True); continue
        w = d["originalimage"]["width"]; u = th if w > 1280 and "/1280px-" in th else src
        b = get(u); pathlib.Path("photos", name + pathlib.Path(urllib.parse.unquote(src)).suffix.lower()).write_bytes(b); print(name, len(b), w, src, flush=True)
    except Exception as e: print(name, "ERROR", e, flush=True)
    time.sleep(8)
