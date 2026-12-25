#!/usr/bin/env bash
# v8: render all chapters, tighten the pauses, mix, assemble. Run from the repo root in Git Bash.
set -e
E=episodes/ep-001-run-and-manhattan
for c in ${*:-1 2 3 4 5 6 7 8}; do  # pass chapter numbers to render only those
  (cd $E/build_r5/c$c/proj && npx --yes hyperframes@0.9.59 render -o ../chapter_v8.mp4 > ../render_v8.log 2>&1); echo "rendered c$c"
done
UV="uvx --with numpy --with soundfile --with pyloudnorm python -X utf8"
$UV tools/tighten_pauses.py $E build_r5 $E/final_v8 --video
$UV tools/sound_mix.py $E/final_v8/ep build_r5
ffmpeg -nostdin -y -v error -i $E/final_v8/video.mp4 -i $E/final_v8/ep/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart $E/final_v8/ep-001-nutmeg-v8-final.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $E/final_v8/ep-001-nutmeg-v8-final.mp4
