// p2: the same place in the frame, five hundred years later: the blades on Mars. It lifts off
const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.mars(st, G, { x0: -700, x1: 2620, y: 560, top: -700, seed: "m1" });
const rv = V4.pic(G, "rover", { w: 190, ax: 0.5, ay: 0.98, flip: true, shadow: true }), sh = H8.shade(G, { color: "#4A1F12" }), du = H8.dust(G, { color: ["#D9946E", "#E3AA85", "#C87850"], r: 11, up: 80, n: 24, seed: "m1" }), m = H8.machine(G, "marsheli", { w: 400, ax: 0.518, ay: 0.98 }), tL = W(2, "lifted off"), tF = W(2, "it was the first"), tO = W(2, "on another"), tg = V4.tag(G0, "the first takeoff on another planet", { size: 58 });
const tn = H8.turns([[A, 2.6], [B, 2.9]]), rise = (t) => 215 * seg(t, tL - 0.1, tL + 2.1, E.io2);
sc.date(A + 0.05, "Mars, April 19, 2021");
sc.on((t) => {
  const h = rise(t), c = track(t, [[A, [960, 540, 1]], [tL, [960, 545, 1.42], E.io2], [tF - 0.1, [960, 500, 1.36], E.io2], [tO + 0.6, [1010, 505, 0.9], E.io2], [B, [1010, 505, 0.88], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); rv.at(1690, 632);
  const g = 662; sh.at(960, g, 150 * (1 - h / 560), 0.32 * (1 - h / 460), 20 * (1 - h / 560)); du.paint(t, 960, g, 330, 0.95 * (1 - seg(h, 60, 215)) * seg(t, A, A + 0.5)); m.at(960 + 5 * Math.sin(t * 1.1) * seg(h, 0, 60), 660 - h + 5 * Math.sin(t * 1.7) * seg(h, 0, 60), { r: 0.9 * Math.sin(t * 1.3) * seg(h, 0, 60) }).paint(tn(t), { v: 2.8 });
  const l = land(t, W(2, "first flying")); tg.at(960, 918, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
