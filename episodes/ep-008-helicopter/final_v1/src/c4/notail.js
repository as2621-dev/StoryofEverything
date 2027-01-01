// p42: it needs no tail: half of its rotors turn one way and half the other way
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.plain(st, G, { c: "#DCE8EB" });
[...Array(22)].forEach((_, i) => { const r = Kit.rng("nt" + i), x = -300 + 2520 * r(), y = -200 + 1480 * r(), s = 70 + 130 * r(), P = [0, 1, 2, 3, 4].map((k) => { const a = (k * 72 + 40 * r()) * Math.PI / 180, q = s * (0.7 + 0.5 * r()); return f2(x + q * Math.cos(a)) + "," + f2(y + q * 0.8 * Math.sin(a)); }); S("path", { d: "M" + P.join(" L") + " Z", fill: i % 3 ? "#EEF4F3" : "#C6DBE3", opacity: 0.85 }, G); });
const t1 = W(42, "no tail"), t2 = W(42, "half of its"), t3 = W(42, "one way"), t4 = W(42, "and half"), t5 = W(42, "the other"), TL = S("g", null, G), sd = S("ellipse", { rx: 400, ry: 330, fill: "#2B4654", opacity: 0.12 }, G), qd = PEAK.quad(G, 330), k = GPS.cross(G, 92), g1 = V4.tag(G, "one way", { size: 66, color: "#B06F14" }), g2 = V4.tag(G, "the other way", { size: 66, color: "#2E6A9E" }), X = 960, Y = 560;
S("path", { d: "M90,-44 L560,-18 V18 L90,44 M548,-130 H578 V130 H548 Z", stroke: C.red, "stroke-width": 9, "stroke-dasharray": "20 18", "stroke-linecap": "round", fill: "none" }, TL);
sc.on((t) => {
  const c = track(t, [[A, [960, 560, 0.98]], [B, [960, 560, 1.06], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); const o = 1 - seg(t, t2 - 0.3, t2 - 0.05); V4.xf(TL, X, Y, { o: seg(t, t1 - 0.45, t1 - 0.1) * o }); k.at(X + 420, Y, { u: seg(t, t1 + 0.1, t1 + 0.5) * (o > 0.02 ? 1 : 0) }); V4.op(k.g, o); sd.setAttribute("cx", X + 60); sd.setAttribute("cy", Y + 80);
  qd.at(X, Y, { r: 0.8 * Math.sin(t * 1.2) }).paint(t * 1.25, { v: 1.25, a: seg(t, t2 - 0.05, t3 + 0.25, E.io2), b: seg(t, t4 - 0.05, t5 + 0.25, E.io2) }); const a = land(t, t3), b = land(t, t5); g1.at(400, 330, { s: a.s, o: a.o }); g2.at(1530, 330, { s: b.s, o: b.o });
}, -1, B + 1);
sc.done();
