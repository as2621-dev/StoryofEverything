// node check_syntax.js scene.html ...: a scene with a syntax error renders as an empty page without a word, so the builder asks here first
const fs = require("fs"); let bad = 0;
for (const f of process.argv.slice(2)) { const h = fs.readFileSync(f, "utf8"), a = h.lastIndexOf("<script>") + 8, b = h.indexOf("</script>", a); try { new Function(h.slice(a, b)); } catch (e) { console.log(f.split("/").pop(), String(e)); bad = 1; } }
process.exit(bad);
