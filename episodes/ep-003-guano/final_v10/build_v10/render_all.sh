#!/bin/bash
# Render v10 chapters (picture only): bash render_all.sh 1 2 3 ...  Two of these can run side by side.
# Owner-note previews are moved out of proj/ first.
cd "$(dirname "$0")"
for c in "$@"; do
  mkdir -p c$c/previews_html; mv c$c/proj/preview-*.html c$c/previews_html/ 2>/dev/null
  rm -f c$c/proj/chapter.mp4
  (cd c$c/proj && npx --yes hyperframes@0.9.59 render -o chapter.mp4 --quality standard > ../render_v10.log 2>&1); echo "c$c rc $? $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 c$c/proj/chapter.mp4)"
done
