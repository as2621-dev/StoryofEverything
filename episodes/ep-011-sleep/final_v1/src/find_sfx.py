"""asks Openverse for free (CC0) sound effects: name, length, page. Nothing is saved but the list.   python -X utf8 find_sfx.py"""
import json, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "sfx-search/1.0"}; Q = {"dog": ["small dog bark", "dog bark single", "puppy bark"], "crickets": ["crickets night", "night crickets ambience"], "whale": ["whale song", "humpback whale", "whale call"], "alarm": ["alarm clock ring", "wind up alarm clock"], "bowling": ["bowling strike", "bowling ball pins"], "breath": ["sleeping breathing", "slow breathing sleep"], "pens": ["polygraph", "chart recorder", "seismograph"], "switch": ["lamp switch", "light switch"], "net": ["basketball net", "basketball swish"], "splat": ["tomato splat", "fruit splat"]}
for k in sys.argv[1:] or Q:
    for q in Q[k]:
        url = "https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode({"q": q, "license": "cc0", "page_size": 20})
        try: res = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read())["results"]
        except Exception as e: print(k, q, "FAILED", e); time.sleep(4); continue
        for r in res:
            d = (r.get("duration") or 0) / 1000
            if .15 < d < (90 if k in ("crickets", "whale", "breath") else 8): print(f"{k:9s} {d:6.1f} s | {r['title'][:52]:52s} | {r.get('creator', '')[:18]:18s} | {r['url'][:150]} | {r.get('foreign_landing_url', '')}")
        time.sleep(3.3)
