#!/usr/bin/env bash
# bash final_v1/strip.sh c0 [every seconds 1] [from] [to]     The finished part as contact sheets, one still every second with its time in the part: <temp>/ep8w/chk/strip_cN_01.png ...
T="C:/Users/ash/AppData/Local/Temp/ep8w"; c=$1; e=${2:-1}; a=${3:-0}; b=${4:-9999}
ffmpeg -y -v error -ss $a -to $b -copyts -i "$T/parts/$c/chapter.mp4" -vf "select='isnan(prev_selected_t)+gte(t-prev_selected_t\,$e-0.001)',scale=480:270,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='%{pts\:flt}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.7,tile=${COLS:-8}x${ROWS:-8}" -fps_mode vfr "$T/chk/strip_${c}_${5:-}%02d.png"
ls "$T/chk" | grep "strip_${c}_${5:-}"
