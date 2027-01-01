/* Does something shake? Steps through every scene of a part frame by frame (no pictures taken) and lists every drawing or group that turns back again and again within a few frames by more than <px> pixels
 * (Nora's hand did, 30 times a second, while she shaded the whale).   Run in build_r1 after build.py:  node ../final_v1/check_shake.js [px 14] c0 [c1 ...] */
const fs = require("fs"), path = require("path"), B0 = process.cwd();
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars"], protocolTimeout: 900000 }), PX = +process.argv[2];
  for (const ch of process.argv.slice(3)) {
    const P = path.join(B0, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1];
    for (const h of fs.readdirSync(path.join(P, "compositions")).filter((x) => x.endsWith(".html"))) {
      const id = h.slice(0, -5), f = path.join(P, "_shake_" + process.pid + ".html"), body = fs.readFileSync(path.join(P, "compositions", h), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, "");
      fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}</style><script>${vars}</script></head><body>${body}</body></html>`);
      const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080 }); await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 });
      const r = await pg.evaluate((id, PX) => {
        const tl = (window.__timelines || {})[id]; if (!tl) return ["NO TIMELINE"]; const [A, B] = window.EPH[id], E = [...document.querySelectorAll("svg g[transform], svg image, svg path[transform], svg circle, svg text")].filter((e) => !e.closest("defs")).slice(0, 1500), H = E.map(() => []), N = Math.floor((B - A) * 30), out = []; tl.pause();
        for (let k = 0; k <= N; k++) { tl.time(k / 30, false); E.forEach((e, i) => { const m = e.getScreenCTM && e.getScreenCTM(); let x = null; if (m) { const cx = e.tagName === "circle" ? e.cx.baseVal.value : 0, cy = e.tagName === "circle" ? e.cy.baseVal.value : 0; x = [m.a * cx + m.c * cy + m.e, m.b * cx + m.d * cy + m.f]; } H[i].push(x && e.getAttribute("display") !== "none" ? x : null); }); }
        E.forEach((e, i) => { const T = []; for (let k = 1; k < N; k++) { const a = H[i][k - 1], b = H[i][k], c = H[i][k + 1]; if (!a || !b || !c) continue; const u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - b[0], c[1] - b[1]]; if (Math.hypot(...u) > PX && Math.hypot(...v) > PX && u[0] * v[0] + u[1] * v[1] < 0 && b[0] > -200 && b[0] < 2120 && b[1] > -200 && b[1] < 1280) T.push(A + k / 30); }
          for (let k = 0; k + 3 < T.length; k++) if (T[k + 3] - T[k] < 1) { const im = e.tagName === "image" ? e : e.querySelector("image"); out.push(T[k].toFixed(2) + " s  " + e.tagName + " " + ((im && (im.getAttribute("href") || "").split("/").pop()) || (e.textContent || "").slice(0, 20)) + "  " + T.length + " turns"); break; } });
        return [...new Set(out)].slice(0, 6);
      }, id, PX);
      for (const x of r) console.log(ch + "/" + id + "  " + x); await pg.close(); fs.unlinkSync(f);
    }
    console.log(ch + " done");
  }
  await br.close();
})().catch((e) => { console.error(e); process.exit(1); });
