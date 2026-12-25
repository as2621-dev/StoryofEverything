#!/bin/sh
# assembles compositions/<scene>.html from src/_head.txt + src/<scene>.js
cd "$(dirname "$0")/.."
for f in src/c1-*.js; do
  n=$(basename "$f" .js)
  { sed "s/SCENE/$n/" src/_head.txt; cat "$f"; printf '  </script>\n</template>\n'; } > "compositions/$n.html"
done
