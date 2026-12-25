"""Check outline.html against itself and the fact sheet. Usage: python -I check_outline.py <episode folder> [--links]"""
import pathlib, re, subprocess, sys
ep = pathlib.Path(sys.argv[1]); page = (ep / "outline.html").read_text("utf-8"); facts = (ep / "facts.md").read_text("utf-8")
bad = []
sec = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
rows = re.findall(r'<section class="ch" data-from="([\d:]+)" data-to="([\d:]+)" data-facts="([^"]+)">(.*?)</section>', page, re.S)
end = 0
for a, b, ids, body in rows:
    name = re.search(r"<h3>(.*?)</h3>", body).group(1)
    if sec(a) != end: bad.append(f"{name} starts at {a}, but the last one ended at {end} s")
    end = sec(b)
    if f"{a} to {b}" not in body: bad.append(f"{name}: the time shown is not {a} to {b}")
    if f"--a:{sec(a)};--b:{sec(b)}" not in body: bad.append(f"{name}: the bar does not match its time")
    for f in ids.split():
        row = re.search(rf"^\| {f} \|.*$", facts, re.M)
        if not row: bad.append(f"{name}: {f} is not on the fact sheet")
        elif re.search(r"\| (wrong|open|weak)", row.group(0)): bad.append(f"{name}: {f} is marked {re.search(r'[|] (wrong|open|weak)', row.group(0)).group(1)}")
    text = re.sub(r"<[^>]+>", " ", body)
    print(f"{name:<28} {a:>5} to {b:>5}  {sec(b) - sec(a):>4} s  {len(ids.split())} facts  {len(text.split())} words")
print(f"{len(rows)} parts, ends at {end // 60}:{end % 60:02d}")
if len(rows) != 7 or end != 735: bad.append("expected 7 parts ending at 12:15")
links = re.findall(r'<a href="([^"]+)"', page)
known = facts.replace("&amp;", "&")
for u in links:
    if u not in known: bad.append("link not on the fact sheet: " + u)
if len(set(links)) != len(links): bad.append("a link appears twice")
if "%LAND%" in page: bad.append("the coastline is missing")
print(len(links), "links")
if "--links" in sys.argv:
    for u in links:
        code = subprocess.run(["curl", "-sSL", "--max-time", "90", "-r", "0-2000", "-A", "Mozilla/5.0", "-o", "NUL", "-w", "%{http_code}", u], capture_output=True, text=True).stdout
        if code not in ("200", "206"): bad.append(f"link answers {code}: {u}")
print("PROBLEMS:" if bad else "no problems", *bad, sep="\n  ")
sys.exit(bool(bad))
