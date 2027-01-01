"""Public-domain pictures from NASA's library as SHAPE references. python find_nasa.py "words" ..."""
import json, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
for q in sys.argv[1:]:
    print("##", q)
    u = "https://images-api.nasa.gov/search?" + urllib.parse.urlencode({"q": q, "media_type": "image", "page_size": 10})
    try:
        for it in json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "reference-finder/1.0"}), timeout=40))["collection"]["items"]:
            d = it["data"][0]; print(" ", d["nasa_id"], "|", d.get("date_created", "")[:10], "|", d["title"][:90], "|", (it.get("links") or [{}])[0].get("href", ""))
    except Exception as e: print("  ERROR", e)
