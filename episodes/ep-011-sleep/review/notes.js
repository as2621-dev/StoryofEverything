// Notes: one document per box in the artifact's db. This page writes note, files, status, sentAt and at; Claude answers in status and reply.
const COL = "{{COL}}", OFF = "Not saved here. Please paste your note in the chat.";
const boxes = [...document.querySelectorAll("textarea[data-id]")], docs = {}, timer = {}, touched = {}, queue = {};
const part = (b, name) => b.parentElement.querySelector("." + name), say = (b, text) => part(b, "said").textContent = text;
const use = async name => { try { return await window.claude.use(name); } catch { return null; } };
const statusOf = (note, files) => note || files?.length ? "open" : "empty";
let db = null, assets = null, comments, live = false, state = "waiting";
const tell = () => document.getElementById("how").textContent = state === "off" ? "Notes can’t be saved in this copy. Please write them in the chat." : state !== "ready" ? "Connecting to your notes…"
  : "Notes save automatically." + (live ? " Press “Send to Claude” under a note and I start on it." : comments === undefined ? "" : " When you are done, write “read my notes” in the chat.");

// Writes only the fields it is given, one write at a time per box, so a note, its files and Claude's answer never wipe each other.
function put(b, fields) {
  const id = b.dataset.id;
  return queue[id] = (queue[id] || Promise.resolve()).catch(() => {}).then(async () => {
    const f = fields(docs[id] || {}), ref = db.collection(COL).doc(id);
    if (!f) return;  // nothing new
    f.at = new Date().toISOString();
    await (docs[id] ? ref.update(f) : ref.set(f));
    docs[id] = { ...docs[id], ...f }; paint(b);
  });
}
async function save(b) {
  clearTimeout(timer[b.id]);
  if (state !== "ready") return say(b, state === "off" ? OFF : "Waiting to save…");
  const note = b.value.trim();
  say(b, "Saving…");
  try { await put(b, d => d.note === note ? null : { note, status: statusOf(note, d.files), sentAt: null }); } catch { return say(b, OFF); }
  if (b.value.trim() === note) { touched[b.id] = false; say(b, "Saved"); }  // else the timer of the newer text saves again
}
async function attach(b, list) {
  const bad = [];
  for (const f of list) {
    say(b, `Uploading ${f.name}…`);
    try {
      const a = await assets.upload(f);
      await put(b, d => ({ files: [...(d.files || []), { id: a.id, name: f.name, type: a.contentType }], status: "open", sentAt: null }));
    } catch (e) { bad.push(`${f.name} was not attached: ${e?.message || "unknown error"}`); }
  }
  say(b, bad.join(" ") || "Attached");
}
// A message to Claude holds 4 KB at most, and Hindi letters take 3 bytes each.
const short = s => { const u = new TextEncoder().encode(s); return u.length < 3500 ? s : new TextDecoder().decode(u.slice(0, 3400)).replace(/\uFFFD+$/, "") + "… (the whole note is saved)"; };
async function send(b) {
  const note = b.value.trim(), n = docs[b.dataset.id]?.files?.length || 0, button = part(b, "send");
  if (!note && !n) return say(b, "Write a note or attach a file first.");
  if (state !== "ready") return say(b, state === "off" ? OFF : "Waiting to save…");
  clearTimeout(timer[b.id]); button.disabled = true; say(b, "Sending…");
  let woke = false;
  try {
    await put(b, () => ({ note, status: "open", sentAt: new Date().toISOString() }));
    if (b.value.trim() === note) touched[b.id] = false;
    try {
      if (await comments.canSendToClaude() === "available") {
        await comments.sendToClaude({ anchor: await comments.anchorFor(b.parentElement), text: `${document.title}. ${b.labels[0].textContent}, saved in ${COL}/${b.dataset.id}${n ? `, files: ${n}` : ""}:\n${short(note)}` });
        woke = true;
      }
    } catch {}
    say(b, woke ? "Claude is starting on it." : "Saved. No Claude session is listening right now, so please write “read my notes” in the chat.");
  } catch { say(b, OFF); }
  button.disabled = false;
}
async function check() {  // the send buttons are there only while a Claude session can receive a note
  try { live = await comments.canSendToClaude() === "available"; } catch { live = false; }
  boxes.forEach(b => part(b, "send").hidden = !live); tell();
}
function paint(b) {  // the files of a box, and what Claude did with the note
  const d = docs[b.dataset.id] || {}, answer = part(b, "answer");
  const mark = d.status === "done" ? "Done." : d.status === "working" ? "Claude is working on it." : d.sentAt ? "Sent to Claude." : d.reply ? "Claude’s last answer:" : "";
  answer.hidden = !mark; answer.replaceChildren(Object.assign(document.createElement("b"), { textContent: mark }), d.reply ? " " + d.reply : "");
  part(b, "files").replaceChildren(...(d.files || []).map(f => {
    const li = document.createElement("li"), a = document.createElement("a"), x = document.createElement("button");
    a.href = "/_blob/" + encodeURIComponent(f.id); a.target = "_blank"; a.rel = "noopener";
    if (/^image\//.test(f.type)) a.append(Object.assign(new Image(), { src: a.href, alt: "" }));
    a.append(f.name); x.type = "button"; x.textContent = "Remove"; x.setAttribute("aria-label", "Remove " + f.name);
    x.addEventListener("click", () => put(b, d => { const files = d.files.filter(o => o.id !== f.id); return { files, status: statusOf(d.note, files), sentAt: null }; }).catch(() => say(b, "Not removed. Please try again.")));
    li.append(a, x); return li;
  }));
}
for (const b of boxes) {
  b.insertAdjacentHTML("afterend", '<p class="guess"></p><ul class="files"></ul><div class="acts"><button type="button" class="mic" hidden>Dictate</button><button type="button" class="add" hidden>Attach files</button><input type="file" class="pick" multiple hidden><button type="button" class="send" hidden>Send to Claude</button></div>');
  part(b, "said").insertAdjacentHTML("afterend", '<p class="answer" hidden></p>');
  const pick = part(b, "pick");
  b.addEventListener("input", () => { touched[b.id] = true; clearTimeout(timer[b.id]); timer[b.id] = setTimeout(() => save(b), 900); });
  b.addEventListener("blur", () => { if (touched[b.id]) save(b); });
  part(b, "send").addEventListener("click", () => send(b));
  part(b, "add").addEventListener("click", () => pick.click());
  pick.addEventListener("change", () => { attach(b, [...pick.files]); pick.value = ""; });
}
const reveal = name => boxes.forEach(b => part(b, name).hidden = false);
const off = () => { if (state === "ready") return; state = "off"; tell(); boxes.filter(b => touched[b.id]).forEach(b => say(b, OFF)); };
tell();
(async () => {
  db = await use("db");
  if (!db) return off();
  const t = setTimeout(off, 15000);
  db.collection(COL).onSnapshot(snap => {
    clearTimeout(t);
    const now = Object.fromEntries(snap.docs.map(d => [d.id, d.data()]));
    for (const b of boxes) {
      const d = now[b.dataset.id];
      if (!touched[b.id] && document.activeElement !== b) b.value = d?.note || "";
      if (d !== docs[b.dataset.id]) { docs[b.dataset.id] = d; paint(b); }
    }
    if (state !== "ready" && !snap.metadata?.fromCache) { state = "ready"; tell(); boxes.filter(b => touched[b.id]).forEach(save); }
  }, () => { clearTimeout(t); off(); });
  if (assets = await use("assets")) reveal("add");
  comments = await use("comments"); check();
  addEventListener("focus", check); document.addEventListener("visibilitychange", () => document.hidden || check());
})();
(async () => {  // Dictate: Claude's own speech to text, one box at a time
  const speech = await use("dictation"); let into = null, on = false;
  if (!speech) return;
  reveal("mic");
  speech.onPartial(({ text }) => { if (into) part(into, "guess").textContent = text; });
  speech.onFinal(({ text }) => {
    if (!into || !text.trim()) return;
    into.value += (into.value && !/\s$/.test(into.value) ? " " : "") + text.trim(); into.scrollTop = into.scrollHeight;
    into.dispatchEvent(new Event("input"));
  });
  speech.onState(({ state: s, reason }) => {
    on = s !== "idle";
    for (const b of boxes) { const m = part(b, "mic"); m.textContent = on && b === into ? "Stop" : "Dictate"; m.disabled = on && b !== into; }
    if (on || !into) return;
    const b = into; into = null; part(b, "guess").textContent = "";
    if (touched[b.id]) save(b);
    if (reason === "not_granted" || reason === "unavailable") { boxes.forEach(o => part(o, "mic").hidden = true); say(b, "The microphone can’t be used here. Please type your note."); }
  });
  for (const b of boxes) part(b, "mic").addEventListener("click", () => {
    if (on) return speech.stop().catch(() => {});
    into = b; speech.start().catch(() => { if (!on && !touched[b.id] && !part(b, "mic").hidden) say(b, "Dictation did not start. Please try again or type your note."); });
  });
})();
