#!/usr/bin/env bash
# One job on the shared graphics card: bash gpu3.sh NEED_MB "what" command args...   As gpu.sh, but it looks every second (use it when the job has waited long)
# and it waits with the lock in hand until the last job's memory is free.
L=E:/Youtube/_gpu_lock; N=$1; W="The Trade $$: $2"; shift 2
room() { [ "$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | tr -d '\r ')" -ge "$N" ]; }
free() { grep -q "The Trade $$:" "$L/who.txt" 2>/dev/null && rm -f "$L/who.txt" && rmdir "$L"; }
trap free EXIT
while :; do
  until mkdir "$L" 2>/dev/null; do sleep 0.8; done
  echo "$W, $(date)" > "$L/who.txt"; sleep 2
  if grep -q "The Trade $$:" "$L/who.txt" 2>/dev/null; then for i in $(seq 1 20); do room && break 2; sleep 2; done; fi
  free; sleep 10
done
echo "card at $(date +%H:%M:%S)"; "$@"; echo "exit $? at $(date +%H:%M:%S)"
