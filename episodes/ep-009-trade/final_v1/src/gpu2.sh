#!/usr/bin/env bash
# One job on the shared graphics card: bash gpu.sh NEED_MB "what" command args...
# Waits until NEED_MB of the card are free, takes the lock all film sessions use, runs the job, gives the lock back (only if it is still ours).
L=E:/Youtube/_gpu_lock; N=$1; W="The Trade $$: $2"; shift 2
room() { [ "$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | tr -d '\r ')" -ge "$N" ]; }
free() { grep -q "The Trade $$:" "$L/who.txt" 2>/dev/null && rm -f "$L/who.txt" && rmdir "$L"; }
trap free EXIT
[ -n "$NOWAIT" ] || sleep 65  # the other sessions look every 5 to 20 seconds: when the card has just been ours, one that waits gets its turn first
while :; do
  until room && mkdir "$L" 2>/dev/null; do sleep 4; done
  echo "$W, $(date)" > "$L/who.txt"; sleep 3
  if grep -q "The Trade $$:" "$L/who.txt" 2>/dev/null && room; then break; fi
  free; sleep 10
done
echo "card at $(date +%H:%M:%S)"; "$@"; echo "exit $? at $(date +%H:%M:%S)"
