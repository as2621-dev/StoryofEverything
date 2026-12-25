#!/usr/bin/env bash
# Cut the joined film into six small files for the outside check (same start times as the shot lists in P_a..P_f.md).
# Usage: bash make_parts.sh [a b …]   (default: all)
set -e
cd "/e/Youtube/Story of Everything/episodes/ep-004-cable/final_v4/film_review"; mkdir -p parts
declare -A S=([a]=0 [b]=141.5 [c]=245.2 [d]=361.9 [e]=506.2 [f]=634.0) D=([a]=141.6 [b]=103.8 [c]=116.8 [d]=144.4 [e]=127.8 [f]=174.2)
for p in ${@:-a b c d e f}; do
  ffmpeg -y -v error -ss ${S[$p]} -i ../ep-004-cable-v4.mp4 -t ${D[$p]} -vf "fps=5,scale=854:480" -c:v libx264 -preset medium -crf 31 -pix_fmt yuv420p -c:a aac -b:a 48k -ac 1 -movflags +faststart parts/part_$p.mp4
  ls -la parts/part_$p.mp4
done
