// Which files does the film really load? In build_r1, after build.py:  node ../final_v1/used_assets.js . ../final_v1/assets_used.json c0 c1 c2 c3 c4 c5 c6
// Opens every scene like still.js does, moves through it and lists the files it asks for. copy_src.py (ELSEWHERE.txt) and to_drive.py (pictures from older films) read the list.
const fs = require("fs"), path = require("path");
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const [root, out, ...parts] = process.argv.slice(2), br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files"], protocolTimeout: 240000 }), used = {}, bad = [];
  for (const ch of parts) {
    const P = path.join(root, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1];
    for (const c of fs.readdirSync(path.join(P, "compositions")).filter((f) => f.endsWith(".html"))) {
      const id = c.slice(0, -5), body = fs.readFileSync(path.join(P, "compositions", c), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, ""), f = path.join(P, "_used_" + process.pid + ".html");
      fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden}</style><script>${vars}</script></head><body>${body}</body></html>`);
      const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080 }); pg.on("pageerror", (e) => bad.push(ch + "/" + id + ": " + String(e.message || e).slice(0, 200)));
      pg.on("request", (r) => { const u = decodeURIComponent(r.url()), i = u.indexOf("/assets/"); if (i > 0) (used[u.slice(i + 8).split(/[?#]/)[0]] = used[u.slice(i + 8).split(/[?#]/)[0]] || new Set()).add(ch + "/" + id); }); pg.on("requestfailed", (r) => bad.push(ch + "/" + id + " missing " + r.url().slice(-90)));
      await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 });
      await pg.evaluate((id) => { const [a, b] = window.EPH[id], tl = (window.__timelines || {})[id]; if (!tl) throw new Error("no timeline"); tl.pause(); for (let k = 0; k <= 24; k++) tl.time((b - a) * k / 24); }, id); await new Promise((r) => setTimeout(r, 60)); await pg.close(); fs.unlinkSync(f);
    }
  }
  await br.close(); const L = Object.keys(used).sort(); fs.writeFileSync(out, JSON.stringify(Object.fromEntries(L.map((k) => [k, [...used[k]].sort()])), null, 1)); console.log(L.length, "files used;", "problems:", bad.length, bad.slice(0, 6));
})().catch((e) => { console.error(e); process.exit(1); });
