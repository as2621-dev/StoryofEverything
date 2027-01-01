#!/usr/bin/env bash
# Join the seven finished parts and the mix into the full cut, then make the lighter viewing copy.
# Usage (Git Bash, from anywhere): bash final_v1/join.sh [full|view|both]
set -e
W="E:/Youtube/Story of Everything/episodes/ep-012-city"; cd "$W/final_v1"
OUT=ep-012-city-v1.mp4; VIEW=ep-012-city-v1-review.mp4; # the parts lie on C: (build_r1/render_all.sh), and so do both films while E: is full (final_v1/film_c is a link to that folder)
if [ -d film_c ]; then OUT=film_c/$OUT; VIEW=film_c/$VIEW; fi; what=${1:-both}
if [ "$what" != view ]; then
  : > concat.txt; for c in c0 c1 c2 c3 c4 c5 c6; do echo "file 'C:/Users/ash/_ep012_work/parts/$c.mp4'" >> concat.txt; done
  ffmpeg -y -v error -f concat -safe 0 -i concat.txt -i mix/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -movflags +faststart -metadata title="From 14 People Around a Fire to 33 Million in One City" "$OUT"
  ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets,width,height,r_frame_rate,duration:format=duration,size -of default=nw=1 "$OUT"
fi
if [ "$what" != full ]; then
  ffmpeg -y -v error -i "$OUT" -c:v libx264 -preset medium -crf 22 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$VIEW"
  ls -la "$VIEW"
fi
