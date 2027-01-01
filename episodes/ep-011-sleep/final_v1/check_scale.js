/* Which pictures are shown larger than they are (soft or with steps along the edge)? Looks at every scene of a part twice a second, no pictures taken.
 * Run in build_r1 after build.py:  node ../final_v1/check_scale.js [limit 1.2] c0 [c1 ...] */
const fs = require("fs"), path = require("path"), B0 = process.cwd();
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars"], protocolTimeout: 600000 }), LIM = +process.argv[2];
  for (const ch of process.argv.slice(3)) {
    const P = path.join(B0, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1];
    for (const h of fs.readdirSync(path.join(P, "compositions")).filter((x) => x.endsWith(".html"))) {
      const id = h.slice(0, -5), f = path.join(P, "_scale_" + process.pid + ".html"), body = fs.readFileSync(path.join(P, "compositions", h), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, "");
      fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}</style><script>${vars}</script></head><body>${body}</body></html>`);
      const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080 }); await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 });
      const r = await pg.evaluate(async (id, LIM) => {
        const tl = (window.__timelines || {})[id]; if (!tl) return ["NO TIMELINE"]; const [A, B] = window.EPH[id], nat = {}, im = [...document.querySelectorAll("image")].map((e) => [e, e.getAttribute("href") || e.getAttribute("xlink:href") || ""]);
        for (const [, u] of im) if (u && !nat[u]) { const i = new Image(); i.src = u; try { await i.decode(); } catch (e) { } nat[u] = i.naturalWidth || 1e9; }
        const op = (e) => { let o = 1; for (let n = e; n && n.nodeType === 1 && n.tagName !== "BODY"; n = n.parentNode) { const c = getComputedStyle(n); if (c.display === "none" || c.visibility === "hidden") return 0; o *= +c.opacity; if (o < .02) return 0; } return o; }, best = {}; tl.pause();
        for (let t = .1; t <= B - A; t += .5) { tl.time(t, false); for (const [e, u] of im) { if (!u || op(e) < .4) continue; const b = e.getBoundingClientRect(); if (b.right < 0 || b.bottom < 0 || b.left > 1920 || b.top > 1080) continue; const m = e.getScreenCTM(), k = Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)) * e.width.baseVal.value / nat[u]; if (!best[u] || best[u][0] < k) best[u] = [k, A + t, Math.round(k * nat[u])]; } }
        return Object.entries(best).filter((x) => x[1][0] > LIM).sort((a, b) => b[1][0] - a[1][0]).map(([u, v]) => v[0].toFixed(2) + " x  " + u.split("/").slice(-2).join("/") + "  (" + v[2] + " px wide at " + v[1].toFixed(1) + ", file " + nat[u] + ")");
      }, id, LIM);
      for (const x of r) console.log(ch + "/" + id + "  " + x); await pg.close(); fs.unlinkSync(f);
    }
    console.log(ch + " done");
  }
  await br.close();
})().catch((e) => { console.error(e); process.exit(1); });
