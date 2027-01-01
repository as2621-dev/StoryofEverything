// p39: on the top of Everest there is only a third of the air we have down here: two equal boxes
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-everest", { w: 2300 }).at(960, 640);
const t1 = W(39, "on the top"), t2 = W(39, "only a third"), t3 = W(39, "down here"), TOP = [1295, 230], mn = V4.pic(G, "climb-b", { h: 94, ax: 0.5, ay: 0.985 }), rg = H8.ring(G, 84, { w: 10 }), ln = GPS.dim(G, { color: C.ink, w: 5, tick: 0 }), b1 = H8.box(G, 250, 250, 30, { seed: "tb1", r: 9 }), b2 = H8.box(G, 250, 250, 30, { seed: "tb2", r: 9 }), g1 = V4.tag(G, "a third of the air", { size: 58, color: C.red }), g2 = V4.tag(G, "the air down here", { size: 58, color: BLUE });
sc.on((t) => {
  const c = track(t, [[A, [1160, 420, 1.35]], [t2 - 0.2, [1130, 420, 1.38], E.lin], [t3 - 0.25, [1100, 430, 1.34], E.lin], [t3 + 0.35, [960, 545, 1.0], E.io2], [B, [960, 545, 1.02], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); mn.at(TOP[0], TOP[1] + 4, {}); rg.draw(seg(t, t1 - 0.05, t1 + 0.45, E.io2)).at(TOP[0], TOP[1] - 26);
  const a = land(t, t2 - 0.45), l = land(t, t2 + 0.15), b = land(t, t3 - 0.15), m = land(t, t3 + 0.15), n = Math.round(30 - 20 * seg(t, t2 - 0.02, t2 + 0.5)); ln.paint(1212, 236, 1010, 300, seg(t, t2 - 0.6, t2 - 0.3), 1); b1.at(880, 320, { s: a.s, o: a.o }).paint(t, n); g1.at(880, 500, { s: l.s, o: l.o }); b2.at(420, 742, { s: b.s, o: b.o }).paint(t, 30); g2.at(420, 922, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
