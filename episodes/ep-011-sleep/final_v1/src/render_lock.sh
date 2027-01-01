#!/usr/bin/env bash
# Groups of parts, each group in one turn behind the render lock all film sessions use: bash render_lock.sh "c5" "c3 c1" ...
L=E:/Youtube/_render_lock; cd "$(dirname "$0")"
trap 'grep -q "The Sleep $$:" "$L/who.txt" 2>/dev/null && rm -f "$L/who.txt" && rmdir "$L"' EXIT
for g in "$@"; do
  until mkdir "$L" 2>/dev/null; do sleep 0.3; done
  echo "The Sleep $$: $g, $(date)" > "$L/who.txt"
  bash render_all.sh $g; rm -f "$L/who.txt"; rmdir "$L"; sleep 20      # 20 s for whoever is waiting
done
