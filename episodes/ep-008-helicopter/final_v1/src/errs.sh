#!/usr/bin/env bash
# bash errs.sh c3 [scene ...]: run each scene on its own in a hidden browser and list its script errors
cd "$(dirname "$0")"; P=$1; shift; E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; D=$P/proj; L=("$@"); [ ${#L[@]} -eq 0 ] && L=($(ls $D/compositions | sed 's/.html//'))
for s in "${L[@]}"; do
  { grep -m1 "window.EPW" $D/index.html; sed 's#</*template>##g' $D/compositions/$s.html; } > $D/_t_$s.html
  r=$(timeout 60 "$E" --headless=new --disable-gpu --allow-file-access-from-files --enable-logging=stderr --user-data-dir="C:/Users/ash/AppData/Local/Temp/edge-ep8" --virtual-time-budget=3000 --dump-dom "file:///E:/Youtube/Story%20of%20Everything/episodes/ep-008-helicopter/build_r1/$D/_t_$s.html" 2>&1 >/dev/null | grep "CONSOLE" | grep -v "chrome-extension" | cut -c1-420 | head -4); echo "$s: ${r:-ok}"; rm -f $D/_t_$s.html
done
