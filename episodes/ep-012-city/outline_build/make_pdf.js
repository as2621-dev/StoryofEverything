// The outline as a PDF, one sheet per page, without the note boxes. Says when words are cut off at the bottom of a sheet.
// NODE_PATH="$(npm root -g)" node make_pdf.js <page.html> <out.pdf> [folder for a picture of every page and of the grain heaps]
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
const path = require("path");
const fs = require("fs");
(async () => {
  const [page, out, shots] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 }, colorScheme: "light", deviceScaleFactor: shots ? 1.5 : 1 });
  await p.goto(pathToFileURL(path.resolve(page)).href);
  await p.evaluate(() => document.fonts.ready);
  await p.emulateMedia({ media: "print", colorScheme: "light" });
  await p.waitForTimeout(600);
  const room = await p.evaluate(() => [...document.querySelectorAll(".sheet")].map(s => {
    const a = s.getBoundingClientRect(), low = Math.max(...[...s.querySelectorAll("*")].filter(e => e.offsetParent || e.closest("svg")).map(e => e.getBoundingClientRect().bottom));
    return [s.id, Math.round(a.bottom - low)];
  }));
  const font = await p.evaluate(() => document.fonts.check("800 20px Rubik"));
  const full = room.filter(r => r[1] < 14);
  console.log("free space below each sheet:", room.map(r => r.join(" ")).join(", "), "| Rubik loaded:", font);
  // The paper size must be given here as well: without it Chrome checks rules like min-width:900px against letter paper, the words slip below the picture and are cut off.
  await p.pdf({ path: out, width: "1440px", height: "1000px", preferCSSPageSize: true, printBackground: true });
  if (shots) {
    fs.mkdirSync(shots, { recursive: true });
    for (const [i, s] of (await p.$$(".sheet")).entries()) await s.screenshot({ path: `${shots}/page-${String(i + 1).padStart(2, "0")}.png` });
    await (await p.$(".loaf")).screenshot({ path: `${shots}/loaf.png` });
    // the grain heaps once more, narrow and with bigger words, for the Word file
    await p.addStyleTag({ content: "html,body,.sheet.tint{background:none!important}:root{--k:.6}.heaps{width:1140px;gap:8px;padding:4px}.heaps li{font-size:19px;min-width:134px}.heaps b{font-size:20px}.heaps p{height:8.4em}" });
    await (await p.$(".heaps")).screenshot({ path: `${shots}/heaps.png`, omitBackground: true });
  }
  await b.close();
  console.log(full.length ? "TOO FULL: " + full.map(r => r.join(" ")).join(", ") : "OK, nothing is cut off");
  process.exit(full.length ? 1 : 0);
})();
