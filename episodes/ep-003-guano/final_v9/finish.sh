#!/bin/bash
# Encode v9 chapters for delivery:  bash final_v9/finish.sh enc 1 2 3 4 6   then join with the sound:  bash final_v9/finish.sh join
# Run from episodes/ep-003-guano. Chapter 5 is unchanged from v8, so its v8 part is reused as it is.
set -e; mkdir -p out/v9_parts
if [ "$1" = enc ]; then shift; for c in "$@"; do
  ffmpeg -y -v error -i build_v9/c$c/proj/chapter.mp4 -an -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 out/v9_parts/c$c.mp4 & done; wait; exit; fi
[ -f out/v9_parts/c5.mp4 ] || cp out/v8_parts/c5.mp4 out/v9_parts/c5.mp4
python - <<'P'
import json,subprocess,sys
bad=[];L=[]
for c in json.load(open('build_v9/plan.json')):
    f=f"out/v9_parts/{c['id']}.mp4";n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0)
    if n!=c['frames']: bad.append((f,n,c['frames']))
    L.append(f"file '../{f}'")
if bad: sys.exit(f'frame counts wrong: {bad}')
open('final_v9/concat.txt','w').write('\n'.join(L)+'\n')
P
ffmpeg -y -v error -f concat -safe 0 -i final_v9/concat.txt -i build_v9/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart out/ep-003-guano-v9.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -show_entries format=size -of csv=p=0 out/ep-003-guano-v9.mp4
