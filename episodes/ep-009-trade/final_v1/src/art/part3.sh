#!/usr/bin/env bash
# The last pictures of the film. Two other sessions have waited longer: this one asks for the card only after both have had a turn, at the latest after 60 minutes.
cd "$(dirname "$0")"; W=E:/Youtube/_gpu_lock/who.txt; s=0; c=0; end=$(( $(date +%s) + 3600 ))
while [ $(date +%s) -lt $end ]; do
  w=$(cat $W 2>/dev/null); case "$w" in *"The Sleep"*) s=1;; *"The City"*) c=1;; esac
  [ $s = 1 ] && [ $c = 1 ] && [ -z "$w" ] && break; sleep 5
done
echo "others had their turn: Sleep $s, City $c, $(date +%H:%M:%S)"
bash ../gpu.sh 12000 "last pictures, about 9 minutes" uv run --script klein.py stage2.json
ls raw | wc -l
