// p37: Lakpa Ringi Sherpa, twenty-two, one of these guides: every time we carried loads through the icefall, we prayed
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-icefall", { w: 2500 }).at(1000, 440);
const t1 = W(37, "lakpa"), t2 = W(37, "twenty two"), t3 = W(37, "carried loads"), t4 = W(37, "through the icefall"), t5 = W(37, "we prayed"), fl = PEAK.flags(G, [[-160, 200], [560, 110], [1330, 200], [2240, 90]], { n: 8, h: 56, sag: 52 }), sh = H8.shade(G), lk = V4.pic(G, "lakpa", { h: 860, ax: 0.6, ay: 0.985, shadow: true }), g1 = V4.tag(G, "Lakpa Ringi Sherpa", { size: 72 }), g2 = V4.tag(G, "22 years old", { size: 54 }), g3 = V4.tag(G, "“We prayed.”", { size: 54, color: C.red }), rg = H8.ring(G, 150, { w: 9 });
sc.on((t) => {
  const c = track(t, [[A, [960, 540, 1.0]], [t3 - 0.45, [930, 545, 1.07], E.lin], [t3 + 0.15, [640, 566, 1.17], E.io2], [t4 - 0.1, [646, 566, 1.19], E.lin], [t4 + 0.6, [1190, 540, 1.22], E.io2], [t5 - 0.35, [1200, 540, 1.25], E.lin], [t5 + 0.2, [790, 350, 1.72], E.io2], [B, [796, 350, 1.8], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); fl.paint(t, 1);
  sh.at(560, 1006, 300, 0.24, 24); lk.at(610, 1010, { sy: 1 + 0.004 * Math.sin(t * 2.1) }); const a = land(t, t1), b = land(t, t2), d = land(t, t5), o = 1 - seg(t, t3 - 0.45, t3 - 0.2); g1.at(1230, 770, { s: a.s, o: a.o * o }); g2.at(1230, 884, { s: b.s, o: b.o * o }); g3.at(1090, 470, { s: d.s, o: d.o });
  rg.draw(seg(t, t3 + 0.1, t3 + 0.6, E.io2), 1 - seg(t, t4 - 0.1, t4 + 0.2)).at(445, 850, { o: 1 - seg(t, t4 - 0.1, t4 + 0.2) });
}, -1, B + 1);
sc.done();
