#!/usr/bin/env bash
# One viewing by Gemini (agy, gemini-4-neon-medium, the channel's account) of a piece of the finished film: a small copy with sound and a time strip, and the script with film times.
# bash final_v1/watch.sh <full video> <a|b> <from s> <to s>      prompt: agy/s2a_watch.md or s2b_watch.md, answer: agy/s2a_watch.out.md or s2b_watch.out.md   (a: 0 to 640.6, b: 640.6 to 900.73; the film was watched in two halves)
set -e; cd "/e/Youtube/Story of Everything/episodes/ep-008-helicopter"; V="$1"; K="$2"; A="$3"; B="$4"; W="C:/Users/ash/AppData/Local/Temp/ep8w/watch$K"; mkdir -p "$W"; E="$PWD/agy"
python -X utf8 - "$A" "$B" > "$W/script.txt" <<'EOF'
import json, sys
a, b = map(float, sys.argv[1:3]); m = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
for p in json.load(open("final_v1/film/audio/timeline.json", encoding="utf-8")):
    if a <= p["start"] < b: print(f"[{m(p['start'])} to {m(p['end'])}] {p['text']}")
EOF
ffmpeg -y -v error -ss "$A" -to "$B" -i "$V" -vf "fps=6,scale=640:360,pad=640:388:0:0:black,drawtext=fontfile='C\:/Windows/Fonts/consola.ttf':text='%{pts\:hms\:$A}':x=8:y=366:fontsize=18:fontcolor=white" -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 64k -ac 1 -movflags +faststart "$W/film.mp4"
ls -la "$W"; [ -n "$5" ] && exit; cd "$W"; agy -p "$(cat "$E/s2${K}_watch.md")" --model gemini-4-neon-medium --disable-slash-commands --sandbox > "$E/s2${K}_watch.out.md" 2> "$E/s2${K}_watch.err"
