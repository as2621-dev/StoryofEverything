# /// script
# requires-python = "==3.12.*"
# dependencies = ["torch", "torchvision", "diffusers>=0.36", "transformers", "accelerate", "pillow", "numpy", "safetensors", "sentencepiece"]
# [tool.uv.sources]
# torch = { index = "pt" }
# torchvision = { index = "pt" }
# [[tool.uv.index]]
# name = "pt"
# url = "https://download.pytorch.org/whl/cu128"
# explicit = true
# ///
"""Pictures made on this PC with FLUX.2 klein 4B (open model, Apache 2.0; nothing leaves the PC, no quota, no cost).
  uv run klein.py jobs.json [name ...]      jobs: [{"name", "prompt", "refs": [files], "w", "h", "seed", "n"}]  ->  raw/<name>.png (raw/<name>-2.png ... for n > 1)
An existing picture is never made again: rename or delete it first.
The half that reads the words is loaded first, reads all prompts and is dropped; only then comes the half that paints. Together they need more memory than this PC has free
while other films render (it crashed on 31 December 2026 with 10 GB left); one after the other about 11 GB are enough."""
import gc, json, os, pathlib, sys, time
os.environ.update(HF_HUB_OFFLINE="1", USE_HUB_KERNELS="NO")  # the model lies on this PC: nothing is fetched, and no extra code from the web is loaded
import torch
from PIL import Image
from diffusers import Flux2KleinPipeline
H = pathlib.Path(__file__).resolve().parent; OUT = H / "raw"; OUT.mkdir(exist_ok=True)
jobs = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); only = set(sys.argv[2:])
todo = [(j, k, OUT / f"{j['name']}{'' if k == 0 else f'-{k + 1}'}.png") for j in jobs if not only or j["name"] in only for k in range(j.get("n", 1))]
todo = [x for x in todo if not x[2].exists()]
if not todo: sys.exit("nothing to do")
ID, KW = "black-forest-labs/FLUX.2-klein-4B", dict(dtype=torch.bfloat16, device_map="cuda")
t = time.time(); pipe = Flux2KleinPipeline.from_pretrained(ID, transformer=None, vae=None, **KW); words = {}
with torch.no_grad():
    for j, _, _ in todo:
        if j["prompt"] not in words: words[j["prompt"]] = pipe.encode_prompt(prompt=j["prompt"], device="cuda")[0].cpu()
del pipe; gc.collect(); torch.cuda.empty_cache(); print(f"{len(words)} prompts read in {time.time() - t:.0f} s", flush=True)
t = time.time(); pipe = Flux2KleinPipeline.from_pretrained(ID, text_encoder=None, tokenizer=None, **KW); pipe.set_progress_bar_config(disable=True); print(f"loaded in {time.time() - t:.0f} s", flush=True)
for j, k, f in todo:
    t = time.time(); refs = [Image.open(H / r).convert("RGB") for r in j.get("refs", [])]
    kw = dict(image=refs) if refs else {}
    im = pipe(prompt_embeds=words[j["prompt"]].to("cuda"), width=j.get("w", 1024), height=j.get("h", 1024), guidance_scale=1.0, num_inference_steps=j.get("steps", 4), generator=torch.Generator("cuda").manual_seed(j.get("seed", 1) + 100 * k), **kw).images[0]
    im.save(f); print(f"{f.name} {im.size} {time.time() - t:.1f} s", flush=True)
