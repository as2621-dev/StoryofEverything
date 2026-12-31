#!/usr/bin/env bash
# Render parts one after another, one at a time. HyperFrames itself lets only one render run on this PC and waits for its turn, so no lock of our own is
# needed (agreed with the sessions of the other films on 2026-12-31). The files go to C:, because E: is nearly full.
#   bash final_v1/render.sh c0 c1 ...        -> C:/Users/ash/AppData/Local/Temp/map_render/<part>.mp4
# If its line is too long: final_v1/own_render.py makes the same frames beside it (c2 to c6 of cut v1 were made that way, c0 and c1 with this script).
O=C:/Users/ash/AppData/Local/Temp/map_render; mkdir -p $O; cd "/e/Youtube/Story of Everything/episodes/ep-010-map/build_r1"
for c in ${@:-c0 c1 c2 c3 c4 c5 c6}; do
  s=$(date +%s); echo "$c starts at $(date +%H:%M:%S)"; (cd $c/proj && rm -f $O/$c.mp4 && npx --yes hyperframes@0.9.59 render -q looks -o $O/$c.mp4 > $O/$c.log 2>&1); r=$?
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $O/$c.mp4 2>/dev/null | tr -d ',\r')
  echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s with the wait, $(du -m $O/$c.mp4 2>/dev/null | cut -f1) MB; free on C: $(df -h /c | tail -1 | awk '{print $4}')"
done
