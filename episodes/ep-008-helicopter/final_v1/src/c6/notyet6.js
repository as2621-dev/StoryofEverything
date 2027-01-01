// p56: but none of them comes to your roof yet: the same roof, the landing circle is empty (a helicopter in dashes), a taxi passes far away
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), Y = 790, rf = NEXT.roof(st, G, { x0: -300, x1: 2220, y: Y, cx: 1150 }), YL = rf.cy + 6;
const t1 = W(56, "none of"), t2 = W(56, "comes to"), t3 = W(56, "roof yet"), t4 = W(56, "yet"), m = NEXT.taxi(G, 190), gh = PEAK.ghost(G, 700, "#FBF6E8"), fs = H8.shade(G), fa = V4.pic(G, "roof-family", { h: 400, ax: 0.5, ay: 0.985, shadow: true }), g1 = V4.tag(G, "not yet", { size: 84, color: C.red });
sc.on((t) => {
  cam({ x: 960, y: 560, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); m.at(track(t, [[A - 0.5, 1950], [B + 0.5, 640, E.lin]]), 250 + 5 * Math.sin(t * 2.4)).paint(3 * t, { v: 3 }); const a = land(t, t2 - 0.1); V4.xf(gh.g, 1150, YL - 120, { s: a.s, o: a.o * (0.75 + 0.25 * Math.sin(t * 4)) }); fs.at(420, YL + 14, 190, 0.26, 18); fa.at(420, YL + 12, { sy: 1 + 0.004 * Math.sin(t * 2.2) }); const l = land(t, t4 - 0.05); g1.at(1150, YL - 395, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
