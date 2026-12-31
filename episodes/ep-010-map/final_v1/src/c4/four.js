// p42: the bottom of the sea is on the map, too; one triangle is left
const sc = COLD.open(PART, { theme: "navy", squares: 4 }), Z = B + 1, G = sc.world(-1, Z), ON = W(42, "on the map"), LE = W(42, "one triangle"); M.table(G); const w = S("g", null, G), cl = M.clay(w);
sc.on((t) => { const k = seg(t, ON - 0.05, ON + 0.6), g5 = seg(t, LE - 0.1, LE + 0.4), z = mix(1, 1.05, seg(t, A, B, E.sine)), p = cl.mid(4), f = seg(t, LE - 0.3, B + 0.4, E.io2), z2 = z * mix(1, 1.5, f); w.setAttribute("transform", `translate(${f2(960 - p[0] * z2 * 0.8 * f)},${f2(575 - p[1] * z2 * 0.8 * f)})`); cl.at(0, 0, { s: z2 }).all(t, 3, { each: (i) => i === 3 ? { fill: k, q: 1 - seg(t, ON - 0.25, ON), glow: seg(t, ON - 0.3, ON + 0.1) * (1 - g5) } : i === 4 ? { q: 1, glow: g5 } : {} }); }, -1, Z);
sc.done();
