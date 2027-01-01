// p39: that is too little for a helicopter full of people: it climbs, gets stuck and sinks back
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-everest", { w: 2300 }).at(960, 640);
const t1 = W(39, "too little"), t2 = W(39, "full of people"), WD = 1240, m = H8.machine(G, "huey", { w: WD, ax: 0.665, ay: 0.55 }), g1 = V4.tag(G, "too little air", { size: 70, color: C.red }), dn = H8.bow(G, [[1560, 470], [1560, 740]], { w: 24 }), wa = H8.wash(G, { n: 10, w: 7, len: 80, seed: "tl", color: "#FFFFFF" });
PEAK.crew(m, [[0.603, 0.478, 0.654, 0.622, "climb-a", 0.68, 0.1, 380], [0.683, 0.468, 0.744, 0.614, "guide-b", 0.8, 0.13, 390], [0.763, 0.458, 0.789, 0.61, "ctrl-woman", 0.6, 0.1, 380, true], [0.818, 0.432, 0.868, 0.61, "lakpa", 0.7, 0.11, 420]]);
sc.on((t) => {
  const c = track(t, [[A, [900, 580, 1.0]], [t2 + 0.2, [900, 560, 1.06], E.io2], [B, [920, 590, 1.08], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); const u = seg(t, A - 0.6, t2 - 0.1, E.out2), v = seg(t, t2 - 0.05, B + 0.5, E.in2), x = mix(560, 900, u) + 60 * v, y = mix(900, 500, u) + 330 * v + 9 * Math.sin(t * 7) * (u > 0.9 ? 1 : 0.2); wa.paint(t, x, y + 90, 420, 260, 0.5); m.at(x, y, { r: -4 * (1 - u) + 1.8 * Math.sin(t * 5.2) }).paint(t * 2.8, { v: 2.8 });
  const l = land(t, t1); g1.at(1500, 330, { s: l.s, o: l.o }); dn.draw(seg(t, t2 + 0.1, t2 + 0.6, E.io2));
}, -1, B + 1);
sc.done();
