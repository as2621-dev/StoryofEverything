#!/usr/bin/env bash
export HYPERFRAMES_HISTORY_ROOT="$(cygpath -w "$(cd "$(dirname "$0")/../../.." && pwd)/.up/hf-history")"
# Render only a span of a part: bash render_range.sh <part> <from> <to> <name>   -> <part>/proj/<name>.mp4 (times in seconds of the part)
cd "$(dirname "$0")"; T="$(cygpath -w "$(cd ../../../.up/tmp && pwd)")"; export TEMP="$T" TMP="$T" TMPDIR="$T"; s=$(date +%s)
(cd $1/proj && npx --yes hyperframes@0.9.59 render -q looks --start "$2" --end "$3" -o "$4.mp4" > "render-$4.log" 2>&1); r=$?
echo "$1 $2-$3 exit $r, $(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets,start_time -of csv=p=0 $1/proj/$4.mp4 2>/dev/null | tr '\r\n' '  ') frames, $(( $(date +%s) - s )) s"
