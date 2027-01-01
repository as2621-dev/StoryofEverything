// node check_lib.js a.js b.js: does each library file parse?
const fs = require("fs"); for (const f of process.argv.slice(2)) { try { new Function(fs.readFileSync(f, "utf8")); console.log(f, "ok"); } catch (e) { console.log(f, String(e)); } }
