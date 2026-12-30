"""Sound and captions for the test clips of cut v2 (test8.py writes their clip.json):  uv run --no-project --python 3.12 --with numpy --with scipy --with soundfile --with soxr --with pyloudnorm python -X utf8 mix8.py t0 [t4 ...]
The voice is v1's own, taken out of the final mix of the film (mix - music - effects), so it is exactly as loud as there. Music: slices of v1's music, or a wav file. Effects: played as tools/score_mix.py plays them, at the film's level.
Under the picture runs a dark strip with the line: white = v1's voice, gold mark = a new line that is not recorded yet. Writes <part>/<part>.mp4 (1080p) and <part>/<part>-720.mp4 (for the page)."""
import json, pathlib, shutil, subprocess, sys
import numpy as np, soundfile as sf
R = pathlib.Path(__file__).resolve().parent; EP = R.parent; ROOT = EP.parents[1]; MIX = EP / "final_v1/mix"; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "score")]
import score_mix as M
SR, FONT = M.SR, "font.ttf"  # ffmpeg runs inside the folder of the caption texts, so no path needs escaping

def cut(f, a, sec):
    with sf.SoundFile(str(f)) as s: assert s.samplerate == SR, f; s.seek(int(max(0, a) * SR)); return s.read(int(sec * SR), dtype="float64", always_2d=True)
def fade(x, i, o):
    n, m = int(i * SR), int(o * SR)
    if n: x[:n] *= np.sin(np.linspace(0, np.pi / 2, min(n, len(x))))[:, None]
    if m: x[-m:] *= np.cos(np.linspace(0, np.pi / 2, min(m, len(x))))[:, None]
    return x
def own(a, sec): return cut(MIX / "mix.wav", a, sec) - cut(MIX / "music.wav", a, sec) - cut(MIX / "sfx.wav", a, sec)
G = M.lufs(own(92, 60)) - M.lufs(cut(EP / "final_v1/ep/audio/narration.wav", 92, 60))  # how much the film's last fader moved everything

def add(out, y, t):
    a = int(round(t * SR)); y = y[max(0, -a):]; a = max(0, a); y = y[:max(0, len(out) - a)]; out[a:a + len(y)] += y
def video(src, wav, caps, out, h, crf, frames=None):
    """the picture with its strip; caps: [from, to, text, kind]"""
    k = h / 720; bar = round(64 * k / 2) * 2 if caps else 0; f = [f"scale=-2:{h}:flags=lanczos"]
    if caps: f.append(f"pad=iw:ih+{bar}:0:0:color=0x15222E")
    D = out.parent / "_cap"; D.mkdir(exist_ok=True); shutil.copy("C:/Windows/Fonts/georgia.ttf", D / FONT)
    for i, (a, b, s, kind) in enumerate(caps):
        p = D / f"{out.stem}-{i}.txt"; p.write_text(s, encoding="utf-8"); on = f"enable='between(t,{max(0, a):.3f},{b:.3f})'"; size = 27 * k * min(1, 78 / max(1, len(s)))
        f.append(f"drawtext=fontfile={FONT}:textfile={p.name}:expansion=none:fontsize={size:.1f}:fontcolor={'0xF4EFE2' if kind == 'voice' else '0xF2C46A'}:x=(w-text_w)/2{'+' + str(round(44 * k)) if kind == 'new' else ''}:y={h}+({bar}-text_h)/2-{round(1 * k)}:{on}")
        if kind == "new": f.append(f"drawtext=fontfile={FONT}:text='NEW':fontsize={17 * k:.1f}:fontcolor=0x15222E:box=1:boxcolor=0xF2C46A:boxborderw={round(6 * k)}:x={round(26 * k)}:y={h}+({bar}-text_h)/2:{on}")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0", "-vf", ",".join(f), "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k" if h > 720 else "112k", "-movflags", "+faststart", *(["-frames:v", str(frames)] if frames else []), str(out)], capture_output=True, text=True, cwd=D); assert r.returncode == 0, r.stderr[-1500:]

def clip(name):
    D = R / name; c = json.loads((D / "clip.json").read_text(encoding="utf-8")); n = round(c["frames"] / 30 * SR)
    if "film" in c:  # a part of the film as it was: its finished sound, untouched
        wav = D / "sound.wav"; y = fade(cut(MIX / "mix.wav", c["film"], n / SR), .25, .45); sf.write(wav, y, SR, subtype="PCM_24")
        for h, crf, e in ((1080, 18, ""), (720, 25, "-720")): video(R / c["video"], wav, c["captions"], D / f"{name}{e}.mp4", h, crf, c["frames"])
        return print(f"{name}: {n / SR:.2f} s, all {M.lufs(y):.1f} LUFS, peak {20 * np.log10(np.abs(y).max()):.1f} dB, page clip {(D / f'{name}-720.mp4').stat().st_size / 1e6:.1f} MB")
    voice, music = np.zeros((n, 2)), np.zeros((n, 2))
    for t, a, sec in c["voice"]: add(voice, fade(own(a, sec), .015, .03), t)
    for t, src, sec, db, i, o in c["music"]:
        x = cut(MIX / "music.wav", src, sec) if not isinstance(src, str) else M.load(R / src).astype("float64")[:int(sec * SR)]; add(music, fade(M.gain(x, db), i, o), t)
    fx, placed = M.effects(EP, R.name, [{"id": name, "start_frame": 0}], [], n, 0); fx = M.gain(fx, G); up = np.zeros(n)  # where a line has no voice yet, music and effects come up as in the narrator's pauses
    for a, b, _, kind in c["captions"]:
        if kind == "new": up[int(max(0, a) * SR):int(b * SR)] = 1
    up = M.smooth(up, .7)[:, None] if up.any() else up[:, None]; music *= 10 ** (8 * up / 20); fx *= 10 ** (6 * up / 20); mix = voice + music + fx; pre, wav = D / "_pre.wav", D / "sound.wav"; sf.write(pre, mix.astype(np.float32), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-af", "alimiter=limit=0.85:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s24le", str(wav)], check=True); pre.unlink()
    for h, crf, e in ((1080, 18, ""), (720, 25, "-720")): video(D / "proj/chapter.mp4", wav, c["captions"], D / f"{name}{e}.mp4", h, crf)
    y = M.load(wav); L = lambda x: M.lufs(x) if np.abs(x).max() > 1e-4 else float("nan"); print(f"{name}: {len(y) / SR:.2f} s, all {M.lufs(y):.1f} LUFS, voice {L(voice):.1f}, music {L(music):.1f}, effects {L(fx):.1f} ({len(placed)}), peak {20 * np.log10(np.abs(y).max()):.1f} dB, page clip {(D / f'{name}-720.mp4').stat().st_size / 1e6:.1f} MB")
if __name__ == "__main__":
    print(f"level of the film's last fader: {G:+.2f} dB")
    for x in sys.argv[1:]: clip(x)
