#!/usr/bin/env python3
"""ElevenLabs media API: stills (Nano Banana Pro = gemini-3-pro-image) and first+last-frame video (Seedance 2.5).

  uv run --with requests python tools/eleven_media.py image <dir> <name> "<prompt>" [--refs a.png b.png] [--aspect 9:16]
  uv run --with requests python tools/eleven_media.py video <dir> <name> "<prompt>" --start s.png [--end e.png] [--secs 4]

Stills land in <dir>/stills/<name>.png, clips in <dir>/clips/<name>.mp4. A finished file is never regenerated; delete
it to redo. The key is ELEVENLABS_API_KEY from the environment or C:/Users/ash/marked-in-red/.env.
"""
import argparse
import base64
import os
import pathlib
import sys
import time

import requests

API = "https://api.elevenlabs.io/v1/flows"
ENV_FILE = pathlib.Path(r"C:\Users\ash\marked-in-red\.env")
IMAGE_MODEL = "gemini-3-pro-image"
VIDEO_MODEL = "bytedance-seedance-v2.5"


def api_key() -> str:
    if key := os.environ.get("ELEVENLABS_API_KEY"):
        return key
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("ELEVENLABS_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"')
    sys.exit(f"Error: no ELEVENLABS_API_KEY in the environment or {ENV_FILE}.")


def inline(path: pathlib.Path) -> dict:
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}[path.suffix.lower()]
    return {"type": "inline_base64", "mime_type": mime, "content_base64": base64.b64encode(path.read_bytes()).decode()}


def run(kind: str, body: dict, out: pathlib.Path, timeout_s: int) -> None:
    headers = {"xi-api-key": api_key()}
    r = requests.post(f"{API}/{kind}", json=body, headers=headers, timeout=120)
    if r.status_code >= 300:
        sys.exit(f"Error: create {kind} failed {r.status_code}: {r.text[:800]}")
    gen_id = r.json()["id"]
    print(f"{out.name}: generation {gen_id} queued")
    deadline = time.time() + timeout_s
    while True:
        time.sleep(5 if kind == "image" else 10)
        g = requests.get(f"{API}/{kind}/{gen_id}", headers=headers, timeout=60).json()
        if g["status"] == "completed":
            break
        if g["status"] == "failed":
            sys.exit(f"Error: {out.name} failed ({g['failure_reason']}): {g['error_message']}")
        if time.time() > deadline:
            sys.exit(f"Error: {out.name} still {g['status']} after {timeout_s} s (generation {gen_id}).")
    data = requests.get(g["content_url"], timeout=300).content
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    (out.parent / (out.stem + ".genid")).write_text(gen_id + "\n")
    print(f"saved {out} ({len(data) // 1024} KB, {g['content_mime_type']})")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["image", "video"])
    ap.add_argument("dir", type=pathlib.Path)
    ap.add_argument("name")
    ap.add_argument("prompt")
    ap.add_argument("--refs", nargs="*", type=pathlib.Path, default=[])
    ap.add_argument("--aspect", default="9:16")
    ap.add_argument("--start", type=pathlib.Path)
    ap.add_argument("--end", type=pathlib.Path)
    ap.add_argument("--secs", type=int, default=4)
    ap.add_argument("--resolution", default=None, help="image: 1K/2K/4K (default 2K); video: 480p-4k (default 1080p)")
    ap.add_argument("--no-audio", action="store_true")
    a = ap.parse_args()
    if a.cmd == "image":
        out = a.dir / "stills" / f"{a.name}.png"
        body = {"model_id": IMAGE_MODEL, "prompt": a.prompt, "aspect_ratio": a.aspect,
                "resolution": a.resolution or "2K", "images": [inline(r) for r in a.refs]}
    else:
        if not a.start:
            sys.exit("Error: video needs --start (the first frame).")
        out = a.dir / "clips" / f"{a.name}.mp4"
        # Reason: the API forces aspect "auto" for first(-and-last)-frame jobs; the 9:16 stills set the shape.
        body = {"model_id": VIDEO_MODEL, "prompt": a.prompt, "aspect_ratio": "auto",
                "resolution": a.resolution or "1080p", "duration_secs": a.secs, "generate_audio": not a.no_audio,
                "start_frame": inline(a.start)}
        if a.end:
            body["end_frame"] = inline(a.end)
    if out.exists():
        print(f"skip {out} (exists)")
        return
    run(a.cmd, body, out, 600 if a.cmd == "image" else 1800)


if __name__ == "__main__":
    main()
