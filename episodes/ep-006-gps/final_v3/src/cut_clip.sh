#!/usr/bin/env bash
# bash cut_clip.sh <part> <shot id> <start in the part> <length>: one review clip of the new part, made like the clips of the page (720p, crf 27, aac 96k) -> ../review/v3/<shot>.mp4
cd "$(dirname "$0")"; ffmpeg -y -v error -ss "$3" -i "$1/proj/chapter.mp4" -ss "$3" -i "$1/mix.wav" -t "$4" -map 0:v -map 1:a -vf scale=1280:720 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "../review/v3/$2.mp4"
echo "$2 $(ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames:format=duration,size -of csv=p=0 "../review/v3/$2.mp4" | tr '\r\n' '  ')"
