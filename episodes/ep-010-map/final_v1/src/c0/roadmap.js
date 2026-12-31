// p5: "The story has five chapters." On its word each chapter opens in its triangle, and its name lands beside it; its square lands top right
const sc = COLD.open(PART, { squares: true, theme: "navy" }), st = sc.st, G = sc.world(-1, B + 1), WD = ["the shadow", "the orange", "the triangle", "the echo", "the blink"].map((x) => W(5, x)), END = WE(5, "the blink") + 0.9, OUT = B - 0.75; M.table(G); const cl = M.clay(G, { text: false }), ttl = V4.words(G, [["Five", W(5, "five")], ["chapters", W(5, "chapters")]], { x: 1530, y: 262, size: 92, fill: C.cream });
const row = PANELS.NAMES.map((s, i) => { const g = S("g", null, G), n = S("g", null, g); S("circle", { r: 35, fill: M.paper(G, M.COL[i]), stroke: "#FBF1DC", "stroke-width": 5 }, n); V4.txt(n, String(i + 1), { y: 15, size: 42, font: "mono", w: 700, fill: i === 0 ? "#4A3414" : "#FFF9EC" }); V4.txt(g, s, { x: 62, y: 21, size: 66, a: "start", fill: C.cream }); return g; });
sc.on((t) => {
  const a = seg(t, A, A + 0.9, E.io2), bk = 0; cl.at(mix(960, 610, a), mix(575, 560, a), { s: mix(1.02, 0.9, a) }).all(t, 0, { each: (i) => { const on = seg(t, WD[i] - 0.08, WD[i] + 0.42), nx = WD[i + 1] || END, out = seg(t, OUT - 0.1 + i * 0.05, OUT + 0.3 + i * 0.05, E.in2); return { fill: Math.max(0.0, on * (1 - out)), glow: on * (1 - seg(t, nx - 0.1, nx + 0.3)), q: 1 - on > 0.5 ? 1 - on : 0 }; } }); ttl.paint(t);
  row.forEach((g, i) => { const l = seg(t, WD[i] - 0.05, WD[i] + 0.35, E.out3); V4.xf(g, mix(1500, 1262, l), 382 + i * 116, { o: l }); });
});
COLD.squares(sc, WD.map((x) => sc.T(x)), sc.T(END));
sc.done();
