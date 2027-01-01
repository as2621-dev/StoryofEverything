// p32: a rhino weighs as much as a small car
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 930 });
const t1 = W(32, "a rhino weighs"), t2 = W(32, "as much"), t3 = W(32, "small car"), sl = COLD.scales(G, { L: 480, drop: 500, pan: 300, h: 850 }).at(960, 985), rh = V4.pic(sl.left, "rhino", { w: 520, ax: 0.5, ay: 0.985, shadow: true }), cr = WILD.car(sl.right, 500), g1 = V4.tag(G, "a rhino", { size: 60 }), g2 = V4.tag(G, "a small car", { size: 60 });
sc.on((t) => {
  const b = seg(t, t3 - 0.3, t3 + 0.05, E.in2), tilt = 11 * (1 - E.back(seg(t, t3 + 0.03, t3 + 0.75))) + 1.3 * Math.sin((t - t3) * 7) * Math.exp(-2.4 * Math.max(0, t - t3)) * (t > t3 ? 1 : 0) + 0.5 * Math.sin(t * 1.5); sl.tilt(tilt); rh.at(0, 0, {}); cr.at(0, -620 * (1 - b), { o: b > 0 ? 1 : 0 });
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.04, E.lin]]) }); const l = land(t, t1 + 0.05), m = land(t, t3 + 0.1); g1.at(480, 925, { s: l.s, o: l.o }); g2.at(1440, 925, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
