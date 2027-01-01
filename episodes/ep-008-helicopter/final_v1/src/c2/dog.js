// p16: a hundred pounds too heavy, as much as a very big dog
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 900 });
const t1 = W(16, "a hundred"), t2 = W(16, "too heavy"), t3 = W(16, "as much"), t4 = W(16, "big dog"), sl = COLD.scales(G, { L: 430, drop: 480, pan: 215, h: 800 }).at(960, 965), wt = SHOW.weight(sl.left, 250), dg = V4.pic(sl.right, "dog", { h: 390, ax: 0.52, ay: 0.985, shadow: true }), g1 = V4.tag(G, "100 pounds too heavy", { size: 66, color: C.red }), g2 = V4.tag(G, "a very big dog", { size: 60 });
sc.on((t) => {
  const a = seg(t, t1 - 0.15, t1 + 0.2, E.in2), b = seg(t, t4 - 0.35, t4 + 0.0, E.in2), tilt = 13 * E.back(seg(t, t1 + 0.18, t1 + 0.75)) * (1 - E.back(seg(t, t4 - 0.02, t4 + 0.7))) + 1.6 * Math.sin((t - t4) * 7) * Math.exp(-2.4 * Math.max(0, t - t4)) * (t > t4 ? 1 : 0); sl.tilt(tilt);
  wt.at(0, -420 * (1 - a), { o: a > 0 ? 1 : 0 }); dg.at(0, -520 * (1 - b), { o: b > 0 ? 1 : 0 }); cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); const l = land(t, t2 - 0.35), m = land(t, t4 + 0.1); g1.at(470, 905, { s: l.s, o: l.o }); g2.at(1450, 905, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
