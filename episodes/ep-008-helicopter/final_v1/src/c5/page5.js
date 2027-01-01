// after p54: the fifth question has its answer; the whole page with five ticks, then calm
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), Q = H8.answered(5);
sc.on((t) => {
  const c = track(t, [[A, [330, 110, 1.34]], [A + 0.32, [330, 110, 1.34], E.lin], [B - 1.2, [0, 0, 0.94], E.io2]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] }); Q[4].qm = 1 - seg(t, A + 0.02, A + 0.16); Q[4].ic = land(t, A + 0.08); Q[4].ok = seg(t, A + 0.12, A + 0.42); pg.paint(t, { q: Q });
}, -1, B + 1);
sc.done();
