"""What does a source page really say? Opens the page itself (never a search summary) and prints the text around a pattern.

python tools/outline/page_says.py <url> <regular expression> [characters around it, 300] [cache folder]
"""
import hashlib
import html
import pathlib
import re
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
url, rx = sys.argv[1], sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 300
cache = pathlib.Path(sys.argv[4] if len(sys.argv) > 4 else pathlib.Path(tempfile.gettempdir()) / "outline_pages")
cache.mkdir(parents=True, exist_ok=True)
f = cache / (hashlib.sha1(url.encode()).hexdigest()[:12] + ".html")
if not f.exists():
    code = subprocess.run(["curl", "-sSL", "--compressed", "-m", "50", "-A", "Mozilla/5.0 (generic client)", "-o", str(f), "-w", "%{http_code}", url],
                          capture_output=True, text=True).stdout
    print("fetched, code", code)
    if code != "200":
        f.unlink(missing_ok=True)
        sys.exit("the page did not open: find another source")
s = f.read_text("utf-8", errors="replace")
s = re.sub(r"<(script|style)\b.*?</\1>|<sup.*?</sup>", " ", s, flags=re.S)
s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
last, n = -10**9, 0
for m in re.finditer(rx, s, re.I):
    if m.start() - last < width:
        continue
    last, n = m.start(), n + 1
    print("..", s[max(0, m.start() - width): m.end() + width].strip(), "\n")
    if n == 6:
        break
if not n:
    print("nothing for", rx, "in", len(s), "characters")
