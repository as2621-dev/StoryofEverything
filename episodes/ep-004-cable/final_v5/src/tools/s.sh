# bash tools/s.sh c0 name "t1,t2,..." [cols] [width]  -> a contact sheet in the scratchpad
SP="C:/Users/ash/AppData/Local/Temp/claude/e0171a24f9983d86/09bf6b3b-6b50-51d9-8ce4-911d5d7a1027/scratchpad/v5"
uv run --no-project --with pillow python -X utf8 "$(dirname "$0")/../snap.py" $1 "$3" "$SP/$1_$2.png" ${4:-4} ${5:-480}
