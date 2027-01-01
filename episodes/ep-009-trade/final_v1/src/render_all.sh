#!/usr/bin/env bash
# Render the parts one after another (all, or the ones named): bash render_all.sh [c0 c1 ...]. The parts go to C:, E: is nearly full. Eight workers, said out loud: when the PC is busy
# HyperFrames measures itself slow and goes down to one worker, and then a part takes three hours and everybody waits.
O=C:/Users/ash/ep-009-trade-render; mkdir -p "$O"; cd "$(dirname "$0")"; for c in ${@:-c0 c1 c2 c3 c4 c5 c6}; do
  s=$(date +%s); (cd $c/proj && rm -f "$O/$c.mp4" && npx --yes hyperframes@0.9.59 render -q looks -w ${WORKERS:-8} --browser-timeout=240 --player-ready-timeout=240000 -o "$O/$c.mp4" > render.log 2>&1); r=$?
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$O/$c.mp4" 2>/dev/null | tr -d ',\r')
  echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s"
done
