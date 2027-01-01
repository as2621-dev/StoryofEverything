"""Free-licence photos on Wikimedia Commons as SHAPE references for the picture generator (never shown in the film).
python find_photos.py "search words" ...   lists title | licence | size | url; waits as long as the site asks"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
def get(q):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrsearch": q,
        "gsrnamespace": 6, "gsrlimit": 10, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1280, "iiextmetadatafilter": "LicenseShortName|DateTimeOriginal"})
    for _ in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "reference-finder/1.0"}), timeout=40)).get("query", {}).get("pages", {})
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(int(e.headers.get("retry-after") or 20) + 2)
    raise RuntimeError("still refused after 8 tries")
for q in sys.argv[1:]:
    print("##", q, flush=True)
    try:
        for p in sorted(get(q).values(), key=lambda p: p["index"]):
            i = p["imageinfo"][0]; m = i.get("extmetadata", {})
            print(" ", p["title"][5:90], "|", m.get("LicenseShortName", {}).get("value", "?"), "|", re.sub("<[^>]+>", "", m.get("DateTimeOriginal", {}).get("value", ""))[:20], "|", f'{i["width"]}x{i["height"]}', "|", i.get("thumburl", i["url"]).split("?")[0], flush=True)
    except Exception as e: print("  ERROR", e, flush=True)
    time.sleep(6)
