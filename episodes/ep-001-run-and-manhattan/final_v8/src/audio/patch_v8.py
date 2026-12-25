"""v8 narration: swap in take 5's paragraphs for 1a-3 and 7b-8, drop "It's up for debate." from 7b-6 (the owner's v7
notes). Speech is never stretched; the 714.8 s timeline keeps its length, only silences move.
Writes audio/v8/{narration.wav,timeline.json,words.json}; the v5-v7 files stay as they are."""
import sys, json, pathlib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, "tools")
import tts_onetake as O
ep = pathlib.Path("episodes/ep-001-run-and-manhattan"); A = ep/"audio"; out = A/"v8"; out.mkdir(exist_ok=True)
SR = 48000
y, _ = sf.read(A/"narration.v5.wav", dtype="float32", always_2d=True); ch = y.shape[1]; n0 = round(714.8*SR); y = np.concatenate([y, np.zeros((n0-len(y), ch), y.dtype)])
tl = json.loads((A/"timeline.v5.json").read_text())
items, _ = O.paragraphs(ep)
take = A/"onetake"/"take_5.wav"; proc = A/"onetake"/"take_5.chain.wav"
if not proc.exists():
    subprocess.run(["ffmpeg","-y","-v","error","-nostdin","-i",str(take),"-af",O.T.VOICE_CHAIN,"-ar",str(SR),str(proc)],check=True)
x = O.load(take, O.SR); px, _ = sf.read(proc, dtype="float32", always_2d=True); px = px.mean(1)
res = O.split_take(take, items)
def rms(a):
    h = SR//50; e = np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1)); return np.sqrt((e[e > e.max()*.1]**2).mean())
def put(k_new, k_old, start):
    seg = res[k_new][0]
    pos = next(i for i in np.flatnonzero(x == seg[len(seg)//2]) - len(seg)//2 if i >= 0 and np.array_equal(x[i:i+len(seg)], seg))
    s = px[2*pos:2*(pos+len(seg))].copy()
    a, b = round((tl[k_old]["start"]-.12)*SR), round((tl[k_old]["end"]+.12)*SR)
    old = y[a:b].mean(1); g = rms(old)/rms(s); s *= g
    f = int(.02*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f)
    y[a:b] = 0
    i = round(start*SR); y[i:i+len(s)] = s[:,None]
    tl[k_old].update(text=items[k_new]["text"], start=round(start,2), end=round(start+len(s)/SR,2))
    print(items[k_new]["text"][:40], "gain dB %.2f"%(20*np.log10(g)), tl[k_old]["start"], tl[k_old]["end"])
K = lambda t: next(i["index"] for i in items if t in i["text"])
put(K("people who grew it"), 2, 13.02)
put(K("Everything Interesting"), 69, 703.05)
# 7b-6
m = np.sqrt(np.convolve(y[round(692*SR):round(698*SR)].mean(1)**2, np.ones(480)/480, "same"))
on = m > 10**(-45/20); ed = np.flatnonzero(np.diff(on.astype(int)))/SR + 692
runs = []
for a, b in zip(ed[0 if on[0]==0 else 1::2], ed[(1 if on[0]==0 else 2)::2]):
    if runs and a - runs[-1][1] < .18: runs[-1][1] = b
    else: runs.append([a, b])
print("runs", [[round(q,2) for q in r] for r in runs])
json.dump(runs, open(out/"runs.json","w"))
(d, tell) = [r for r in runs if 693.9 < r[0] < 697.2][:2]
prev = [r for r in runs if r[1] < d[0]][-1]
print("debate", d, "tell", tell, "prev", prev)
a, b = round((tell[0]-.05)*SR), round((tell[1]+.1)*SR); clip = y[a:b].copy()
y[round((d[0]-.05)*SR):b] = 0
new = prev[1] + .70
i = round((new-.05)*SR); f = 240
clip[:f] *= np.linspace(0,1,f)[:,None]; clip[-f:] *= np.linspace(1,0,f)[:,None]
y[i:i+len(clip)] = clip
tl[67].update(text=items[K("worth it?")]["text"], end=round(new + tell[1]-tell[0], 2))
print("tell now", new, "->", tl[67]["end"])
assert len(y) == n0
sf.write(out/"narration.wav", y, SR, subtype="PCM_24")
(out/"timeline.json").write_text(json.dumps(tl, indent=2))
# word times + check, on each changed paragraph alone (local Whisper)
W = O.T.load_whisper(); words = {}
for k in (2, 67, 69):
    a = tl[k]["start"]-.15; q = y[round(a*SR):round((tl[k]["end"]+.3)*SR)].mean(1)
    q16 = subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-ar","16000","-f","f32le","-"],input=q.astype(np.float32).tobytes(),capture_output=True).stdout
    ss,_ = W.transcribe(np.frombuffer(q16,np.float32).copy(), language="en", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    words[k] = [(w.word.strip(), round(w.start+a,2), round(w.end+a,2)) for s in ss for w in s.words]
    print(k, words[k])
json.dump(words, open(out/"words.json","w"))
