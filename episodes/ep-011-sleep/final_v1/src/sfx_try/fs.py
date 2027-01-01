"""Freesound's own search page, only CC0: name, length, preview   python -X utf8 fs.py "bowling strike" ..."""
import html, re, sys, time, urllib.parse, urllib.request
for q in sys.argv[1:]:
    u = "https://freesound.org/search/?" + urllib.parse.urlencode({"q": q, "f": 'license:"Creative Commons 0"', "s": "Rating (highest first)"}); t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read().decode("utf-8", "replace"); n = 0
    for m in re.finditer(r"<div[^>]*class=\"bw-player\"[^>]*>|<div[^>]*data-mp3=[^>]*>", t):
        s = html.unescape(m.group(0)); g = lambda k: (re.search(k + r'="([^"]*)"', s) or [0, "?"])[1]
        d = float(g("data-duration") if g("data-duration") != "?" else 0); print(f"{q[:14]:14s} {d:6.2f} s | {g('data-title')[:60]:60s} | {g('data-sound-id')} | {g('data-mp3')}"); n += 1
        if n > 11: break
    if not n: print(q, "nothing found, page", len(t))
    time.sleep(1.5)
