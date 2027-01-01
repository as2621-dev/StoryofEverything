// p52: it lifts off, stays up for thirty-nine seconds and lands: the same place as in the opening
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.mars(st, G, { x0: -700, x1: 2620, y: 560, top: -700, seed: "m1" });
const t1 = W(52, "it lifted"), t2 = W(52, "it stayed"), t3 = W(52, "for thirty"), te = WE(52, "nine seconds"), t4 = W(52, "it landed"), rv = V4.pic(G, "rover", { w: 190, ax: 0.5, ay: 0.98, flip: true, shadow: true }), sh = H8.shade(G, { color: "#4A1F12" }), du = H8.dust(G, { color: ["#D9946E", "#E3AA85", "#C87850"], r: 11, up: 80, n: 24, seed: "m1" }), m = H8.machine(G, "marsheli", { w: 400, ax: 0.518, ay: 0.98 }), pn = COLD.panel(G0, { size: 128, sub: "SECONDS", w: 380 });
sc.on((t) => {
  const h = 215 * (seg(t, t1 - 0.05, t1 + 1.7, E.io2) - seg(t, t4 - 0.35, t4 + 0.62, E.io2)), c = track(t, [[A, [960, 560, 1.42]], [t2, [960, 500, 1.22], E.io2], [B, [960, 505, 1.18], E.lin]]), g = 662; cam({ x: c[0], y: c[1], s: c[2] }); rv.at(1690, 632); sh.at(960, g, 150 * (1 - h / 560), 0.32 * (1 - h / 460), 20 * (1 - h / 560)); du.paint(t, 960, g, 330, 0.95 * (1 - seg(h, 60, 215)));
  m.at(960 + 6 * Math.sin(t * 1.1) * seg(h, 0, 60), 660 - h + 5 * Math.sin(t * 1.7) * seg(h, 0, 60), { r: 0.9 * Math.sin(t * 1.3) * seg(h, 0, 60) }).paint(t * 2.9, { v: 2.8 }); const a = land(t, t2 - 0.1); pn.at(330, 330, { s: a.s, o: a.o }); pn.set(String(Math.round(39 * seg(t, t2 + 0.1, te - 0.05, E.lin))));
}, -1, B + 1);
sc.done();
