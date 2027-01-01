// p9: the boys called it the bat; their names were Wilbur and Orville Wright
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-iowa-room", { w: 1980 }).at(960, 540); const lamp = V4.glow(G, "warm", 330), sh = [0, 1].map(() => H8.shade(G)), K = 0.7, X = 830, Y = 985, bu = V4.pic(G, "boys-up", { h: 962 * K, ax: 0.27, ay: 0.985, shadow: true }), ty = H8.toy(G, 250), t1 = W(9, "the bat"), t2 = W(9, "wilbur"), t3 = W(9, "orville");
const g1 = V4.tag(G, "the bat", { size: 70, color: C.red }), g2 = V4.tag(G, "Wilbur", { size: 58 }), g3 = V4.tag(G, "Orville", { size: 58 }), D = 0.41 * 679 * K;
sc.on((t) => {
  const c = track(t, [[A, [960, 480, 1.12]], [t2 - 0.4, [960, 480, 1.16], E.lin], [t2 + 0.3, [930, 560, 1.16], E.io2], [B, [930, 560, 1.2], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); lamp.at(1078, 625, 0.55 + 0.05 * Math.sin(t * 7), 1);
  const j = Math.abs(Math.sin((t - A) * 5.2)) * 24; bu.at(X, Y - j); sh[0].at(X, Y, 88, 0.2, 12); sh[1].at(X + D, Y, 82, 0.2, 11); const x = 1090 + 90 * Math.sin((t - A) * 0.9), y = 270 + 34 * Math.sin((t - A) * 1.7); ty.at(x, y, { r: 9 * Math.cos((t - A) * 0.9) }).paint((t - A) * 2.9, { v: 2.9, wind: 0.7 });
  const l = land(t, t1), a = land(t, t2), b = land(t, t3); g1.at(x + 235, y - 20, { s: l.s, o: l.o }); g2.at(X - 175, Y - 330, { s: a.s, o: a.o }); g3.at(X + D + 215, Y - 215, { s: b.s, o: b.o });
}, -1, B + 1);
sc.done();
