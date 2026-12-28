"""lag.py <shot> ...: is the voice in each new clip where it is in the clip of cut v2? Shift of the sound in milliseconds, and length of picture and sound"""
import subprocess, sys, json, numpy as np
NEW = "../review/v3/%s.mp4"; OLD = "E:/Youtube/Story of Everything/episodes/ep-006-gps/review/v2/clips/%s.mp4"
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
for s in sys.argv[1:]:
    a, b = rd(NEW % s), rd(OLD % s); n = min(len(a), len(b)); a, b = a[:n], b[:n]; k = 1 << (2 * n - 1).bit_length(); c = np.fft.irfft(np.fft.rfft(a, k) * np.conj(np.fft.rfft(b, k)), k); m = 4000; c = np.concatenate([c[-m:], c[:m + 1]]); i = int(c.argmax())
    q = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,width,height", "-of", "json", NEW % s], capture_output=True, text=True).stdout)["streams"]
    print(f"{s:8s} shift {(i - m) / 8:+.1f} ms, likeness {c[i] / np.sqrt((a ** 2).sum() * (b ** 2).sum()):.3f}, " + ", ".join(f"{t['codec_type']} {float(t['duration']):.2f} s" + (f" {t['width']}x{t['height']}" if "width" in t else "") for t in q))
