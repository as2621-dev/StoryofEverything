// NODE_PATH="$(npm root -g)" node tools/outline/look.js <outline.html> <folder for the screenshots>
// Opens an outline page wide, dark, beside a chat and on two phones. Prints what is wrong (every list should be empty,
// "over" 0) and saves one full screenshot per size. Then look at the screenshots yourself.
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
const fs = require("fs");
(async () => {
  const [, , file, out] = process.argv;
  fs.mkdirSync(out, { recursive: true });
  const url = pathToFileURL(file).href;
  const b = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch());
  for (const [name, w, h, scheme] of [["wide", 1280, 900, "light"], ["dark", 1280, 900, "dark"], ["phone", 390, 844, "light"], ["pane", 720, 900, "light"], ["small", 360, 780, "dark"]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, colorScheme: scheme });
    const errs = []; p.on("pageerror", e => errs.push(e.message)); p.on("console", m => { if (m.type() === "error") errs.push(m.text()); });
    await p.goto(url); await p.waitForTimeout(900);
    const r = await p.evaluate(() => {
      const lum = c => { const [r, g, b] = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
      const rgb = s => (s.match(/[\d.]+/g) || []).map(Number);
      const bgOf = e => { for (; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c.length === 3 || c[3] > .99) return c.slice(0, 3); } return [255, 255, 255]; };
      const low = [], tiny = [];
      for (const e of document.querySelectorAll("h1,h2,h3,h4,p,li,a,b,strong,em,span,dt,dd,button,label,figcaption,textarea,summary,small")) {
        if (!e.innerText?.trim() && e.tagName !== "TEXTAREA") continue;
        if (e.closest("svg")) continue;
        const cs = getComputedStyle(e), f = lum(rgb(cs.color).slice(0, 3)), g = lum(bgOf(e)), c = (Math.max(f, g) + .05) / (Math.min(f, g) + .05);
        if (c < 4.5) low.push(c.toFixed(1) + " " + e.tagName + " " + (e.innerText || "box").slice(0, 40));
        if (parseFloat(cs.fontSize) < 13) tiny.push(cs.fontSize + " " + (e.innerText || "box").slice(0, 40));
      }
      const texts = [...document.querySelectorAll("svg text")];
      const svgSmall = texts.map(t => { const s = t.ownerSVGElement, k = s.getBoundingClientRect().width / s.viewBox.baseVal.width; return [parseFloat(getComputedStyle(t).fontSize) * k, t.textContent, s.parentElement.className]; }).filter(x => x[0] < 13).map(x => x[0].toFixed(1) + " " + x[1] + " in " + x[2]);
      const clipped = texts.filter(t => { const s = t.ownerSVGElement.getBoundingClientRect(), a = t.getBoundingClientRect(); return a.left < s.left - .5 || a.right > s.right + .5 || a.top < s.top - .5 || a.bottom > s.bottom + .5; }).map(t => t.textContent);
      return {
        over: document.documentElement.scrollWidth - innerWidth, height: document.documentElement.scrollHeight, low, tiny, svgSmall, clipped,
        wide: [...document.querySelectorAll("body *")].filter(e => !e.closest("svg") && (() => { const x = e.getBoundingClientRect(); return x.width && (x.right > innerWidth + 1 || x.left < -1); })()).slice(0, 5).map(e => e.tagName + "." + e.className),
        sameIdTwice: [...document.querySelectorAll("[id]")].map(e => e.id).filter((x, i, a) => a.indexOf(x) !== i),
        boxes: [...document.querySelectorAll("textarea[data-id]")].map(t => t.dataset.id + ":" + Math.round(t.getBoundingClientRect().width) + "x" + Math.round(t.getBoundingClientRect().height)).join(" "),
        boxesWithoutLabel: [...document.querySelectorAll("textarea")].filter(t => !document.querySelector(`label[for="${t.id}"]`) && !t.closest("label")).map(t => t.dataset.id),
        drawingsWithoutWords: [...document.querySelectorAll("svg")].filter(s => !s.closest("[aria-hidden=true]") && !(s.getAttribute("aria-label") || s.querySelector("title"))).length,
        deadLinks: [...document.querySelectorAll('a[href^="#"]')].filter(a => !document.querySelector(a.getAttribute("href"))).map(a => a.href),
        leftovers: (document.body.innerText.match(/undefined|NaN|\[object|\{\{/g) || []).length, title: document.title
      };
    });
    console.log("\n" + name, JSON.stringify(r, null, 1), "errors:", errs);
    await p.screenshot({ path: `${out}/${name}.png`, fullPage: true });
    await p.close();
  }
  await b.close();
})();
