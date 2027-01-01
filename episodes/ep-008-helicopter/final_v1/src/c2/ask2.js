// p14: the second question: can it carry us?
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(14, "can it carry"), Q = H8.answered(1);
sc.on((t) => { const s = track(t, [[A, 1.3], [B, 1.4, E.lin]]); pg.at(960 + s * 370, 540 + s * 40, { s }); Q[1].hot = seg(t, t1 - 0.1, t1 + 0.3); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
