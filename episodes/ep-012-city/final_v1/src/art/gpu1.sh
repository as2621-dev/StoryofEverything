#!/usr/bin/env bash
# bash gpu.sh "what" command ...: wait for the shared graphics card (E:/Youtube/_gpu_lock, one job at a time for all sessions), run the command, give the card back
# The lock is only removed when it is still ours: somebody else may hold it by then. HAVE=1: we hold the lock already (an earlier run of ours was stopped)
L=E:/Youtube/_gpu_lock; W="The City $$: $1"; shift
free() { grep -q "The City $$" $L/who.txt 2>/dev/null && rm -f $L/who.txt && rmdir $L; }
trap free EXIT
if [ -n "$HAVE" ] && grep -q "The City" $L/who.txt 2>/dev/null; then echo "$W, $(date)" > $L/who.txt
else while :; do until mkdir $L 2>/dev/null; do sleep 1; done; echo "$W, $(date)" > $L/who.txt; sleep 3; grep -q "The City $$" $L/who.txt 2>/dev/null && break; done; fi
echo "card at $(date +%H:%M:%S)"; "$@"; echo "exit $? at $(date +%H:%M:%S)"
