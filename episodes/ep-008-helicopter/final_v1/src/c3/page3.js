// p34: the third question has its answer; the fourth is lit: where people can't go
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(34, "what about"), t2 = W(34, "too dangerous"), Q = H8.answered(3);
sc.on((t) => {
  const c = track(t, [[A, [-330, 100, 1.34]], [t1 + 0.35, [-330, 100, 1.36], E.lin], [t2 - 0.1, [330, -40, 1.3], E.io2], [B - 1.2, [330, -30, 1.35], E.out2]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] });
  Q[2].qm = 1 - seg(t, A + 0.1, A + 0.3); Q[2].ic = land(t, A + 0.2); Q[2].ok = seg(t, A + 0.35, A + 0.75); Q[3].hot = seg(t, t2 - 0.35, t2 + 0.15); pg.paint(t, { q: Q });
}, -1, B + 1);
sc.done();
