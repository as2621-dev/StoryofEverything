#!/usr/bin/env bash
# bash final_v1/checks.sh c0 [c1 ...]     Checks of a finished part: stale or flickering pictures, bright flashes, and one still for every word that a scene waits for. Results: <temp>/ep8w/chk
cd "/e/Youtube/Story of Everything/episodes/ep-008-helicopter/build_r1"; T="C:/Users/ash/AppData/Local/Temp/ep8w"; O="$T/chk"; mkdir -p "$O"
for c in "$@"; do V="$T/parts/$c/chapter.mp4"; echo "== $c"
  uv run --no-project --with numpy python -X utf8 ../final_v1/check_blink.py "$V" > "$O/blink_$c.txt" 2>&1; echo "blink: $(wc -l < "$O/blink_$c.txt") lines"; cut -c1-200 "$O/blink_$c.txt" | head -${LINES_MAX:-40}
  uv run --no-project --with numpy python -X utf8 ../final_v1/check_flash.py "$V" 2>&1 | tail -3
  uv run --no-project --with pillow python -X utf8 ../final_v1/check_beats.py $c "$V" "$O/beats_$c" 2>&1 | tail -3
done
