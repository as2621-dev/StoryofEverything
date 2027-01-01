// p46: one of them holds a joystick: the hands big in front, the small helicopter behind the glass
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), F = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-chamber", { w: 1920 }).at(960, 540);
const t1 = W(46, "one of them"), t2 = W(46, "held"), t3 = W(46, "joystick"), sh = H8.shade(G), m = H8.machine(G, "marsheli", { w: 240, ax: 0.518, ay: 0.98 }), dt = FAR.dots(G, { n: 2, x0: 980, x1: 1490, y0: 420, y1: 530, r: 9, seed: "jo", color: "#A9D3EA" }), jy = FAR.stick(F, 1080), g1 = V4.tag(F, "a joystick", { size: 64, point: "down" });
sc.on((t) => {
  const c = track(t, [[A, [1120, 610, 1.36]], [B, [1140, 612, 1.42], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); sh.at(1190, 864, 118, 0.3, 13); m.at(1190, 862).paint(0.1, { v: 0 }); dt.paint(t); const u = seg(t, A - 0.15, t2 - 0.1, E.out3); jy.at(mix(-1250, -70, u), 1030 + 4 * Math.sin(t * 1.7)).paint(1.6 * Math.sin((t - A) * 2.1));
  const l = land(t, t3); g1.at(838, 352, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
