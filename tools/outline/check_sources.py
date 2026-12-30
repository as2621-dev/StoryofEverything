"""Opens every page in a sources.json and looks for its facts. Fails loudly.

python tools/outline/check_sources.py <sources.json> [cache folder]
sources.json: [{"h": "The toy", "links": [{"url": "...", "name": "Wikipedia", "what": "the toy", "find": ["regular expression", ...]}]}]
"""
import hashlib
import html
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import time

sys.stdout.reconfigure(encoding="utf-8")
cache = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else pathlib.Path(tempfile.gettempdir()) / "outline_pages")
cache.mkdir(parents=True, exist_ok=True)
missing = total = 0
for group in json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8")):
    for link in group["links"]:
        f = cache / (hashlib.sha1(link["url"].encode()).hexdigest()[:12] + ".html")
        code = "saved"
        if not f.exists():
            code = subprocess.run(["curl", "-sSL", "--compressed", "-m", "50", "-A", "Mozilla/5.0 (generic client)", "-o", str(f), "-w", "%{http_code}", link["url"]],
                                  capture_output=True, text=True).stdout
            if code != "200":
                f.unlink(missing_ok=True)
            time.sleep(1.5)
        text = f.read_text("utf-8", errors="replace") if f.exists() else ""
        if not link["url"].endswith(".txt"):  # a scanned book has loose < and > in it
            text = re.sub(r"<(style|script).*?</\1>|<sup.*?</sup>", " ", text, flags=re.S)
            text = html.unescape(re.sub(r"<[^>]+>", " ", text))
        text = re.sub(r"\s+", " ", text).replace("’", "'")
        text = re.sub(r" ([,.;:)])", r"\1", text)
        for rx in link["find"]:
            total += 1
            if not re.search(rx, text, re.I):
                missing += 1
                print(f"  NOT FOUND  {rx!r}  in  {link['url']}")
        print(code, len(text), link["name"])
print(f"{total - missing} of {total} found")
sys.exit(bool(missing))
