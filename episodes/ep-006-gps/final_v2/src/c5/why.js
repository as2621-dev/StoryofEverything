// p43: the dot alone; what depends on it lights up around it
const sc = GPS.open(PART, { date: "", theme: "navy" }), st = sc.st, G0 = sc.world(-1, B + 1), tW = W(44, "so why"), tM = W(44, "matter"), tE = W(44, "exactly"), tY = W(44, "where you are"); GPS.sky(G0, "night"); S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "#16293D", opacity: 0.55 }, G0); const DK = S("g", null, G0), LT = S("g", null, G0), d = GPS.dot(G0, { fill: 0.24 });
const L = [["ambulance", 400, 330, 360], ["airliner", 960, 236, 520], ["bank", 1530, 350, 330], ["snowplow", 400, 800, 380], ["mast", 1140, 850, 62], ["tractor", 1530, 800, 300], ["pylon", 800, 850, 118]].map((q, i) => { const a = GPS.shade(DK, q[0], "#2C4560", { w: q[3] }), g = V4.glow(LT, "warm", q[3] * 0.62), b = V4.pic(LT, q[0], { w: q[3] }); return [a, b, g, q, i]; });
sc.on((t) => {
  L.forEach(([a, b, g, q, i]) => { const at = tM - 0.35 + i * 0.22, u = seg(t, at, at + 0.35), y = q[2] + 5 * Math.sin(t * 0.9 + i); a.at(q[1], y); b.at(q[1], y, { o: u }); g.at(q[1], y, 0.32 * u, 1); }); const l = land(t, A + 0.5, 0.5); d.at(960, 560, { s: 1.7 * l.s, r: (118 + 9 * Math.sin(t * 2.4)) * l.s, o: l.o, t: t }); tW; tE; tY;
}, -1, B + 1);
sc.done();
