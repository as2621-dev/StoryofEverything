// p18: the same with a flying machine: twice as big = 8 times as heavy, but only 4 times the blade (the approved drawing, moving)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.dunes(st, G0, { y: 930 });
const t1 = W(18, "a flying"), t2 = W(18, "build it"), t3 = W(18, "twice as big"), t4 = W(18, "eight times"), t5 = W(18, "its blades"), t6 = W(18, "flat"), t7 = W(18, "only four"), t8 = W(18, "that is what"), t9 = W(18, "the boys'"), sm = H8.toy(G0, 300), bg = H8.toy(G0, 600), sh = [0, 1].map(() => H8.shade(G0)), g1 = V4.tag(G0, "small", { size: 56 }), g2 = V4.tag(G0, "twice as big", { size: 56 }), g8 = V4.tag(G0, "8 times as heavy", { size: 58, color: C.red }), g4 = V4.tag(G0, "4 times the blade", { size: 58, color: BLUE });
const wt = SHOW.weight(G0, 112), WT = [...Array(8)].map((_, i) => SHOW.weight(G0, 112)), sq = (p) => S("path", { d: V4.rr(-46, -46, 92, 92, 5), fill: H8.paper(G0, "#E3BF78"), stroke: "#C29648", "stroke-width": 4, filter: H8.lift(G0) }, p), s1 = S("g", null, G0), S4 = [0, 1, 2, 3].map(() => S("g", null, G0)); sq(s1); S4.forEach(sq);
const bl = S("g", null, G0), r2 = H8.rotor(bl, { R: 240, n: 2, k: 0.999, w: 102, shape: "paddle", pitch: 0, color: "#EBCF93", under: "#D6B272", hub: 16, hubColor: "#7D878D", disk: 0 });
const X1 = 330, X2 = 900, Y0 = 905, X3 = 1420, TB = H8.turns([[t8 - 0.2, 0], [t8 + 0.6, 2.0], [B, 2.0]]);
sc.on((t) => {
  const a = land(t, A + 0.2, 0.5), b = seg(t, t3 - 0.25, t3 + 0.45, E.io2), rat = 6 * Math.sin(t * 33) * win(t, t8 + 0.3, B, 0.3, 0.4), v = TB.v(t);
  sm.at(X1, Y0 - 150 - 4, { s: a.s, o: a.o }).paint(0.1 + (t - A) * 0.35, { v: 0.35, wind: 0.6 }); sh[0].at(X1, Y0 + 2, 100, 0.2, 13); bg.at(mix(X1, X2, b) + rat, Y0 - 300 * mix(0.5, 1, b) - 4 - 0.6 * Math.abs(rat), { s: mix(0.5, 1, b), o: b > 0.01 ? 1 : 0, r: rat * 0.7 }).paint(0.1 + TB(t), { v, wind: 0.8 }); sh[1].at(mix(X1, X2, b), Y0 + 2, 200 * b, 0.2 * b, 22);
  const o1 = land(t, t4 - 0.5, 0.35), o2 = land(t, t7 - 0.6, 0.35); wt.at(X1 + 205, Y0, { s: o1.s, o: o1.o }); V4.xf(s1, X1 + 205, Y0 - 210, { s: o2.s * 0.92, o: o2.o }); WT.forEach((e, i) => { const l = seg(t, t4 + i * 0.085, t4 + 0.22 + i * 0.085, E.in2); e.at(X3 - 180 + (i % 4) * 118, Y0 - (i < 4 ? 0 : 128) - 260 * (1 - l), { o: l > 0 ? 1 : 0 }); }); const m = land(t, t4 + 0.45); g8.at(X3, Y0 - 330, { s: m.s, o: m.o });
  // the blade is flat: seen from above it is laid out as four squares
  const f = win(t, t5 - 0.05, t7 + 0.05, 0.3, 0.3); V4.xf(bl, X3, 400, { s: 1, o: f }); r2.paint(0.02 + 0.012 * Math.sin(t * 2), { v: 0, cone: 0, droop: 0 }); S4.forEach((e, i) => { const l = land(t, t7 + i * 0.12, 0.35); V4.xf(e, X3 - 180 + i * 118, 400, { s: l.s, o: l.o }); }); const n = land(t, t7 + 0.5); g4.at(X3, 285, { s: n.s, o: n.o });
  g1.at(X1, 985, { o: seg(t, A + 0.4, A + 0.7) }); const p = land(t, t3); g2.at(X2, 985, { s: p.s, o: p.o });
}, -1, B + 1);
sc.done();
