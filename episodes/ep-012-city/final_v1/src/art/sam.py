# /// script
# requires-python = "==3.12.*"
# dependencies = ["torch", "torchvision", "diffusers>=0.36", "transformers", "accelerate", "pillow", "numpy", "safetensors", "sentencepiece", "scipy"]
# [tool.uv.sources]
# torch = { index = "pt" }
# torchvision = { index = "pt" }
# [[tool.uv.index]]
# name = "pt"
# url = "https://download.pytorch.org/whl/cu128"
# explicit = true
# ///
"""Cut figures out of the approved stills on the processor (SAM 2.1, Apache 2.0): sam.json {still: {name: {"box": [x0,y0,x1,y1], "in": [[x,y]..], "out": [[x,y]..]}}} in 1920 px  ->  masks/<still>-<name>.png (white = the figure, size of the still)
  uv run --script sam.py [still ...]      and a look at all of them: masks/_<still>.jpg
  uv run --script sam.py matte [still ...]      fine edges (ViTMatte, Apache 2.0): masks/t-<still>-<name>.png (from stills.py tri, 1920 px wide)  ->  masks/a-<still>-<name>.png"""
import os; os.environ["CUDA_VISIBLE_DEVICES"] = ""
import json, pathlib, sys, time
import numpy as np, torch
from PIL import Image, ImageDraw
from transformers import Sam2Model, Sam2Processor
H = pathlib.Path(__file__).resolve().parent; SRC = H / "base"; OUT = H / "masks"; OUT.mkdir(exist_ok=True); REPO = "facebook/sam2.1-hiera-base-plus"
if sys.argv[1:2] == ["matte"]:
    from scipy import ndimage as nd
    from transformers import VitMatteForImageMatting, VitMatteImageProcessor
    R = "hustvl/vitmatte-small-composition-1k"; torch.set_num_threads(10); vp = VitMatteImageProcessor.from_pretrained(R); vm = VitMatteForImageMatting.from_pretrained(R).eval(); BIG = {}
    for f in sorted(OUT.glob("t-*.png")):
        g = OUT / ("a" + f.name[1:]); s = next(x for x in sorted((p.stem for p in SRC.glob("*.png")), key=len, reverse=True) if f.stem[2:].startswith(x + "-"))
        if sys.argv[2:] and s not in sys.argv[2:] or g.exists() and g.stat().st_mtime > f.stat().st_mtime: continue
        if s not in BIG: BIG = {s: Image.open(SRC / f"{s}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS)}
        t = time.time(); m = np.asarray(Image.open(f)) > 127; ys, xs = np.where(m); b = [max(0, int(xs.min()) - 28), max(0, int(ys.min()) - 28), min(1920, int(xs.max()) + 28), min(1080, int(ys.max()) + 28)]; c = m[b[1]:b[3], b[0]:b[2]]; r = 7 if c.size > 60000 else 4
        tri = np.where(nd.binary_erosion(c, iterations=r, border_value=1), 255, np.where(nd.binary_dilation(c, iterations=r - 1), 128, 0)).astype("uint8"); x = vp(images=BIG[s].crop(b), trimaps=Image.fromarray(tri), return_tensors="pt")
        with torch.no_grad(): a = vm(**x).alphas[0, 0].numpy()[:c.shape[0], :c.shape[1]]
        a = np.where(tri == 255, 1, np.where(tri == 0, 0, a)); full = np.zeros((1080, 1920)); full[b[1]:b[3], b[0]:b[2]] = a; Image.fromarray((full * 255).round().astype("uint8")).save(g); print(f.stem[2:], c.shape, f"{time.time() - t:.1f} s", flush=True)
    sys.exit()
J = json.loads((H / "sam.json").read_text(encoding="utf-8")); torch.set_num_threads(8); t = time.time(); pr = Sam2Processor.from_pretrained(REPO); md = Sam2Model.from_pretrained(REPO).eval(); print(f"loaded {time.time() - t:.0f} s", flush=True)
COL = [(230, 60, 60), (60, 140, 230), (60, 190, 90), (230, 170, 40), (170, 80, 210), (40, 190, 190), (240, 110, 170), (120, 120, 40), (90, 90, 230), (230, 120, 60)]
for s in sys.argv[1:] or J:
    im = Image.open(SRC / f"{s}.png").convert("RGB"); k = im.width / 1920; look = im.convert("RGBA")
    with torch.no_grad(): emb = md.get_image_embeddings(pr(images=im, return_tensors="pt")["pixel_values"])
    for i, (n, q) in enumerate(J[s].items()):
        pts = [[x * k, y * k] for x, y in q.get("in", [])] + [[x * k, y * k] for x, y in q.get("out", [])]; lb = [1] * len(q.get("in", [])) + [0] * len(q.get("out", [])); kw = dict(images=im, return_tensors="pt")
        if "box" in q: kw["input_boxes"] = [[[v * k for v in q["box"]]]]
        if pts: kw["input_points"], kw["input_labels"] = [[pts]], [[lb]]
        x = pr(**kw)
        with torch.no_grad(): o = md(image_embeddings=emb, multimask_output=len(pts) < 2, **{a: x[a] for a in ("input_points", "input_labels", "input_boxes") if a in x})
        m = pr.post_process_masks(o.pred_masks, x["original_sizes"], binarize=False)[0][0]; b = int(o.iou_scores[0, 0].argmax()); m = m[b].sigmoid().numpy(); Image.fromarray((np.clip((m - .5) * 3 + .5, 0, 1) * 255).astype("uint8")).save(OUT / f"{s}-{n}.png")
        c = Image.new("RGBA", im.size, COL[i % 10] + (0,)); c.putalpha(Image.fromarray(((m > .5) * 120).astype("uint8"))); look = Image.alpha_composite(look, c); d = ImageDraw.Draw(look); ys, xs = np.where(m > .5)
        if len(xs): d.text((xs.mean(), ys.mean()), n, fill="white", stroke_width=2, stroke_fill="black")
        print(s, n, f"{float(o.iou_scores[0, 0, b]):.2f}", int((m > .5).sum()), flush=True)
    look.convert("RGB").save(OUT / f"_{s}.jpg", quality=88)
