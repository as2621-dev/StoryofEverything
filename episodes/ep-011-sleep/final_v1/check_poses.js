/* Two drawings of the same person that are half visible at the same time look like a ghost. This steps through every scene of a part (30 times a second, no pictures taken)
 * and lists every moment when two drawings from s/ lie over each other and both are half visible, and every change from one drawing to another in one step.
 * Run in build_r1 after build.py:  node ../final_v1/check_poses.js c0 [c1 ...] */
const fs = require("fs"), path = require("path"), B0 = process.cwd();
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars"], protocolTimeout: 600000 });
  for (const ch of process.argv.slice(2)) {
    const P = path.join(B0, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1];
    for (const h of fs.readdirSync(path.join(P, "compositions")).filter((x) => x.endsWith(".html"))) {
      const id = h.slice(0, -5), f = path.join(P, "_pose_" + process.pid + ".html"), body = fs.readFileSync(path.join(P, "compositions", h), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, "");
      if (!body.includes("s/")) continue;
      fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}</style><script>${vars}</script></head><body>${body}</body></html>`);
      const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080 }); await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 });
      const r = await pg.evaluate((id) => {
        const tl = (window.__timelines || {})[id]; if (!tl) return ["NO TIMELINE"]; const [A, B] = window.EPH[id], im = [...document.querySelectorAll("image")].map((e) => [e, (e.getAttribute("href") || e.getAttribute("xlink:href") || "").match(/\/s\/([^/]+)\.webp/)]).filter((x) => x[1]).map((x) => [x[0], x[1][1]]);
        const op = (e) => { let o = 1; for (let n = e; n && n.nodeType === 1 && n.tagName !== "BODY"; n = n.parentNode) { const c = getComputedStyle(n); if (c.display === "none" || c.visibility === "hidden") return 0; o *= +c.opacity; if (o < .02) return 0; } return o; };
        const out = [], run = {}; let last = null; tl.pause();
        for (let k = 0; k <= (B - A) * 30; k++) {
          const t = k / 30; tl.time(t, false); const now = im.map(([e, n]) => { const o = op(e); return { n, o, b: o ? e.getBoundingClientRect() : null }; });
          const half = now.filter((x) => x.o > .06 && x.o < .94), pairs = []; for (let i = 0; i < half.length; i++) for (let j = i + 1; j < half.length; j++) { const a = half[i].b, b = half[j].b, w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (half[i].n !== half[j].n && w > .3 * Math.min(a.width, b.width) && h > .3 * Math.min(a.height, b.height)) pairs.push(half[i].n + " + " + half[j].n); }
          for (const p of pairs) { (run[p] = run[p] || []).push(A + t); }
          if (last) { const gone = now.filter((x, i) => x.o < .06 && last[i].o > .94), come = now.filter((x, i) => x.o > .94 && last[i].o < .06); if (gone.length && come.length && gone.length < 4) out.push("step " + (A + t).toFixed(2) + "  " + gone.map((x) => x.n) + " -> " + come.map((x) => x.n)); }
          last = now;
        }
        for (const p in run) out.push("HALF " + run[p][0].toFixed(2) + " - " + run[p][run[p].length - 1].toFixed(2) + " (" + run[p].length + " frames)  " + p);
        return out;
      }, id);
      for (const x of r) console.log(ch + "/" + id + "  " + x); await pg.close(); fs.unlinkSync(f);
    }
    console.log(ch + " done");
  }
  await br.close();
})().catch((e) => { console.error(e); process.exit(1); });
