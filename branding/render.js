// Renders the channel logo (800x800) and banner (2560x1440) from channel-art.html.
const path = require("path"), { pathToFileURL } = require("url");
const { execSync } = require("child_process");
const { chromium } = require(path.join(execSync("npm root -g").toString().trim(), "playwright"));
(async () => {
  const b = await chromium.launch({ channel: "chrome" });
  for (const [hash, w, h, out] of [["#logo", 800, 800, "soe-logo-800x800.png"], ["#banner", 2560, 1440, "soe-youtube-banner-2560x1440.png"]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on("pageerror", (e) => { console.error(hash, e.message); process.exitCode = 1; });
    await p.goto(pathToFileURL(path.join(__dirname, "channel-art.html")).href + hash);
    await p.waitForFunction("window.ready", null, { timeout: 60000 });
    await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(__dirname, out) });
  }
  await b.close();
})();
