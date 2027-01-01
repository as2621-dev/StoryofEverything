#!/usr/bin/env bash
# Render the parts one after another (all, or the ones named): bash render_all.sh [c0 c1 ...]
# E: is nearly full, so the finished parts lie on C: ($OUT/c0.mp4 ...). Take the render lock first:
# LOCK=E:/Youtube/_render_lock python -X utf8 art/gpu.py "ep-012, c0 c1" "C:/Program Files/Git/bin/bash.exe" render_all.sh c0 c1
OUT=C:/Users/ash/_ep012_work/parts; mkdir -p $OUT; cd "$(dirname "$0")"; for c in ${@:-c0 c1 c2 c3 c4 c5 c6}; do
  s=$(date +%s); (cd $c/proj && npx --yes hyperframes@0.9.59 render -q looks -o $OUT/$c.new.mp4 > render.log 2>&1); r=$?
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $OUT/$c.new.mp4 2>/dev/null | tr -d ',\r')
  if [ $r = 0 ] && [ "${n:-0}" -gt 100 ]; then mv -f $OUT/$c.new.mp4 $OUT/$c.mp4; fi
  echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s"
done
