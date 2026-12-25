#!/bin/bash
# Render v11 chapters (picture only): bash final_v11/render_all.sh 1 2 3 ...   Two of these can run side by side. Run from episodes/ep-003-guano.
for c in "$@"; do
  rm -f build_v11/c$c/proj/chapter.mp4
  (cd build_v11/c$c/proj && npx --yes hyperframes@0.9.59 render -o chapter.mp4 --quality standard > ../render_v11.log 2>&1); echo "c$c rc $? $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 build_v11/c$c/proj/chapter.mp4)"
done
