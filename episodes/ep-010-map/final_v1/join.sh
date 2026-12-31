#!/usr/bin/env bash
# Join the seven finished parts and the mix into the full cut, then make the lighter viewing copy.   bash final_v1/join.sh [full|view|both]
set -e
O=C:/Users/ash/AppData/Local/Temp/map_render; cd "/e/Youtube/Story of Everything/episodes/ep-010-map/final_v1"
OUT=ep-010-map-v1.mp4; VIEW=ep-010-map-v1-review.mp4; what=${1:-both}; D=${DEST:-.}
if [ "$what" != view ]; then
  : > $O/concat.txt; for c in c0 c1 c2 c3 c4 c5 c6; do echo "file '$O/$c.mp4'" >> $O/concat.txt; done
  ffmpeg -y -v error -f concat -safe 0 -i $O/concat.txt -i mix/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -movflags +faststart -metadata title="Nobody Has Ever Seen Our Galaxy. So Who Drew the Map?" "$D/$OUT"
  ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets,width,height,r_frame_rate,duration:format=duration,size -of default=nw=1 "$D/$OUT"
fi
if [ "$what" != full ]; then
  ffmpeg -y -v error -i "$D/$OUT" -c:v libx264 -preset slow -crf 22 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$D/$VIEW"
  ls -la "$D/$VIEW"
fi
