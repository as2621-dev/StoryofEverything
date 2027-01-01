// p25: "what is that good for?": the third question is lit
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), t1 = W(25, "what is"), Q = H8.answered(2);
sc.on((t) => { const s = track(t, [[A, 1.3], [B - 1.2, 1.38, E.out2]]); pg.at(960 + s * 360, 540 - s * 110, { s }); Q[2].hot = seg(t, t1 - 0.1, t1 + 0.35); pg.paint(t, { q: Q }); }, -1, B + 1);
sc.done();
