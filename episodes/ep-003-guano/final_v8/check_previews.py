"""Is every approved shot preview really in the chapter renders? Two small frames per second of each preview against the same moment.
python final_v8/check_previews.py c1 c2 ...  (run from episodes/ep-003-guano)"""
import json,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
ONLY=[a for a in sys.argv[1:] if '-' in a];W,H=320,180;plan={c['id']:c for c in json.load(open('build_v8/plan.json'))};L=json.load(open('review/clips.json',encoding='utf8'));L=L if isinstance(L,list) else L['clips']
def fr(f,ss):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f,'-frames:v','1','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).astype(float) if len(b)==W*H else None
import os
def job(x):
    p=f"review/v8-preview/ep-003-v8-preview-{x['id']}.mp4"
    kind='preview' if os.path.exists(p) else 'v7 clip'
    if kind!='preview': p=f"review/v7/clips/{x['id']}.mp4"
    d=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.split()[0]);out=[]
    for t in np.arange(0.25,d-0.2,1.0):
        g=x['start']+t;g=75.8+t if x['id']=='2a-1' else g+(0.5 if g>=77.75 else 0)  # the 2a-1 preview already holds the pause
        c=[c for c in plan.values() if c['start_frame']/30<=g][-1]
        if c['id'] not in sys.argv[1:]: continue
        a=fr(p,t);k=[fr(f"build_v8/{c['id']}/proj/chapter.mp4",max(0,g-c['start_frame']/30+o)) for o in(-.067,0,.067)];k=[abs(a-q).mean() for q in k if q is not None and a is not None]
        if k: out.append((min(k),t))
    return x['id'],kind,out
with ThreadPoolExecutor(10) as ex:
    for i,kind,o in ex.map(job,[x for x in L if not ONLY or x['id'] in ONLY]):
        if o:
            m=max(o);print(i,kind,len(o),'worst %.2f at %.2f s, median %.2f'%(m[0],m[1],np.median([q[0] for q in o])),'  <-- LOOK' if m[0]>4 else '')
