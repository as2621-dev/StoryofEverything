// p45: the fifth question: can it fly on another planet?
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(45, "can it fly"), Q = H8.answered(4);
sc.on((t) => { const s = track(t, [[A, 1.3], [B, 1.4, E.lin]]); pg.at(960 - s * 330, 540 - s * 110, { s }); Q[4].hot = seg(t, t1 - 0.1, t1 + 0.3); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
