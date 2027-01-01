// p28: over the broken boat there is no place to land; the pilot has to turn round
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), OV = S("g", null, G0), se = STORM.gale(st, G, { y: 790, over: OV });
const t1 = W(28, "but there was"), t2 = W(28, "no place"), t3 = W(28, "turn round"), wr = STORM.wreck(G, 1080), m = H8.machine(G, "r5", { w: 760, ax: 0.686, ay: 0.5 }), k = GPS.cross(G, 84), g1 = V4.tag(G, "no place to land", { size: 66, color: C.red }), sp = H8.dust(G, { color: ["#F6F8F5", "#DDE7E8"], n: 30, up: 170, r: 5, seed: "nl" }); se.slot(wr.g, 2); se.slot(sp.g, 3);
sc.on((t) => {
  const c = track(t, [[A, [960, 540, 1.0]], [B, [945, 550, 1.05], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); se.paint(t); wr.at(900, 890).paint(t, { rock: 1.6 }); sp.paint(t * 1.5, 640, 925, 240, 0.8);
  const e = seg(t, A - 0.2, t2 + 0.1, E.out2), dn = 60 * Math.sin(Math.PI * seg(t, t2 - 0.1, t2 + 1.3)), f = seg(t, t3 - 0.45, t3 + 0.1, E.io2), g = seg(t, t3 - 0.05, B + 0.35, E.in2), x = mix(200, 1010, e) + 34 * Math.sin(t * 1.9) * (1 - f) - 1700 * g, y = 330 + dn + 14 * Math.sin(t * 2.7) - 130 * g, sx = mix(1, -1, f); m.at(x, y, { sx: Math.abs(sx) < 0.08 ? 0.08 : sx, r: (3.2 * Math.sin(t * 2.3)) * (1 - f) - 7 * g }).paint(t * 2.7, { v: 2.7 });
  k.at(690, 800, { u: seg(t, t2 + 0.05, t2 + 0.5) }); const a = land(t, t2 + 0.15); g1.at(690, 640, { s: a.s, o: a.o });
}, -1, B + 1);
sc.done();
