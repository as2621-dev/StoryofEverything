/* HyperFrames draws with several workers, each sees only every sixth frame. A scene that remembers something from the frame before then flickers (blink scan of ep-007).
 * This finds such scenes before the render: the same moment is reached once from far away and once frame by frame; the picture (all attributes) must be the same.
 * Run in build_r1 after build.py:  node ../final_v1/check_state.js c0 [c1 ...] */
const fs = require("fs"), path = require("path"), B0 = process.cwd();
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars"], protocolTimeout: 600000 });
  for (const ch of process.argv.slice(2)) {
    const P = path.join(B0, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1]; let n = 0, bad = 0;
    for (const h of fs.readdirSync(path.join(P, "compositions")).filter((x) => x.endsWith(".html"))) {
      const id = h.slice(0, -5), f = path.join(P, "_state_" + process.pid + ".html"), body = fs.readFileSync(path.join(P, "compositions", h), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, "");
      fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}</style><script>${vars}</script></head><body>${body}</body></html>`);
      const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080 }); await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 });
      const r = await pg.evaluate((id) => {
        const tl = (window.__timelines || {})[id]; if (!tl) return ["NO TIMELINE"]; const [A, B] = window.EPH[id], D = B - A, out = []; tl.pause(); let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
        // what is hidden does not count (an element with display none keeps its old numbers)
        const snap = () => { const m = [], go = (e) => { if (e.getAttribute("display") === "none" || (e.style && e.style.display === "none") || e.getAttribute("opacity") === "0") { m.push("hidden"); return; } let s = e.tagName; for (const a of e.attributes) if (a.name !== "id" && a.name !== "class") s += "|" + a.name + "=" + a.value; if (!e.children.length) s += "|" + e.textContent; m.push(s); for (const c of e.children) go(c); }; for (const c of document.body.children) if (c.tagName !== "SCRIPT" && c.tagName !== "STYLE") go(c); return m; };
        for (let k = 0; k < 40; k++) {
          const t = Math.round((.03 + .94 * (k + rnd()) / 40) * D * 30) / 30; tl.time(rnd() * D, false); tl.time(t, false); const a = snap(); for (let j = 8; j > 0; j--) tl.time(Math.max(0, t - j / 30), false); tl.time(t, false); const b = snap();
          let d = a.length !== b.length ? ["another number of elements " + a.length + " / " + b.length] : a.map((x, i) => x === b[i] ? null : x.slice(0, 90) + "  <>  " + b[i].slice(0, 90)).filter(Boolean); if (d.length) { out.push("t " + (A + t).toFixed(2) + ": " + d.length + " differ, e.g. " + d[0]); if (out.length > 2) break; }
        } return out;
      }, id);
      n++; if (r.length) { bad++; for (const x of r) console.log(ch + "/" + id + "  " + x); } await pg.close(); fs.unlinkSync(f);
    }
    console.log(ch, n, "scenes,", bad, "depend on the frame before");
  }
  await br.close();
})().catch((e) => { console.error(e); process.exit(1); });
