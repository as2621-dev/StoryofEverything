"""Search Openverse for free sounds (CC0 first): python find_sfx.py "query" ... prints id, licence, seconds, title"""
import json, sys, time, urllib.parse, urllib.request
for q in sys.argv[1:]:
    u = "https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode({"q": q, "license": "cc0", "page_size": 12})
    try: r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "sfx-search/1.0"}), timeout=30).read())["results"]
    except Exception as e: print("##", q, "failed", e); time.sleep(5); continue
    print("##", q)
    for a in r: print("  ", a["id"], a["license"], round((a.get("duration") or 0) / 1000, 1), (a.get("title") or "")[:70], "|", a.get("source"))
    time.sleep(1.5)
