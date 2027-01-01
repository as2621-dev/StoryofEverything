"""Credit lines for the sounds this film really uses (build_r1/cN/proj/sfx.json against assets/sfx/manifest.json).
From the episode folder: python -X utf8 publish/credits.py [--write]   (--write puts them into publish/publish.md in place of @@CREDITS@@ or of the lines from the last run)"""
import collections, json, pathlib, re, sys
M = json.loads(pathlib.Path("../../assets/sfx/manifest.json").read_text(encoding="utf-8")); used = collections.Counter(x["sfx"] for c in range(7) for x in json.loads(pathlib.Path(f"build_r1/c{c}/proj/sfx.json").read_text(encoding="utf-8")))
rows = [(e.get("license", "?"), n, e.get("credit", ""), e["file"]) for n in sorted(used) for e in M[n]]; kinds = collections.Counter(r[0] for r in rows); print(len(used), "sounds,", len(rows), "files:", dict(kinds))
for r in rows:
    if r[0] not in ("cc0", "own", "pixabay") and not r[0].startswith("cc-by") and not r[0].startswith("by"): print("   look at:", r)
by = sorted({re.sub(r",? ?(CC BY[^,]*|CC-BY[^,]*|by), ", ": ", r[2]) for r in rows if "by" in r[0].lower()})
head = "Sounds from freesound.org, trimmed and mixed, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/):"; text = "\n".join(([head] + by) if by else []) + ("\n" if by else "") + "Other sounds: our own, CC0 recordings from freesound.org, and a few clicks from Pixabay.\nPictures: made for this film with the help of AI."
print(text)
if "--write" in sys.argv:
    p = pathlib.Path("publish/publish.md"); s = p.read_text(encoding="utf-8"); a = "Music: original score by Story of Everything Interesting.\n"; i = s.index(a) + len(a); j = s.index("\n\n#science", i); p.write_text(s[:i] + text + s[j:], encoding="utf-8", newline="\n"); print("written; description has", len(re.search(r"## Description\n```\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S)[1]), "characters (YouTube allows 5000)")
