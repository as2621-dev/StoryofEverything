// p27: the third question: can it help us?
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(27, "can it help"), Q = H8.answered(2);
sc.on((t) => { const s = track(t, [[A, 1.3], [B, 1.4, E.lin]]); pg.at(960 + s * 360, 540 - s * 110, { s }); Q[2].hot = seg(t, t1 - 0.1, t1 + 0.3); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
