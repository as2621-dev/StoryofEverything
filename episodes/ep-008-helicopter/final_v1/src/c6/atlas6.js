// p55: Canada, 2013: a man sits between four giant rotors, the whole machine is half a football field wide (all in the right size to each other)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); NEXT.hall(st, G, { x0: -300, x1: 2220, y: 600 });
const t1 = W(55, "in canada"), t2 = W(55, "a man"), t3 = W(55, "four giant"), t4 = W(55, "rotors"), t5 = W(55, "half a"), t6 = WE(55, "across"), Y = 740, sh = [0, 1, 2, 3].map(() => H8.shade(G, { color: "#3C5230" })), at = NEXT.atlas(G), dm = GPS.dim(G, { color: "#FFF6DF", w: 10, tick: 34 }), g1 = V4.tag(G, "half a football field", { size: 68 }), rn = at.hubs.map(() => V4.rings(G, "#FFFDF4", 2));
sc.date(t1 - 0.05, "Canada, 2013");
sc.on((t) => {
  const c = track(t, [[A, [962, 700, 4.5]], [t3 - 0.15, [962, 702, 4.75], E.lin], [t4 + 0.3, [960, 640, 1.0], E.io2], [B, [960, 644, 1.03], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); sh.forEach((s, i) => s.at(960 + (i % 2 ? 1 : -1) * (i < 2 ? 451 : 485), Y + (i < 2 ? -107 : 107), i < 2 ? 330 : 350, 0.13, i < 2 ? 62 : 70)); at.at(960, Y).paint(0.03 * t, { v: 0.03, load: 0.1, pedal: 0.1 });
  rn.forEach((r, i) => r(t, t3 + 0.35 + i * 0.16, 960 + at.hubs[i][0], Y + at.hubs[i][1], 210)); dm.paint(110, 908, 1810, 908, seg(t, t5 - 0.1, t6 - 0.1, E.io2), 1); const l = land(t, t5 + 0.35); g1.at(960, 990, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
