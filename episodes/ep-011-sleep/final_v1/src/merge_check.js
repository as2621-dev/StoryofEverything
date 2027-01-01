/* Is a scene the same in the merged project (merge.py) as in its own part? Takes a small picture of both at three moments: node merge_check.js m1 c0 c1 c2; then merge_check.py compares them. */
const fs = require("fs"), path = require("path"), os = require("os"), B0 = __dirname;
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const [g, ...parts] = process.argv.slice(2), out = path.join(os.tmpdir(), "slp", "merge", g); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-color-profile=srgb"], protocolTimeout: 600000 });
  const shot = async (ch, id, tag) => {
    const P = path.join(B0, ch, "proj"), vars = fs.readFileSync(path.join(P, "index.html"), "utf8").match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1], f = path.join(P, "_cmp_" + process.pid + ".html");
    const body = fs.readFileSync(path.join(P, "compositions", id + ".html"), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, "");
    fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#E7DEC8}</style><script>${vars}</script></head><body>${body}</body></html>`);
    const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080, deviceScaleFactor: .25 }); await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 }); await pg.evaluate(() => document.fonts.ready.then(() => 1));
    for (const u of [.12, .5, .85]) {
      await pg.evaluate((id, u) => { const [A, B] = window.EPH[id], tl = window.__timelines[id]; tl.pause(); tl.time(Math.round(u * (B - A) * 30) / 30, false); }, id, u);
      await pg.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)))); await pg.evaluate(() => Promise.all([...document.images].map((i) => i.decode ? i.decode().catch(() => 0) : 0)));
      await pg.screenshot({ path: path.join(out, id + "_" + u + "_" + tag + ".png") });
    }
    await pg.close(); fs.unlinkSync(f);
  };
  for (const c of parts) for (const h of fs.readdirSync(path.join(B0, c, "proj/compositions")).filter((x) => x.endsWith(".html"))) { const id = h.slice(0, -5); await shot(c, id, "a"); await shot(g, id, "b"); }
  await br.close(); console.log("pictures in", out);
})().catch((e) => { console.error(e); process.exit(1); });
