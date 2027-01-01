// p55: one thing on Leonardo's page is still open: he wanted people to lift themselves (the two drawn men who push)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), Q = H8.answered(5), t1 = W(55, "one thing"), t2 = W(55, "still open"), t3 = W(55, "he wanted"), t4 = W(55, "to lift"), t5 = W(55, "themselves");
const rg = [[-237, 307], [191, 291]].map((p) => H8.ring(pg.over, 112, { w: 11 }).at(p[0], p[1])), ar = [[-237, 184], [191, 168]].map((p) => H8.bow(pg.over, [[p[0], p[1]], [p[0], p[1] - 102]], { w: 15 })), qm = V4.txt(pg.over, "?", { size: 170, fill: C.red }), g1 = V4.tag(G0, "people lift themselves", { size: 70, color: C.red });
sc.on((t) => {
  const c = track(t, [[A, [0, 0, 0.94]], [t1 + 0.1, [0, 0, 0.94], E.lin], [t2 + 0.25, [-23, 228, 2.0], E.io2], [B, [-23, 236, 2.12], E.lin]]); const tx = 1 - seg(t, t1 + 0.4, t1 + 1.1); Q.forEach((a) => { a.txt = tx; }); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] }).paint(t, { q: Q });
  rg.forEach((r, i) => r.draw(seg(t, t2 - 0.1 + i * 0.12, t2 + 0.4 + i * 0.12, E.io2))); const q = land(t, t2 + 0.3), o = 1 - seg(t, t4 - 0.25, t4); qm.at(-23, 90, { s: q.s, o: q.o * o }); ar.forEach((b, i) => b.draw(seg(t, t4 - 0.05 + i * 0.1, t4 + 0.45 + i * 0.1, E.io2))); const l = land(t, t5 - 0.35); g1.at(900, 960, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
