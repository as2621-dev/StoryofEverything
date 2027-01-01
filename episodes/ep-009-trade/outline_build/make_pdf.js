// Page to PDF, without the note boxes: export NODE_PATH="$(npm root -g)"; node make_pdf.js ../outline.html "C:/.../The Trade outline 2.pdf"
const { chromium } = require("playwright"); const { pathToFileURL } = require("url");
(async () => { const b = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch()); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.goto(pathToFileURL(process.argv[2]).href); await p.waitForTimeout(1500);
  await p.addStyleTag({ content: ".own{display:none!important}figure,.steps li,.spares>div,.proofs>div,.cols>div,.side>div,.card{break-inside:avoid}h2,h3{break-after:avoid}#proofs,body>section{break-before:page}" });
  await p.emulateMedia({ media: "screen" });
  await p.pdf({ path: process.argv[3], width: "1280px", height: "1660px", printBackground: true }); await b.close(); })();
