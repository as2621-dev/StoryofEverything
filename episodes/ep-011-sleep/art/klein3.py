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
"""klein2.py for ONE turn at the shared card: loads the picture model once and then takes job lists as they come, so the first pictures can be looked at while the next ones are drawn.
  uv run --script klein3.py 19        looks into queue/*.json (in the order of their names; jobs as in klein2.py) -> raw/k/<name>.png, second try <name>-2.png
It ends when queue/stop exists, after so many minutes, or when nothing new came for 100 s. A job whose example picture is not there yet waits. An existing picture is never made again."""
import hashlib, json, pathlib, sys, tempfile, time
import torch
from PIL import Image
from diffusers import Flux2KleinPipeline, Flux2Transformer2DModel
from diffusers.hooks import apply_group_offloading
from transformers import AutoTokenizer, Qwen3ForCausalLM
REPO = "black-forest-labs/FLUX.2-klein-4B"; H = pathlib.Path(__file__).resolve().parent; OUT = H / "raw/k"; OUT.mkdir(parents=True, exist_ok=True); Q = H / "queue"; Q.mkdir(exist_ok=True); CACHE = pathlib.Path(tempfile.gettempdir()) / "klein_texts"; CACHE.mkdir(exist_ok=True); GPU, CPU = torch.device("cuda"), torch.device("cpu"); B16 = torch.bfloat16
T0 = time.time(); END = T0 + 60 * float(sys.argv[1]); say = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True); slot = lambda s: CACHE / (hashlib.sha1(s.encode()).hexdigest() + ".pt")
tok = AutoTokenizer.from_pretrained(REPO, subfolder="tokenizer"); te = Qwen3ForCausalLM.from_pretrained(REPO, subfolder="text_encoder", dtype=B16); te.model.layers = te.model.layers[:28]; te.config.num_hidden_layers = 28; te.eval(); apply_group_offloading(te.model, onload_device=GPU, offload_device=CPU, offload_type="block_level", num_blocks_per_group=1, use_stream=True)
tr = Flux2Transformer2DModel.from_pretrained(REPO, subfolder="transformer", torch_dtype=B16); tr.enable_group_offload(onload_device=GPU, offload_device=CPU, offload_type="block_level", num_blocks_per_group=2, use_stream=True)
pipe = Flux2KleinPipeline.from_pretrained(REPO, transformer=tr, text_encoder=None, tokenizer=None, torch_dtype=B16); pipe.vae.to(GPU); pipe.vae.enable_tiling(); pipe.set_progress_bar_config(disable=True); say(f"both models loaded in {time.time() - T0:.0f} s, {torch.cuda.mem_get_info()[0] / 2 ** 30:.1f} GB free")


def texts(ps):
    ps = [p for p in dict.fromkeys(ps) if not slot(p).exists()]
    for i in range(0, len(ps), 4):
        b = ps[i:i + 4]; x = [tok(tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True, enable_thinking=False), return_tensors="pt", padding="max_length", truncation=True, max_length=512) for p in b]
        with torch.no_grad(): o = te.model(input_ids=torch.cat([q["input_ids"] for q in x]).to(GPU), attention_mask=torch.cat([q["attention_mask"] for q in x]).to(GPU), output_hidden_states=True, use_cache=False)
        e = torch.stack([o.hidden_states[k] for k in (9, 18, 27)], 1).to(CPU, B16); e = e.permute(0, 2, 1, 3).reshape(len(b), 512, -1)
        for p, v in zip(b, e): torch.save(v[None].clone(), slot(p))
    if ps: say(f"{len(ps)} texts read")


bad, last = set(), time.time()
while time.time() < END and not (Q / "stop").exists():
    todo = []
    for f in sorted(Q.glob("*.json")):
        try: J = json.loads(f.read_text(encoding="utf-8"))
        except ValueError: continue
        todo += [(j, k, p) for j in J for k in range(j.get("n", 1)) for p in [OUT / f"{j['name']}{'' if k == 0 else f'-{k + 1}'}.png"] if not p.exists() and p.name not in bad and all((H / r).exists() for r in j["refs"])]
    if not todo:
        if time.time() - last > 100: say("nothing new for 100 s"); break
        time.sleep(2); continue
    texts([j["prompt"] for j, _, _ in todo[:12]]); j, k, f = todo[0]; t = time.time()
    try: im = pipe(image=[Image.open(H / r).convert("RGB") for r in j["refs"]], prompt_embeds=torch.load(slot(j["prompt"])).to(GPU), width=j["w"], height=j["h"], guidance_scale=1.0, num_inference_steps=j.get("steps", 4), generator=torch.Generator("cuda").manual_seed(j.get("seed", 1) + 100 * k)).images[0]; im.save(f); say(f"{f.name} {im.size} {time.time() - t:.1f} s, {len(todo) - 1} to do")
    except Exception as e: bad.add(f.name); say("FAILED", f.name, repr(e)[:300])
    last = time.time()
say(f"end after {(time.time() - T0) / 60:.1f} min")
