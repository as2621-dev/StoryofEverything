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
import time, torch, sys
from diffusers import AutoencoderKLFlux2
print(torch.__version__, torch.backends.cudnn.version(), torch.cuda.mem_get_info()[0] / 2**30, flush=True)
v = AutoencoderKLFlux2.from_pretrained("black-forest-labs/FLUX.2-klein-4B", subfolder="vae", torch_dtype=torch.bfloat16).to("cuda").eval()
for name, bench, dt, w, h, tile in (("512 bf16", False, torch.bfloat16, 512, 512, False), ("1344 bf16 tiled", False, torch.bfloat16, 1344, 752, True), ("1344 bf16", False, torch.bfloat16, 1344, 752, False), ("1344 fp32", False, torch.float32, 1344, 752, False)):
    v.to(dt); (v.enable_tiling if tile else v.disable_tiling)(); torch.backends.cudnn.benchmark = bench; x = torch.rand(1, 3, h, w, device="cuda", dtype=dt) * 2 - 1
    for r in range(2):
        t = time.time()
        with torch.no_grad(): z = v.encode(x).latent_dist.mode()
        torch.cuda.synchronize(); a = time.time() - t; t = time.time()
        with torch.no_grad(): y = v.decode(z).sample
        torch.cuda.synchronize(); print(name, f"encode {a:.2f} s  decode {time.time() - t:.2f} s  peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GB  free {torch.cuda.mem_get_info()[0] / 2**30:.1f}", flush=True)
