#!/usr/bin/env bash
# Join the finished pieces (c0a = the new opening, m1b = the rest of c0 c1 c2, m2a c4b m2b = c3 c4 with the two scientists, c5a c5b c5c = c5 with the corrected drawing hand, c6; see build_r1/merge.py and split.py) and the mix into the full cut, then make the lighter viewing copy.
# Drive E: is nearly full, so both films are written to %TEMP%/slp/final on drive C:.
# Usage (Git Bash, from anywhere): bash final_v1/join.sh [full|view|both]
set -e
E="/e/Youtube/Story of Everything/episodes/ep-011-sleep"; cd "$E/final_v1"
T="$(cygpath -m "$TEMP")"; MIX="$T/slp/mix/mix.wav"; F="$T/slp/final"; mkdir -p "$F"; OUT=ep-011-sleep-v1.mp4; VIEW=ep-011-sleep-v1-review.mp4; what=${1:-both}
if [ "$what" != view ]; then
  : > concat.txt; for c in c0a m1b m2a c4b m2b c5a c5b c5c c6; do echo "file '$T/slp/parts/$c.mp4'" >> concat.txt; done
  ffmpeg -y -v error -f concat -safe 0 -i concat.txt -i "$MIX" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -movflags +faststart -metadata title="You Can Talk to Someone Inside Their Dream" "$F/$OUT"
  ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets,width,height,r_frame_rate,duration:format=duration,size -of default=nw=1 "$F/$OUT"
fi
if [ "$what" != full ]; then
  ffmpeg -y -v error -i "$F/$OUT" -c:v libx264 -preset slow -crf 22 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$F/$VIEW"
  ls -la "$F/$VIEW"
fi
