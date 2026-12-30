// NODE_PATH="$(npm root -g)" node tools/outline/notes.js <outline.html> <collection, for example outline-v1>
// Types a note into every box of an outline page against a stand-in database, opens the page again and looks for the
// notes. Ends with OK or with what went wrong. It also proves that the page uses this collection and no other.
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
(async () => {
  const [, , file, collection] = process.argv, url = pathToFileURL(file).href, wrong = [];
  const b = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch());
  const store = {};
  const open = async (delay = 300) => {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
    p.on("pageerror", e => wrong.push("page error: " + e.message));
    await p.exposeFunction("hostSet", (id, data) => { store[id] = data; });
    await p.addInitScript(([saved, delay, collection]) => {
      const subs = [], docs = saved, snap = () => ({ metadata: { fromCache: false }, docs: Object.entries(docs).map(([id, d]) => ({ id, data: () => Object.freeze({ ...d }) })) });
      const check = name => { if (name !== collection) throw Error("the page uses the collection " + name); };
      const coll = name => ({ doc: id => ({ set: async d => { check(name); await new Promise(r => setTimeout(r, 200)); docs[id] = d; await window.hostSet(id, d); subs.forEach(f => f(snap())); } }), onSnapshot: f => { check(name); subs.push(f); setTimeout(() => f(snap()), delay); } });
      window.claude = { use: async n => n === "db" ? { collection: coll } : null };
    }, [store, delay, collection]);
    await p.goto(url);
    return p;
  };
  const box = id => `textarea[data-id="${id}"]`;
  const said = (p, id) => p.evaluate(q => document.querySelector(q).parentElement.querySelector(".said").textContent, box(id));
  // 1. a note typed before the database has answered is kept, and saved once it answers
  let p = await open(2500);
  const ids = await p.evaluate(() => [...document.querySelectorAll("textarea[data-id]")].map(t => t.dataset.id));
  console.log("boxes:", ids.join(" "));
  await p.fill(box(ids[0]), "typed at once"); await p.waitForTimeout(3800);
  if (await said(p, ids[0]) !== "Saved") wrong.push("a note typed at once was not saved: " + await said(p, ids[0]));
  // 2. every box saves its own note, and typing on during a save is not lost
  for (const id of ids) { await p.locator(box(id)).click(); await p.keyboard.press("Control+A"); await p.keyboard.type("note on " + id, { delay: 15 }); }
  await p.waitForTimeout(950); await p.keyboard.type(" and more", { delay: 40 }); await p.waitForTimeout(2500);
  await p.close();
  // 3. opened again, the notes are there
  p = await open(); await p.waitForTimeout(900);
  for (const id of ids) {
    const want = "note on " + id + (id === ids.at(-1) ? " and more" : ""), got = await p.inputValue(box(id));
    if (got !== want || store[id]?.note !== want) wrong.push(`${id}: wanted "${want}", the page shows "${got}", saved is "${store[id]?.note}"`);
  }
  await p.close();
  // 4. without a database the page says so and does not lose the note silently
  p = await b.newPage({ viewport: { width: 1280, height: 900 } }); await p.goto(url); await p.fill(box(ids[0]), "test"); await p.waitForTimeout(1500);
  const off = await said(p, ids[0]);
  if (!/not saved/i.test(off)) wrong.push("without a database the page says: " + off);
  await b.close();
  console.log(wrong.length ? "WRONG\n" + wrong.join("\n") : `OK: ${ids.length} boxes save in ${collection} and come back`);
  process.exit(wrong.length ? 1 : 0);
})();
