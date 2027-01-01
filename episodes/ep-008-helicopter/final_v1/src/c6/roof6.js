// p56: what if every helicopter needed so little? Then a quiet one with a battery could pick you up from your roof. It does not exist yet: "hoped for"
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), Y = 790, rf = NEXT.roof(st, G, { x0: -300, x1: 2220, y: Y, cx: 1150 });
const t1 = W(56, "what if"), t2 = W(56, "so little"), t3 = W(56, "a quiet"), t4 = W(56, "a battery"), t5 = W(56, "could pick"), t6 = W(56, "from your roof"), YL = rf.cy + 6, sh = H8.shade(G), m = H8.machine(G, "ecopter", { w: 760, ax: 0.4, ay: 0.985, blades: 1.2 }), fs = H8.shade(G), fa = V4.pic(G, "roof-family", { h: 400, ax: 0.5, ay: 0.985, shadow: true }), rg = H8.ring(G, 82, { w: 11 }), g1 = V4.tag(G0, "hoped for", { size: 62, color: BLUE });
sc.on((t) => {
  const c = track(t, [[A, [560, 760, 1.75]], [t2, [580, 750, 1.7], E.lin], [t3 + 0.3, [960, 560, 1.0], E.io2], [t4 - 0.2, [960, 560, 1.02], E.lin], [t4 + 0.4, [1060, 594, 1.22], E.io2], [B, [960, 580, 1.06], E.io2]]); cam({ x: c[0], y: c[1], s: c[2] });
  const u = seg(t, t3 - 0.55, t5 + 0.45, E.out2), dn = seg(t, t4 + 0.1, t5 + 0.55, E.io2), x = mix(2650, 1150, u), y = mix(330, YL, dn) + 7 * Math.sin(t * 1.7) * (1 - dn); sh.at(1150, YL + 4, 300, 0.28 * dn, 22); m.at(x, y, { r: -4 * Math.sin(Math.PI * clamp(u * 1.1, 0, 1)) }).paint(0.85 * (t - A), { v: 0.85 });
  const p = m.on([0.335, 0.85]); rg.draw(seg(t, t4 - 0.05, t4 + 0.4, E.io2), 1 - seg(t, t5 + 0.3, t5 + 0.6)).at(p[0], p[1]); fs.at(420, YL + 14, 190, 0.26, 18); fa.at(420, YL + 12 - 7 * Math.abs(Math.sin(t * 5.2)) * seg(t, t3, t3 + 0.4), {}); const l = land(t, t3 + 0.35); g1.at(270, 110, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
