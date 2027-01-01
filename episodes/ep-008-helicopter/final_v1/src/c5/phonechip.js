// p50: it does that with a computer like the one in a phone: the same chip in the box of the helicopter and in a phone
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 960 });
const t1 = W(50, "with a computer"), t2 = W(50, "computer"), t3 = W(50, "like the"), t4 = W(50, "in a phone"), m = H8.machine(G, "marsheli", { w: 720, ax: 0.518, ay: 0.98 }), X = 560, Y = 830, sh = H8.shade(G), rg = H8.ring(G, 118, { w: 12 }), c1 = PEAK.chip(G, 120), ph = GPS.phone(G, 720), c2 = PEAK.chip(G, 190), eq = V4.txt(G, "=", { size: 230, fill: C.ink }), g1 = V4.tag(G, "a computer", { size: 62 }), g2 = V4.tag(G, "a phone", { size: 62 });
S("rect", { x: -400, y: -500, width: 800, height: 1000, fill: "#BFD6DD" }, ph.screen); [[-88, -210], [0, -210], [88, -210], [-88, 190], [0, 190], [88, 190]].forEach((q, i) => S("rect", { x: q[0] - 33, y: q[1] - 33, width: 66, height: 66, rx: 15, fill: ["#E8833A", "#F4C95D", "#7FA88B", "#5C8DB5", "#D98C7A", "#8C7FB0"][i] }, ph.screen));
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); sh.at(X, Y + 4, 300, 0.2, 22); m.at(X, Y, {}).paint(t * 0.7, { v: 0.7 }); const p = m.on([0.5, 0.6]), a = land(t, t1), b = land(t, t3 + 0.05), d = land(t, t4 - 0.25), l = land(t, t2 + 0.1), e = land(t, t4); c1.at(p[0], p[1], { s: a.s, o: a.o }).paint(t, 26); rg.draw(seg(t, t2 - 0.05, t2 + 0.4, E.io2)).at(p[0], p[1]); g1.at(X, 930, { s: l.s, o: l.o });
  ph.at(1390, 450, { s: b.s, o: b.o, r: 2 * Math.sin(t * 1.3) }); c2.at(1390, 450, { s: d.s, o: d.o }).paint(t, 26); eq.at(1000, 560, { s: d.s, o: d.o }); g2.at(1390, 900, { s: e.s, o: e.o });
}, -1, B + 1);
sc.done();
