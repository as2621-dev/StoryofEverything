"""v8 soundtrack. Voice and music are the v7 stems with the 0.5 s pause added (narration_edits.json); the effects are placed
again from build_v8/*/proj/sfx.json with sound_mix_v2.py's own code. Run from the episode folder's build_v8."""
import json,math,pathlib,re,subprocess,sys
import numpy as np,pyloudnorm as pyln,soundfile as sf
SR=48000;ep=pathlib.Path('..').resolve();ROOT=ep.parents[1];meter=pyln.Meter(SR);src=(ROOT/'tools/sound_mix_v2.py').read_text(encoding='utf8')
AT,ADD=77.75,0.5;MUSIC_AT=135.0
def cut(a,b): i=src.index(a);return src[i:src.index(b,i)]
G=dict(json=json,math=math,pathlib=pathlib,re=re,subprocess=subprocess,sys=sys,np=np,pyln=pyln,sf=sf,SR=SR,ROOT=ROOT,meter=meter,NO_SFX=False)
exec(cut('MUSIC_UNDER, GAP_UP','meter = '),G);exec(cut('def load','timeline = '),G)
def effects(build,plan,timeline,n):
    (ep/'audio').mkdir(exist_ok=True);keep=(ep/'audio/sfx_placed.json').read_bytes()
    g=dict(G,ep=ep,BUILD=build,plan=plan,timeline=timeline,total_n=n,voice=np.zeros((n,2),np.float32))
    try: exec(cut('sfx = np.zeros_like(voice)','mix = voice + music_c + sfx'),g)
    finally: (ep/'audio/sfx_placed.json').write_bytes(keep)
    return g['sfx'],g['placed']
plan=json.loads((ep/'build_v7/plan.json').read_text());tl=json.loads((ep/'audio/timeline.json').read_text());D=ep/'audio/music_v7/stems'
v,m,s=[sf.read(D/f'{k}.wav',dtype='float32')[0] for k in('voice','music','sfx')]
s7,_=effects('build_v7',plan,tl,len(v));gain=float((s7*s).sum()/(s7*s7).sum());res=float((s-gain*s7).std()/s.std());print('v7 check: gain %.4f residual %.5f'%(gain,res))
assert res<0.02,'the effects code no longer reproduces v7'
def ins(x,at):
    k=int(at*SR);print('level at insert %.2f s: %.5f'%(at,np.abs(x[k-960:k+960]).max()));return np.concatenate([x[:k],np.zeros((int(ADD*SR),2),x.dtype),x[k:]])
v8,m8=ins(v,AT),ins(m,MUSIC_AT);p8=[dict(c,start_frame=c['start_frame']+(15 if c['id']>'c2' else 0),frames=c['frames']+(15 if c['id']=='c2' else 0)) for c in plan]
json.dump(p8,open('plan.json','w'),indent=1);sh=lambda t:t+ADD if t>=AT else t
s8,placed=effects('build_v8',p8,[dict(x,start=sh(x['start']),end=sh(x['end'])) for x in tl],len(v8));s8=(gain*s8).astype(np.float32)
O=ep/'audio/v8';O.mkdir(exist_ok=True);json.dump(placed,open(O/'sfx_placed.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
for k,x in(('voice',v8),('music',m8),('sfx',s8)): sf.write(O/f'{k}.wav',x,SR,subtype='FLOAT')
sf.write(O/'mix_pre.wav',v8+m8+s8,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-y','-v','error','-i',str(O/'mix_pre.wav'),'-af','alimiter=limit=0.85:attack=1:release=50:level=false','-ar',str(SR),'-c:a','pcm_s24le',str(ep/'audio/mix_v8.wav')],check=True)
f=sf.read(ep/'audio/mix_v8.wav')[0];print('mix %.3f s %.1f LUFS peak %.2f dB, %d effects'%(len(f)/SR,meter.integrated_loudness(f),20*math.log10(abs(f).max()),len(placed)))
def loud(x):  # effects against the voice where each one plays
    return 20*math.log10(float(np.sqrt((x**2).mean()))+1e-9)
for q in placed:
    a=int(q['t_global']*SR);z=slice(a,a+SR//2)
    if loud(s8[z])>loud(v8[z])-6: print('loud under voice?',q['ch'],q['t_global'],q['sfx'],round(loud(s8[z]),1),round(loud(v8[z]),1))
