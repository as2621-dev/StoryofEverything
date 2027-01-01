# One picture at a time, and before each one a look at the agy week: below 25% it stops (owner's rule).
# bash one_by_one.sh uruk village ...
cd "$(dirname "$0")/../agy" || exit 1
for n in "$@"; do
  week=$(MSYS_NO_PATHCONV=1 agy -p "/usage" < /dev/null 2>/dev/null | grep -a "Gemini Models" | grep -a "Weekly" | grep -oE "[0-9]+%" | tr -d '%')
  echo "$(date +%H:%M) week left: ${week:-unknown}, next: $n"
  if [ -z "$week" ] || [ "$week" -lt 25 ]; then echo "STOPPED before $n"; exit 3; fi
  python ../art/gen.py "$n"
done
echo "all done"
