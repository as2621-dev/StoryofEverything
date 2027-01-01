#!/usr/bin/env bash
# Text copy of the film's source for GitHub, build_r1/ -> final_v1/src/ (git ignores build folders). No pictures, voice, music or sounds. bash final_v1/copy_src.sh
set -e; cd "$(dirname "$0")/../build_r1"; O=../final_v1/src; mkdir -p $O
L=$(ls *.py *.js *.sh *.txt *.json; ls c?/*.js t0/*.js proj_base/*.json shared/assets/h8/*.js shared/assets/kit/*.js shared/assets/kit/*.css sfx8/manifest.json 2>/dev/null)
for f in $L; do mkdir -p "$O/$(dirname $f)"; cp "$f" "$O/$f"; done
[ -z "$(find $O -type f -size +400k)" ] || { echo "a file is too big for a text copy"; find $O -type f -size +400k; exit 1; }
find $O -type f | sed 's/.*\.//' | sort | uniq -c; du -sh $O
