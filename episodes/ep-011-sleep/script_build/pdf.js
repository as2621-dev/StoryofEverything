// NODE_PATH="$(npm root -g)" node pdf.js <page.html> <out.pdf> <screenshot.png>   (paths with drive letters)
const { chromium } = require("playwright");
const [, , src, pdf, shot] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto("file:///" + src);
  await p.waitForTimeout(1500);
  await p.screenshot({ path: shot, fullPage: true });
  console.log("note boxes", await p.locator("textarea").count(), "overflow", await p.evaluate(() => document.documentElement.scrollWidth - innerWidth), errs);
  await p.addStyleTag({ content: "main,.sec{display:block!important} .sec>*{margin-bottom:.9rem!important} .top,.note{margin-bottom:1.2rem} .own,.toggle{display:none!important} .para,.pics,.cues{break-inside:avoid} .pics,h2.chapter,.sec-head{break-after:avoid} .pause{break-before:avoid} body{background:#fff}" });
  await p.pdf({ path: pdf, format: "A4", printBackground: true, margin: { top: "12mm", bottom: "12mm", left: "8mm", right: "8mm" } });
  await b.close();
})();
