// p12: the first question has its answer. The second one: big enough for a person?
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(12, "a toy could"), t2 = WE(12, "could fly"), t3 = W(12, "but could"), Q = H8.answered(0);
sc.on((t) => {
  const c = track(t, [[A, [-330, -190, 1.34]], [t2 + 0.3, [-330, -190, 1.38], E.lin], [t3 + 0.6, [-330, -40, 1.34], E.io2], [B - 1.2, [-330, -30, 1.38], E.out2]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] });
  Q[0].qm = 1 - seg(t, t1 - 0.1, t1 + 0.1); Q[0].ic = land(t, t1); Q[0].ok = seg(t, t2 - 0.1, t2 + 0.35); Q[1].hot = seg(t, t3 - 0.1, t3 + 0.35); pg.paint(t, { q: Q });
}, -1, B + 1);
sc.done();
