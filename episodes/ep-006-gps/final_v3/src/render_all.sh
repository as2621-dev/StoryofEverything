#!/usr/bin/env bash
# Render the parts one after another (all, or the ones named): bash render_all.sh [c0 c1 ...]
cd "$(dirname "$0")"; T="$(cygpath -w "$(cd ../../../.up/tmp && pwd)")"; export TEMP="$T" TMP="$T" TMPDIR="$T"  # drive C is nearly full: the renderer keeps its frames on the project drive
for c in ${@:-c0 c1 c2 c3 c4 c5 c6}; do
  s=$(date +%s); (cd $c/proj && rm -f chapter.mp4 && npx --yes hyperframes@0.9.59 render -q looks -o chapter.mp4 > render.log 2>&1); r=$?
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $c/proj/chapter.mp4 2>/dev/null | tr -d ',\r')
  echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s"
done
