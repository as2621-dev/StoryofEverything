#!/usr/bin/env bash
# Waits for the agy quota to reset (02:19:46 UTC), then runs both research prompts side by side. Temp files go to E: because C: is full.
cd "$(dirname "$0")" || exit 1
while [ "$(date -u +%s)" -lt "$(date -u -d '2026-12-28 02:20:10' +%s)" ]; do sleep 5; done
mkdir -p /e/Youtube/_tmp_ep007/tmp; export TMP='E:\Youtube\_tmp_ep007\tmp' TEMP='E:\Youtube\_tmp_ep007\tmp'
for n in 1 2; do
  ( agy -p "$(cat research_$n.md)" --model gemini-4-neon-medium --disable-slash-commands --sandbox > research_$n.out.md 2> research_$n.err; echo "research_$n exit $?" ) &
done
wait
wc -c research_*.out.md
