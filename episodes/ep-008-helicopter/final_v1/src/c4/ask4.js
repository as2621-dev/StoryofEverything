// p36: the fourth question: can it fly without us?
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(36, "can it fly"), Q = H8.answered(3);
sc.on((t) => { const s = track(t, [[A, 1.26], [B, 1.36, E.lin]]); pg.at(960 - s * 330, 540 + s * 40, { s }); Q[3].hot = seg(t, t1 - 0.1, t1 + 0.3); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
