#!/usr/bin/env bash
# bash cut_span.sh <video> <its start in the film> <sound> <the sound's start in the film> <shot id> <shot's start in the film> <length>: a review clip out of a rendered span (720p, crf 27, aac 96k) -> ../review/v3/<shot>.mp4
cd "$(dirname "$0")"; a=$(python -c "print(round($6-$2,4))"); b=$(python -c "print(round($6-$4,4))")
ffmpeg -y -v error -ss "$a" -i "$1" -ss "$b" -i "$3" -t "$7" -map 0:v -map 1:a -vf scale=1280:720 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "../review/v3/$5.mp4"
echo "$5 from $a / sound $b: $(ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames:format=duration,size -of csv=p=0 "../review/v3/$5.mp4" | tr '\r\n' '  ')"
