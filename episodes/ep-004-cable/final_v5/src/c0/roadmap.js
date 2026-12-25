// c0 "roadmap" (paragraph 4, chapter 65.2-77.05): "The story has five chapters." Five covered cards on one page; each cover goes up
// on its word and shows that chapter's picture, alive. The last frame is the first frame of every chapter opening (PANELS.card).
const { C, E, S, f2, seg, clamp, land } = V4;
const T0 = 65.2, LEN = 11.85, sc = V4.scene("roadmap", LEN, { t0: T0, date: "" }), st = sc.st, tl = sc.tl;
V4.wipe(sc);
const WORD = [68.7, 69.8, 71.2, 72.5, 74.1], END = 75.3, G = S("g", null, st.top), D = PANELS.deck(st, G, { covers: true }), pg = PANELS.page(G);
const ttl = V4.words(G, [["Five", 66.86], ["chapters", 67.2]], { x: 960, y: 128, size: 112 });
sc.on((t) => {
  const on = WORD.map((w, i) => { const n = WORD[i + 1] || END; return seg(t, w - 0.1, w + 0.4, E.io2) - seg(t, n - 0.1, n + 0.4, E.io2); });
  const R = PANELS.rects(on.map((v) => 1 + 0.8 * v));
  R.forEach((r, i) => { const a = 65.24 + i * 0.09, dy = 960 * (1 - seg(t, a, a + 0.62, E.out3)); D.paint(t, i, { x: r.x, y: r.y + dy, w: r.w, h: r.h }, { lift: seg(t, WORD[i] - 0.1, WORD[i] + 0.36, E.io2), num: land(t, 66.86 + i * 0.08, 0.42) }); });
  pg.paint(R, { title: 0, name: WORD.map((w) => seg(t, w, w + 0.25)), red: on.map((v) => clamp(v * 1.6, 0, 1)) }); ttl.paint(t);
});
WORD.forEach((w, i) => Kit.setReason(tl, w - T0, i, st)); st.reasons.set(tl, END - T0, null);
sc.done();
