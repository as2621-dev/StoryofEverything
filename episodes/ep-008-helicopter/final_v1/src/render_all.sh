#!/usr/bin/env bash
# Render the parts one after another (all, or the ones named): bash render_all.sh [c0+c1 c2 ...]     Each group waits for the shared render lock and gives it back afterwards; short parts go together (+).
# The renderer keeps all single frames beside its output file, and E is nearly full: frames and finished parts go to drive C, <temp>/ep8w/parts/cN/chapter.mp4.
# WORKERS=10: more browsers at once than the renderer takes by itself (6), so that the others in the line wait for a shorter time.
# A part whose film is newer than its project is left as it is, so the list can be started again after an interruption.
cd "$(dirname "$0")"; source lock.sh; [ -n "$HAVE_TURN" ] && { take_lock() { :; }; free_lock() { :; }; }  # turn.py holds the lock for us
trap 'free_lock render' EXIT; T="C:/Users/ash/AppData/Local/Temp/ep8w/parts"
for g in ${@:-c0+c1 c2 c3 c4 c5 c6}; do
  L=(); for c in ${g//+/ }; do O="$T/$c/chapter.mp4"; mkdir -p "$T/$c"; if [ -f "$O" ] && [ -z "$(find $c/proj/index.html $c/proj/compositions -newer "$O" | head -1)" ]; then echo "$c is up to date"; else L+=($c); fi; done
  [ ${#L[@]} -eq 0 ] && continue; echo "$g waits, $(date +%T)"; take_lock render "ep-008, ${L[*]}, one turn"
  for c in ${L[@]}; do O="$T/$c/chapter.mp4"
    echo "$c starts, $(date +%T), free on C: $(df -h /c | tail -1 | awk '{print $4}'), on E: $(df -h /e | tail -1 | awk '{print $4}')"
    s=$(date +%s); (cd $c/proj && npx --yes hyperframes@0.9.59 render -q looks -w ${WORKERS:-auto} -o "$O" > render.log 2>&1); r=$?
    n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$O" 2>/dev/null | tr -d ',\r'); echo "$c exit $r, ${n:-0} frames, $(( $(date +%s) - s )) s, $(date +%T)"
  done; free_lock render
done
