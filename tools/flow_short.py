#!/usr/bin/env python3
"""Google Flow for vertical Shorts: 9:16 stills (Nano Banana 2.1) and image-to-video clips (Veo 3.1), driven in
Flow's own Chrome. Reuses the login, Chrome, upload and account helpers of C:/Users/ash/youtube/tools/flow.py.

  uv run --with playwright python tools/flow_short.py setup  <dir>          # once: 9:16 defaults + verbatim memory
  uv run --with playwright python tools/flow_short.py image  <dir> <name> "<prompt>" [--refs a.png b.png]
  uv run --with playwright python tools/flow_short.py video  <dir> <name> "<prompt>" --start stills/s1.png [--end stills/s1e.png]
  uv run --with playwright python tools/flow_short.py setup  <dir> --model "Veo 3.1 Quality"   # pick the video model

<dir> holds flow_project.txt (the Flow project URL). Images land in <dir>/stills/<name>.png, clips in
<dir>/clips/<name>.mp4. Prompts start with IMAGE: or VIDEO: so Flow's agent knows which model to run.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, r"C:\Users\ash\youtube\tools")
import flow  # noqa: E402
from playwright.sync_api import Page, sync_playwright  # noqa: E402

VIDEO_MODEL = "Omni 1.2 Flash"  # Veo 3.1 Quality refused every prompt on 2026-11-23 (it leaves Flow on Dec 5)
MEMORY = (
    "Every message is a finished prompt. If it starts with IMAGE:, generate exactly ONE image. If it starts with "
    "VIDEO:, generate exactly ONE video, using the first attached image as its first frame and, when a second image is attached, the second image as its last frame. Use the prompt text exactly as "
    "written: do not rewrite, shorten or add to it, do not ask questions and do not reply with suggestions. Always "
    "vertical 9:16, full frame, no borders, no text or captions in the picture."
)
TIMEOUT = {"image": 300, "video": 900}
MEDIA = "img[alt=\"Tile displaying a user's image\"], img[alt='Generated video thumbnail'], video"


def media_sources(page: Page) -> set[str]:
    return set(page.locator(MEDIA).evaluate_all("els => els.map(e => e.currentSrc || e.src || e.poster).filter(Boolean)"))


def setup(page: Page, video_model: str = VIDEO_MODEL) -> None:
    flow.dismiss_whats_new(page)
    page.locator(flow.SEL_AGENT_SETTINGS).last.click()
    page.wait_for_timeout(1200)
    page.get_by_text("Never", exact=True).click()
    for panel, choices in (("Image defaults", ["9:16", "x1"]), ("Video defaults", [video_model, "9:16", "x1"])):
        page.get_by_text(panel, exact=True).click()
        page.wait_for_timeout(1200)
        for c in choices:
            page.get_by_text(c, exact=True).first.click()
            page.wait_for_timeout(400)
        page.get_by_role("button", name="Back").click()
        page.wait_for_timeout(900)
    page.get_by_text("Add new", exact=True).click()
    page.wait_for_timeout(1000)
    page.get_by_role("textbox", name="Memory title").fill("Verbatim prompts, 9:16")
    page.get_by_role("textbox", name="Memory description").fill(MEMORY)
    page.wait_for_timeout(1000)
    page.get_by_role("button", name="Back").click()
    page.wait_for_timeout(1000)
    print(page.locator("body").inner_text()[-600:])


def generate(page: Page, project_url: str, kind: str, prompt: str, refs: list[pathlib.Path], out: pathlib.Path) -> None:
    if refs:
        flow.upload_refs(page, refs)
        flow.attach_refs(page, refs, [])
    elif page.locator(flow.SEL_CHIP).count():
        page.locator(flow.SEL_CHIPS_CLEAR).first.click()
    before = media_sources(page)
    page.locator(flow.SEL_PROMPT_BOX).click()
    page.locator(flow.SEL_PROMPT_BOX).fill(prompt)
    page.locator(flow.SEL_SUBMIT).click()
    deadline = time.time() + TIMEOUT[kind]
    while not (new := media_sources(page) - before):
        if time.time() > deadline:
            raise TimeoutError(f"no new {kind} after {TIMEOUT[kind]} s; read the agent's reply in the Flow tab")
        # Reason: a refusal shows as text in the chat, not a tile; without this a refused job waits the full timeout.
        body = page.locator("body").inner_text()
        if "might violate our policies" in body[body.rfind(prompt[:80]):]:
            raise RuntimeError("Flow refused this prompt (policy)")
        page.wait_for_timeout(3000)
    if kind == "video":  # a video tile can show its poster first; wait for the clip to settle
        page.wait_for_timeout(5000)
        new = (media_sources(page) - before) or new
    src = sorted(new, key=lambda s: ("video" not in s and ".mp4" not in s))[0]
    tile = page.locator(f"img[src='{src}'], video[src='{src}'], video:has(source[src='{src}'])").first
    if not tile.count():
        tile = page.locator(MEDIA).last
    tile.click(force=True)
    page.wait_for_url(re.compile(r"/edit/"), timeout=30_000)
    page.wait_for_timeout(1500)
    page.locator(flow.SEL_DOWNLOAD).click()
    page.wait_for_timeout(1200)
    buttons = [b.strip() for b in page.locator(flow.SEL_OVERLAY).locator("button").all_inner_texts()]
    print(f"download options: {buttons}")
    prefs = ["2K"] if kind == "image" else ["1080p", "Original size", "Original", "720p"]
    pick = next((p for p in prefs for b in buttons if p in b), None)
    with page.expect_download(timeout=300_000) as dl:
        if pick:
            page.locator(flow.SEL_OVERLAY).locator("button", has_text=pick).first.click()
    with tempfile.TemporaryDirectory() as tmp:
        got = pathlib.Path(tmp) / ("flow" + (pathlib.Path(dl.value.suggested_filename).suffix or ".bin"))
        dl.value.save_as(got)
        out.parent.mkdir(parents=True, exist_ok=True)
        if kind == "image":
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(got), "-frames:v", "1", str(out)], check=True)
        else:
            shutil.copy(got, out)
    print(f"saved {out} ({pick or 'direct'})")
    done = page.get_by_role("button", name="Done")
    if done.count() and done.first.is_visible():
        done.first.click()
    page.goto(project_url, wait_until="domcontentloaded")
    page.wait_for_timeout(3000)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["setup", "image", "video"])
    ap.add_argument("dir", type=pathlib.Path)
    ap.add_argument("name", nargs="?")
    ap.add_argument("prompt", nargs="?")
    ap.add_argument("--refs", nargs="*", type=pathlib.Path, default=[])
    ap.add_argument("--start", type=pathlib.Path, help="video: the still used as the first frame")
    ap.add_argument("--end", type=pathlib.Path, help="video: the still used as the last frame (needs --start)")
    ap.add_argument("--model", default=VIDEO_MODEL, help="setup: the video model to make the default")
    a = ap.parse_args()
    url = (a.dir / "flow_project.txt").read_text().strip()
    with sync_playwright() as p:
        page = flow.connect(p).contexts[0].new_page()
        page.add_locator_handler(page.locator(flow.SEL_CHANGELOG),
                                 lambda: page.get_by_role("button", name="Get started", exact=True).click())
        try:
            page.goto(url, wait_until="domcontentloaded")
            flow.check_account(page, flow.FLOW_ACCOUNT)
            if a.cmd == "setup":
                setup(page, a.model)
                return
            kind = a.cmd
            prefix = "IMAGE: " if kind == "image" else "VIDEO: "
            if a.end and not a.start:
                sys.exit("Error: --end needs --start (Flow reads the first attached image as the first frame).")
            refs = [r for r in (a.start, a.end) if r] + a.refs
            out = a.dir / ("stills" if kind == "image" else "clips") / (a.name + (".png" if kind == "image" else ".mp4"))
            try:
                generate(page, url, kind, prefix + a.prompt, [r.resolve() for r in refs], out)
            except Exception:
                shot = a.dir / f"flow_error_{a.name}.png"
                page.screenshot(path=str(shot))
                print(f"FAILED, screenshot {shot}")
                raise
        finally:
            page.close()


if __name__ == "__main__":
    main()
