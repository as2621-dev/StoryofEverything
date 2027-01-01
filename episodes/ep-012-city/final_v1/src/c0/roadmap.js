// p3: "It took five simple things, and each one is a chapter." Five covered cards; each cover goes up on its word. The last frame is the first frame of every chapter opening (PANELS.card)
const sc = CITY.open(PART, { squares: true }), st = sc.st, tl = sc.tl, WORD = ["the baby", "the seed", "the list", "the brick", "and the bread"].map((x) => W(3, x) + (x === "and the bread" ? 0.18 : 0)), END = WE(3, "bread") + 0.7, G = S("g", null, st.top), D = PANELS.deck(st, G, { covers: true }), pg = PANELS.page(G), ttl = V4.words(G, [["Five", W(3, "five")], ["chapters", W(3, "chapter")]], { x: 960, y: 128, size: 112 });
sc.on((t) => {
  const on = WORD.map((w, i) => { const n = WORD[i + 1] || END; return seg(t, w - 0.1, w + 0.4, E.io2) - seg(t, n - 0.1, n + 0.4, E.io2); }), R = PANELS.rects(on.map((v) => 1 + 0.8 * v));
  R.forEach((r, i) => { const a = A + 0.04 + i * 0.09, dy = 960 * (1 - seg(t, a, a + 0.62, E.out3)); D.paint(t, i, { x: r.x, y: r.y + dy, w: r.w, h: r.h }, { lift: seg(t, WORD[i] - 0.1, WORD[i] + 0.36, E.io2), num: land(t, W(3, "five") + i * 0.08, 0.42) }); });
  pg.paint(R, { title: 0, name: WORD.map((w) => seg(t, w, w + 0.25)), red: on.map((v) => clamp(v * 1.6, 0, 1)) }); ttl.paint(t);
});
CITY.squares(sc, WORD.map((w) => sc.T(w)), sc.T(END));
sc.done();
