#!/usr/bin/env bash
# bash gpu.sh "what" command ...: wait for the shared graphics card (E:/Youtube/_gpu_lock, one job at a time for all sessions), run the command, give the card back
L=E:/Youtube/_gpu_lock; W="The Map $$: $1"; shift
free() { grep -q "The Map $$" $L/who.txt 2>/dev/null && rm -f $L/who.txt && rmdir $L; }
trap free EXIT
while :; do until mkdir $L 2>/dev/null; do sleep 0.4; done; echo "$W, $(date)" > $L/who.txt; sleep 3; grep -q "The Map $$" $L/who.txt 2>/dev/null && break; done
echo "card at $(date +%H:%M:%S)"; "$@"; echo "exit $? at $(date +%H:%M:%S)"
