// p7: the first question. Leonardo never built his big screw
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(7, "can it fly"), t2 = W(7, "leonardo never"), t3 = W(7, "never built"), Q = H8.answered(0), tg = V4.tag(pg.g, "never built", { size: 92, color: C.red });
sc.on((t) => {
  const c = track(t, [[A, [-250, -110, 1.22]], [t2 - 0.25, [-250, -110, 1.27], E.lin], [t2 + 0.7, [0, 4, 1.05], E.io2], [B, [0, 4, 1.07], E.lin]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] }); Q[0].hot = win(t, t1 - 0.2, t2 - 0.1, 0.2, 0.4); pg.paint(t, { q: Q });
  const l = land(t, t3); tg.at(-28, 40, { s: l.s, o: l.o, r: -7 });
}, -1, B + 1);
sc.done();
