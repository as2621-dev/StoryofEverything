"""the picture of a sound: time to the right, pitch upwards (log), one row per file   spec.py out.png file ..."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import stft
rows = []
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True).stdout, "f4"); fr, t, Z = stft(a, 24000, nperseg=1024, noverlap=768); S = 20 * np.log10(np.abs(Z) + 1e-7); q = np.geomspace(60, 11000, 150); S = np.array([S[np.argmin(np.abs(fr - v))] for v in q])[::-1]; S = np.clip((S + 95) / 75, 0, 1)
    im = Image.fromarray((S * 255).astype("uint8")).resize((760, 150)).convert("RGB"); d = ImageDraw.Draw(im); e = np.abs(a); d.text((6, 4), f"{f}  {len(a) / 24000:.1f} s  peak {20 * np.log10(e.max() + 1e-9):.0f} dB", fill=(255, 220, 90))
    env = np.array([np.sqrt((x * x).mean()) for x in np.array_split(a, 760)]); env = env / env.max(); d.line([(i, 149 - 60 * v) for i, v in enumerate(env)], fill=(255, 110, 90)); rows.append(im)
W = Image.new("RGB", (1530, 160 * ((len(rows) + 1) // 2)))
for i, r in enumerate(rows): W.paste(r, (770 * (i % 2), 160 * (i // 2)))
W.save(sys.argv[1]); print(W.size)
