// Compiles script_build/doc/*.jsx and writes one page with all sketches, 672 px wide like the document's column.
// node episodes/ep-010-map/script_build/doc_preview.js <esbuild folder> <out.html>
const fs = require("fs"), path = require("path");
const esbuild = require(process.argv[2]);
const NAMES = { strokeWidth: "stroke-width", strokeLinecap: "stroke-linecap", strokeLinejoin: "stroke-linejoin", strokeDasharray: "stroke-dasharray", textAnchor: "text-anchor", fontSize: "font-size", fontWeight: "font-weight", clipPath: "clip-path" };
const h = (tag, props, ...kids) => `<${tag}${Object.entries(props || {}).map(([k, v]) => ` ${tag === "clipPath" ? k : NAMES[k] || k}="${v}"`).join("")}>${kids.flat(9).filter(k => k !== undefined && k !== null && k !== false).join("")}</${tag}>`;
const dir = path.join(__dirname, "doc");
let html = "<!doctype html><meta charset=utf-8><style>body{margin:24px;width:672px;background:#fff;font-family:sans-serif}svg{display:block;width:100%;margin:0 0 24px}</style>";
for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".jsx")).sort()) {
  const js = esbuild.transformSync(fs.readFileSync(path.join(dir, f), "utf8"), { loader: "jsx", jsxFactory: "h", format: "cjs" }).code;
  const m = { exports: {} };
  new Function("module", "exports", "h", js)(m, m.exports, h);
  html += `<p>${f}</p>` + m.exports.default();
}
fs.writeFileSync(process.argv[3], html);
console.log("written", process.argv[3]);
