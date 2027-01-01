/* Quick stills of single scenes in one Chrome (no HyperFrames): node still.js out.png cols width c0/nora@+1,+3.5 c1/hall@W(7,"gift")+.4,-1 ...
 * Times: +x seconds after the scene's start, -x before its end, or any expression with W(p,"words"), WE, A, B. Build the part first (build.py). */
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const NM = "C:/Users/ash/AppData/Local/npm-cache/_npx/8b21623199562a88/node_modules/", pp = require(NM + "puppeteer-core");
const EXE = "C:/Users/ash/.cache/hyperframes/chrome/chrome-headless-shell/win64-152.0.7977.30/chrome-headless-shell-win64/chrome-headless-shell.exe";
(async () => {
  const [out, cols, width, ...jobs] = process.argv.slice(2), dir = path.join(__dirname, "_still", String(process.pid)); fs.mkdirSync(dir, { recursive: true });
  const br = await pp.launch({ executablePath: EXE, headless: "shell", args: ["--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-color-profile=srgb"], protocolTimeout: 240000 }); let n = 0; const bad = [];
  for (const j of jobs) {
    const [w, ts] = [j.slice(0, j.indexOf("@")), j.slice(j.indexOf("@") + 1)], [ch, id] = w.split("/"), P = path.join(__dirname, ch, "proj"), ix = fs.readFileSync(path.join(P, "index.html"), "utf8"), vars = ix.match(/<script>(window\.EPW = [\s\S]*?)<\/script>/)[1];
    const body = fs.readFileSync(path.join(P, "compositions", id + ".html"), "utf8").replace(/^[\s\S]*?<template>/, "").replace(/<\/template>[\s\S]*$/, ""), f = path.join(P, "_still_" + process.pid + ".html");
    fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#E7DEC8}</style><script>${vars}</script></head><body>${body}</body></html>`);
    const pg = await br.newPage(); await pg.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 1 }); pg.on("pageerror", (e) => bad.push(id + ": " + (e.stack || e.message || e).toString().slice(0, 500))); pg.on("console", (m) => { if (m.type() === "error") bad.push(id + " console: " + m.text().slice(0, 300)); }); pg.on("requestfailed", (r) => bad.push(id + " missing: " + r.url().slice(-80)));
    await pg.goto("file:///" + f.split(path.sep).join("/"), { waitUntil: "load", timeout: 120000 }); await pg.evaluate(() => document.fonts.ready.then(() => 1));
    const list = []; let dep = 0, cur = "", str = false; for (const c of ts + ",") { if (c === '"') str = !str; if (!str && c === "(") dep++; if (!str && c === ")") dep--; if (c === "," && !dep && !str) { list.push(cur); cur = ""; } else cur += c; }
    for (const e of list) {
      const t = await pg.evaluate((id, e) => { const [A, B] = window.EPH[id], W = window.GPS && GPS.W, WE = window.GPS && GPS.WE; let v; if (/^[+][\d.]+$/.test(e)) v = A + parseFloat(e); else if (/^-[\d.]+$/.test(e)) v = B + parseFloat(e); else v = new Function("W", "WE", "A", "B", "return " + e)(W, WE, A, B); const tl = (window.__timelines || {})[id]; if (!tl) return "NO TIMELINE"; tl.pause(); tl.time(Math.max(0, v - A), false); return v; }, id, e);
      if (typeof t !== "number") { bad.push(id + ": " + t); continue; }
      await pg.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)))); await pg.evaluate(() => Promise.all([...document.images].map((i) => i.decode ? i.decode().catch(() => 0) : 0)));
      await pg.screenshot({ path: path.join(dir, String(++n).padStart(3, "0") + ".png") }); fs.appendFileSync(path.join(dir, "labels.txt"), id + " " + t.toFixed(2) + "\n");
    }
    await pg.close(); fs.unlinkSync(f);
  }
  await br.close(); if (n) execFileSync("uv", ["run", "--no-project", "--with", "pillow", "python", "-X", "utf8", path.join(__dirname, "join.py"), dir, out, cols, width], { stdio: "inherit" }); fs.rmSync(dir, { recursive: true, force: true }); for (const b of new Set(bad)) console.log("ERROR", b);
})().catch((e) => { console.error(e); process.exit(1); });
