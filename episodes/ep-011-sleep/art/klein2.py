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
"""The same local model as klein.py (FLUX.2 klein 4B, Apache 2.0) for a card that other jobs use too: the texts are read first, in batches, and kept on disk; the drawing part goes through the card piece by piece unless there is room for all of it.
  uv run --script klein2.py jobs.json [name ...]      jobs: [{"name", "prompt", "refs": [files], "w", "h", "seed", "n", "steps"}]  ->  raw/k/<name>.png      (copied from ep-012-city, only the folder is another one)
  with "image" and "mask" in a job: only the white part of the mask is drawn again, everything else stays as it is
An existing picture is never made again: rename or delete it first."""
import gc, hashlib, json, pathlib, sys, tempfile, time
import torch
from PIL import Image
from diffusers import Flux2KleinInpaintPipeline, Flux2KleinPipeline, Flux2Transformer2DModel
from diffusers.hooks import apply_group_offloading
REPO = "black-forest-labs/FLUX.2-klein-4B"; H = pathlib.Path(__file__).resolve().parent; OUT = H / "raw/k"; OUT.mkdir(parents=True, exist_ok=True); CACHE = pathlib.Path(tempfile.gettempdir()) / "klein_texts"; CACHE.mkdir(exist_ok=True); GPU, CPU = torch.device("cuda"), torch.device("cpu"); B16 = torch.bfloat16
free = lambda: torch.cuda.mem_get_info()[0] / 2 ** 30
say = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
jobs = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); only = set(sys.argv[2:])
todo = [(j, k, OUT / f"{j['name']}{'' if k == 0 else f'-{k + 1}'}.png") for j in jobs if not only or j["name"] in only for k in range(j.get("n", 1))]; todo = [x for x in todo if not x[2].exists()]
if not todo: sys.exit("nothing to do")
slot = lambda s: CACHE / (hashlib.sha1(s.encode()).hexdigest() + ".pt")
need = list(dict.fromkeys(j["prompt"] for j, _, _ in todo if not slot(j["prompt"]).exists()))
if need:
    from transformers import AutoTokenizer, Qwen3ForCausalLM
    t = time.time(); tok = AutoTokenizer.from_pretrained(REPO, subfolder="tokenizer"); te = Qwen3ForCausalLM.from_pretrained(REPO, subfolder="text_encoder", dtype=B16); te.model.layers = te.model.layers[:28]; te.config.num_hidden_layers = 28; te.eval(); say(f"text model loaded in {time.time() - t:.0f} s, {free():.1f} GB free on the card")
    if free() > 9: te.to(GPU)
    else: apply_group_offloading(te.model, onload_device=GPU, offload_device=CPU, offload_type="block_level", num_blocks_per_group=1, use_stream=True)
    for i in range(0, len(need), 8):
        t = time.time(); b = need[i:i + 8]
        x = [tok(tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True, enable_thinking=False), return_tensors="pt", padding="max_length", truncation=True, max_length=512) for p in b]
        with torch.no_grad(): o = te.model(input_ids=torch.cat([q["input_ids"] for q in x]).to(GPU), attention_mask=torch.cat([q["attention_mask"] for q in x]).to(GPU), output_hidden_states=True, use_cache=False)
        e = torch.stack([o.hidden_states[k] for k in (9, 18, 27)], 1).to(CPU, B16); e = e.permute(0, 2, 1, 3).reshape(len(b), 512, -1)
        for p, v in zip(b, e): torch.save(v[None].clone(), slot(p))
        say(f"texts {i + len(b)} of {len(need)}, {time.time() - t:.1f} s")
    del te, tok, o; gc.collect(); torch.cuda.empty_cache()
t = time.time(); tr = Flux2Transformer2DModel.from_pretrained(REPO, subfolder="transformer", torch_dtype=B16); room = free()  # always piece by piece: other jobs come to the card at any moment, and a full card makes every step a hundred times slower
if "ALL" in __import__("os").environ: tr.to(GPU)
else: tr.enable_group_offload(onload_device=GPU, offload_device=CPU, offload_type="block_level", num_blocks_per_group=2, use_stream=True)
pipe = Flux2KleinPipeline.from_pretrained(REPO, transformer=tr, text_encoder=None, tokenizer=None, torch_dtype=B16); pipe.vae.to(GPU); pipe.vae.enable_tiling(); pipe.set_progress_bar_config(disable=True); paint = None; say(f"drawing model loaded in {time.time() - t:.0f} s, {room:.1f} GB were free: ")
for j, k, f in todo:
    t = time.time(); refs = [Image.open(H / r).convert("RGB") for r in j.get("refs", [])]; kw = dict(prompt_embeds=torch.load(slot(j["prompt"])).to(GPU), width=j.get("w", 1024), height=j.get("h", 1024), guidance_scale=1.0, num_inference_steps=j.get("steps", 4), generator=torch.Generator("cuda").manual_seed(j.get("seed", 1) + 100 * k))
    if "mask" in j:
        if paint is None: paint = Flux2KleinInpaintPipeline(scheduler=pipe.scheduler, vae=pipe.vae, text_encoder=None, tokenizer=None, transformer=tr, is_distilled=True); paint.set_progress_bar_config(disable=True)
        im = paint(image=Image.open(H / j["image"]).convert("RGB"), mask_image=Image.open(H / j["mask"]).convert("L"), strength=j.get("strength", 1.0), **(dict(image_reference=refs) if refs else {}), **kw).images[0]
    else: im = pipe(**(dict(image=refs) if refs else {}), **kw).images[0]
    im.save(f); say(f"{f.name} {im.size} {time.time() - t:.1f} s")
