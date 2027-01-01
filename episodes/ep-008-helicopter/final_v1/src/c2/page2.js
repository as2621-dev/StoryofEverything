// p25: the second question has its answer; "but Igor's machine can do something even better"
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(25, "igor's machine"), Q = H8.answered(1);
sc.on((t) => { const s = track(t, [[A, 1.3], [B, 1.38, E.lin]]); pg.at(960 + s * 360, 540 + s * 20, { s }); Q[1].qm = 1 - seg(t, t1 - 0.25, t1 - 0.05); Q[1].ic = land(t, t1 - 0.1); Q[1].ok = seg(t, t1 + 0.4, t1 + 0.85); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
