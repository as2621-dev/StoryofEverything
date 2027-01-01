#!/usr/bin/env bash
# All remaining parts in one turn of the renderer (batch.py makes the project): bash render_batch.sh      -> C:/Users/ash/_ep012_work/parts/<part>.long.mp4, then cut_long.py
cd "$(dirname "$0")/all/proj" && s=$(date +%s) && npx --yes hyperframes@0.9.59 render -q looks -w 8 --batch ../rows.json -o "C:/Users/ash/_ep012_work/parts/{part}.long.mp4" > render.log 2>&1; echo "exit $?, $(( $(date +%s) - s )) s" > ../done.txt
