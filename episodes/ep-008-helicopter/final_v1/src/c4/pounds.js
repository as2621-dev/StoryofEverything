// p41: in one spring that was more than six thousand pounds, as much as two small cars
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 930 });
const t1 = W(41, "in one spring"), t2 = W(41, "more than"), t3 = W(41, "as much"), t4 = W(41, "two small"), sl = COLD.scales(G, { L: 480, drop: 500, pan: 320, h: 850 }).at(960, 985), BG = [[-190, 0, 250], [186, 0, 258], [0, 4, 274], [-98, -150, 236], [100, -152, 240]].map((q, i) => [V4.pic(sl.left, "net-trash", { h: q[2], ax: 0.5, ay: 0.99, shadow: true }), q[0], q[1], t1 + 0.05 + i * 0.3]), CR = [[-152, t4 - 0.05], [152, t4 + 0.3]].map((q) => [WILD.car(sl.right, 300), q[0], q[1]]), g1 = V4.tag(G, "more than 6,000 pounds", { size: 56, color: C.red }), g2 = V4.tag(G, "two small cars", { size: 56 });
sc.on((t) => {
  let n = 0; BG.forEach((b) => { const u = seg(t, b[3] - 0.3, b[3], E.in2); n += seg(t, b[3], b[3] + 0.45, E.out2) / 5; b[0].at(b[1], b[2] - 640 * (1 - u), { o: u > 0 ? 1 : 0, r: 3 * Math.sin(t * 9) * Math.exp(-4 * Math.max(0, t - b[3])) }); }); let k = 0; CR.forEach((c) => { const u = seg(t, c[2] - 0.3, c[2], E.in2); k += E.back(seg(t, c[2], c[2] + 0.6)) / 2; c[0].at(c[1], -620 * (1 - u), { o: u > 0 ? 1 : 0 }); });
  sl.tilt(11 * n - 11 * k + 0.5 * Math.sin(t * 1.5)); cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.04, E.lin]]) }); const l = land(t, t2 + 0.1), m = land(t, t4 + 0.15); g1.at(480, 935, { s: l.s, o: l.o }); g2.at(1440, 935, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
