#!/usr/bin/env python3
"""Stand-alone recordings of the score library, for listening and approving (episodes use tools/score_mix.py instead).

  python tools/score_render.py assets/music/library            all eight pieces, start to finish, plus the reel
  python tools/score_render.py assets/music/library sad reel   only these

reel = the eight moods in one go, joined by the library's own page turns, as they join inside a film; reel.json says
which piece starts when.
"""
import json, pathlib, subprocess, sys
import numpy as np, pyloudnorm as pyln, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "score"), str(ROOT / "tools")]
import pieces as P, score_band as B, score_mix as M

REEL = [("theme", 8), ("everyday", 8), ("curious", 12), ("excited", 16), ("tense", 8), ("sad", 8), ("wonder", 12), ("outro", 8)]


def play(name, bars, nxt=None, opening=False):
    """-> (audio with beat 0 at B.PRE seconds, seconds from beat 0 to the next piece's first beat or to the last chord)"""
    pc = P.PIECES[name]; spb = 60 / pc["bpm"]; notes, b = [], 0
    if opening and pc.get("open"): notes += pc["open"](0); b = 4
    notes += P.shift(P.bars(name, bars), b * 4); b += bars
    if nxt: notes += P.shift(P.page_turn(nxt, 4, pc["bpm"]), b * 4)
    else: notes += P.shift(P.cadence(name), b * 4) + P.shift(P.ending(name, last=True), b * 4 + 4)
    x = sum(B.perform(notes, lambda t: t * spb, seed=3, tail=5, rubato=pc["feel"][0], lilt=pc["feel"][1]).values())
    return M.gain(x, -20 + M.MOOD_DB.get(name, 0) - M.lufs(x)), (b + 1) * 4 * spb


def save(x, f, target=-16):
    tmp = f.with_suffix(".pre.wav"); sf.write(tmp, M.gain(x, target - M.lufs(x)).astype(np.float32), B.SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-af", "alimiter=limit=0.84:attack=2:release=80:level=false", "-ar", str(B.SR), "-c:a", "pcm_s24le", str(f)], check=True); tmp.unlink()
    print(f"{f.name}  {len(x) / B.SR:.0f} s", flush=True)


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); want = sys.argv[2:] or [*P.PIECES, "reel"]
    for i, (name, pc) in enumerate(P.PIECES.items(), 1):
        if name in want: save(play(name, 8 * len(pc["form"]), opening=True)[0], out / f"{i}-{pc['title'].lower().replace(' ', '-').replace('?', '')}.wav")
    if "reel" in want:
        t, parts = 0.0, []
        for k, (name, bars) in enumerate(REEL):
            x, d = play(name, bars, REEL[k + 1][0] if k + 1 < len(REEL) else None, opening=k == 0); parts.append((t, name, x)); t += d
        mix = np.zeros((int((t + 14) * B.SR), 2))
        for t0, _, x in parts: a = int(t0 * B.SR); mix[a:a + len(x)] += x[:len(mix) - a]
        mix = mix[:np.flatnonzero(np.abs(mix).max(1) > 1e-4)[-1]]; save(mix, out / "reel.wav")
        (out / "reel.json").write_text(json.dumps([dict(piece=n, title=P.PIECES[n]["title"], mood=P.PIECES[n]["mood"], start=round(t0 + B.PRE, 2)) for t0, n, _ in parts] + [dict(end=round(len(mix) / B.SR, 2))], indent=1))


if __name__ == "__main__":
    main()
