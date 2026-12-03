"""Find narrator inhales by code: aperiodic, mid-band (centroid 800-3000 Hz), 14-40 dB under the speech level, 0.25-1.2 s.
Used by sound_mix_v2.py (gain only: speech is never cut, moved or stretched).
  python tools/breaths.py episodes/<ep>   (prints the regions found)
"""
import numpy as np

def find_breaths(mono, sr, lo_db=40.0, hi_db=14.0, min_s=0.25, max_s=1.2):
    hop = int(0.025 * sr); n = len(mono) // hop
    fr = mono[:n * hop].reshape(n, hop)
    rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-12)
    R = np.median(rms[rms > rms.max() - 30])  # typical speech frame level
    win = np.hanning(hop); S = np.abs(np.fft.rfft(fr * win, axis=1)) ** 2; f = np.fft.rfftfreq(hop, 1 / sr)
    cen = (S * f).sum(1) / (S.sum(1) + 1e-20)
    # periodicity: normalised autocorrelation peak for 80-400 Hz pitch
    x = fr - fr.mean(1, keepdims=True); F = np.fft.rfft(x, 2 * hop, axis=1); ac = np.fft.irfft(np.abs(F) ** 2, axis=1)[:, :hop]
    ac /= ac[:, :1] + 1e-20; per = ac[:, int(sr / 400):int(sr / 80)].max(1)
    cand = (rms > R - lo_db) & (rms < R - hi_db) & (cen > 800) & (cen < 3000) & (per < 0.5)
    regs, i = [], 0
    while i < n:
        if cand[i]:
            j = i
            while j + 1 < n and (cand[j + 1] or (j + 2 < n and cand[j + 2])): j += 1
            a, b = i * hop / sr, (j + 1) * hop / sr
            if min_s <= b - a <= max_s: regs.append((round(a, 3), round(b, 3), round(float(rms[i:j + 1].max() - R), 1)))
            i = j + 1
        else: i += 1
    return regs

if __name__ == "__main__":
    import sys, subprocess, pathlib
    ep = pathlib.Path(sys.argv[1]); sr = 48000
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ep / "audio" / "narration.wav"), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    r = find_breaths(np.frombuffer(pcm, np.float32), sr); print(len(r), "breaths")
    for a, b, d in r: print(f"{int(a//60)}:{a%60:05.2f} {a:8.2f}-{b:8.2f} peak {d:+.1f} dB vs speech")
