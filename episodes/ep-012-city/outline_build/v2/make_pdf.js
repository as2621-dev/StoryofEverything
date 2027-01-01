// One long PDF page of the outline, without the note boxes. NODE_PATH="$(npm root -g)" node make_pdf.js <page.html> <out.pdf>
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
const path = require("path");
(async () => {
  const [page, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.emulateMedia({ media: "screen", colorScheme: "light" });
  await p.goto(pathToFileURL(path.resolve(page)).href);
  await p.waitForTimeout(900);
  await p.addStyleTag({ content: ".own,.web{display:none!important}" });
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  const left = await p.evaluate(() => [...document.querySelectorAll(".own,.web,textarea")].filter(e => e.offsetParent).length);
  await p.pdf({ path: out, width: "1280px", height: h + 2 + "px", printBackground: true });
  console.log("height", h, "note boxes still showing:", left);
  await b.close();
})();
