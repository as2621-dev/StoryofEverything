#!/usr/bin/env bash
# One job on the shared graphics card, behind the lock all film sessions use: bash gpu.sh "what" command args...   (the model: ep-009-trade/build_r1/gpu.sh)
L=E:/Youtube/_gpu_lock; W="The Sleep $$: $1"; shift
until mkdir "$L" 2>/dev/null; do sleep 2; done
echo "$W, $(date)" > "$L/who.txt"; trap 'grep -q "The Sleep $$:" "$L/who.txt" 2>/dev/null && rm -f "$L/who.txt" && rmdir "$L"' EXIT
echo "card at $(date +%T)"; "$@"; r=$?; echo "card free at $(date +%T)"; exit $r
