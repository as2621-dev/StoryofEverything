// p48: a lot of people thought it was not possible to fly at Mars: speech bubbles with crosses; MiMi Aung stands there with the helicopter and smiles
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.mars(st, G, { x0: -500, x1: 2420, y: 720, top: -400, seed: "np" });
const t1 = W(48, "a lot of"), t2 = W(48, "not possible"), t3 = W(48, "to fly at"), t4 = W(48, "she says"), BB = [[270, 330], [600, 250], [920, 350], [190, 590], [510, 540], [830, 610], [360, 810], [690, 850]].map((q, i) => { const b = GPS.bubble(G, 262, 190, i % 2 ? 1 : -1); FAR.ghost(b.g, 112, "#6B5A4C", { w: 5 }).at(0, -56); return { b, x: GPS.cross(b.g, 44), q }; }), mm = V4.pic(G, "mimi-lead", { h: 1330, ax: 0.5, ay: 0.99, shadow: true });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.02, E.lin]]) }); const T = (i) => t1 + 0.02 + i * (t2 - t1) / 8; BB.forEach((e, i) => { const l = land(t, T(i)); e.b.at(e.q[0], e.q[1], { s: l.s, o: l.o, r: 2.5 * Math.sin(t * 1.7 + i * 1.4) }); e.x.at(0, -96, { u: seg(t, t2 - 0.1 + i * 0.07, t2 + 0.2 + i * 0.07) }); });
  const u = seg(t, t3 - 0.45, t3 + 0.15, E.out3), n = seg(t, t4 - 0.1, t4 + 0.25, E.io2); mm.at(1440, 1590 + 1100 * (1 - u), { o: u > 0 ? 1 : 0, s: 1 + 0.02 * n, sy: 1 + 0.003 * Math.sin(t * 2.1) });
}, -1, B + 1);
sc.done();
