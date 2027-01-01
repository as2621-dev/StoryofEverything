#!/usr/bin/env bash
# Render the parts one after another (all, or the ones named): bash render_all.sh [c0 c1 ...]
# W=8: so many workers (with "auto" HyperFrames goes down to one or two when the PC is busy at the start, and one render then blocks the line for hours).
# The parts go to %TEMP%/slp/parts/cN.mp4 (drive E: is nearly full).
cd "$(dirname "$0")"; O="$(cygpath -m "$TEMP")/slp/parts"; mkdir -p "$O"; for c in ${@:-c0 c1 c2 c3 c4 c5 c6}; do
  s=$(date +%s); (cd $c/proj && rm -f chapter.mp4 "$O/$c.mp4" && npx --yes hyperframes@0.9.59 render -q looks -w ${W:-8} -o "$O/$c.mp4" > render.log 2>&1); r=$?
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$O/$c.mp4" 2>/dev/null | tr -d ',\r')
  echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s, $(du -m "$O/$c.mp4" | cut -f1) MB"
done
