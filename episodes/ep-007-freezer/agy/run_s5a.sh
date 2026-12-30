#!/usr/bin/env bash
# three web research jobs side by side (Gemini 4 Neon Medium through agy)
cd "$(dirname "$0")" || exit 1
for n in s5_evidence s5_facts_history s5_facts_physics; do
  ( agy -p "$(cat $n.md)" --model gemini-4-neon-medium --disable-slash-commands --sandbox > $n.out.md 2> $n.err; echo "$n exit $? $(wc -c < $n.out.md)" ) &
  sleep 3
done
wait
