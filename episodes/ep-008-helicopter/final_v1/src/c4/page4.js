// p43: the fourth question has its answer; the fifth is lit: almost no air
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t2 = W(43, "no air"), Q = H8.answered(4);
sc.on((t) => {
  const c = track(t, [[A, [330, -10, 1.3]], [t2 - 0.5, [330, -10, 1.31], E.lin], [t2 + 0.25, [330, 110, 1.34], E.io2], [B - 1.2, [330, 118, 1.38], E.out2]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] });
  Q[3].qm = 1 - seg(t, A + 0.02, A + 0.16); Q[3].ic = land(t, A + 0.08); Q[3].ok = seg(t, A + 0.2, A + 0.5); Q[4].hot = seg(t, t2 - 0.15, t2 + 0.3); pg.paint(t, { q: Q });
}, -1, B + 1);
sc.done();
