// When does what move? Every interval that a scene asks V4.seg for, per scene.   node segs.js c0 out.json
// (made from look.js) Fast look at scenes, with the error messages: the page of a part (cN/proj) put together by hand and shown by Chrome, no HyperFrames.   node look.js c0 1.5,4.2,... out.png [cols] [width] [full]
// The film itself is always rendered with HyperFrames (render_all.sh); this is only for looking.
const fs = require("fs"), path = require("path"), http = require("http"), os = require("os");
const [part, out] = process.argv.slice(2), P = path.join(__dirname, part, "proj");
const npx = path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), "AppData/Local"), "npm-cache/_npx"), pd = fs.readdirSync(npx).map((d) => path.join(npx, d, "node_modules/puppeteer-core")).find((d) => fs.existsSync(d)), pp = require(pd);
const MIME = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".json": "application/json", ".ttf": "font/ttf" };
const idx = fs.readFileSync(path.join(P, "index.html"), "utf8"), hosts = [...idx.matchAll(/<div\b[^>]*data-composition-src="([^"]+)"[^>]*>/g)].map((m) => { const g = (k) => (m[0].match(new RegExp(k + '="([^"]*)"')) || [])[1]; return { src: m[1], id: g("data-composition-id"), a: +g("data-start"), d: +g("data-duration"), z: +(g("data-track-index") || 1) }; });
const need = hosts, head = (idx.match(/<script>window\.EPW[\s\S]*?<\/script>/) || [""])[0]; let libs = null, css = "", divs = "", runs = "";
for (const h of need) { const c = fs.readFileSync(path.join(P, h.src), "utf8"); if (!libs) { libs = [...c.matchAll(/<script src="[^"]+"><\/script>/g)].map((m) => m[0]).join("\n"); css = [...c.matchAll(/<link[^>]*>|<style>[\s\S]*?<\/style>/g)].map((m) => m[0]).join("\n").replace(/#root/g, ".lkroot"); }
  divs += `<div class="lkroot" id="h-${h.id}" data-composition-id="${h.id}" data-width="1920" data-height="1080" style="position:absolute;inset:0;z-index:${h.z}"></div>\n`; runs += [...c.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => `<script>try {${m[1]}\n} catch (e) { console.error("SCENE ${h.id}: " + e.message + " | " + (e.stack || "").split(String.fromCharCode(10)).slice(1, 4).join(" < ")); }</script>`).join("\n") + "\n"; }
const page0 = `<!doctype html><html><head><meta charset="utf-8"><style>${fs.readFileSync(path.join(__dirname, "_look/fonts_local.css"), "utf8")}</style>${css}<style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}</style>${head}</head><body>${divs}${libs}<script>(function(){const s=V4.seg;window.__R=null;V4.seg=function(t,a,b,e){if(window.__R&&isFinite(a)&&isFinite(b))window.__R.add(a.toFixed(2)+" "+b.toFixed(2));return s(t,a,b,e);};})()</script>${runs}</body></html>`;
if (process.env.DUMP) fs.writeFileSync(process.env.DUMP, page0);
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split("?")[0]); if (u === "/") { r.writeHead(200, { "Content-Type": "text/html" }); return r.end(page0); } const f = path.join(P, u); if (!f.startsWith(P) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { "Content-Type": MIME[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); });
srv.listen(0, "127.0.0.1", async () => {
  const b = await pp.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: true, args: ["--no-sandbox", "--disable-gpu"] });
  try {
    const p = await b.newPage(); await p.setViewport({ width: 480, height: 270 }); p.on("pageerror", (e) => console.log("PAGE", e.message)); await p.goto(`http://127.0.0.1:${srv.address().port}/`, { waitUntil: "load", timeout: 120000 });
    const R = await p.evaluate((H) => { const o = {}; for (const h of H) { const tl = (window.__timelines || {})[h.id]; window.__R = new Set(); for (let t = 0; t < h.d - 0.02; t += 0.2) { tl.pause(); tl.totalTime(t, false); } o[h.id] = [...window.__R].map((s) => s.split(" ").map(Number)).sort((x, y) => x[0] - y[0] || x[1] - y[1]); } return o; }, hosts);
    fs.writeFileSync(out, JSON.stringify(R)); for (const h of hosts) console.log(h.id, h.a.toFixed(2), R[h.id].length);
  } finally { await b.close(); srv.close(); }
});
