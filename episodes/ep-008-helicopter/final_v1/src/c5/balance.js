// p50: so the helicopter has to balance itself, five hundred times a second: many small pushes hold it level
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.mars(st, G, { x0: -500, x1: 2420, y: 700, top: -400, seed: "ba" });
const t1 = W(50, "balance"), t2 = W(50, "itself"), t3 = W(50, "five hundred"), t4 = W(50, "times a"), te = WE(50, "second"), sh = H8.shade(G, { color: "#4A1F12" }), lv = S("path", { d: "M330,470 H1590", stroke: "#FFF6DF", "stroke-width": 9, "stroke-dasharray": "4 26", "stroke-linecap": "round" }, G), m = H8.machine(G, "marsheli", { w: 640, ax: 0.518, ay: 0.98 }), ar = [-1, 1].map((s) => H8.bow(G, H8.arc(960, 500, 470, s > 0 ? -16 : 196, s > 0 ? 16 : 164), { w: 17, color: s > 0 ? "#2E6A9E" : "#D9912A" })), pn = COLD.panel(G, { size: 118, sub: "TIMES A SECOND", w: 560 });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.06], [t1 + 0.6, 1.0, E.io2], [B, 1.04, E.lin]]) }); const f = seg(t, t1 - 0.05, t2 + 0.5, E.io2), big = 12 * Math.sin((t - A) * 3.6) * (1 - f), r = 6.2, p = (t * r) % 1, dr = Math.floor(t * r) % 2 ? 1 : -1, sm = 2.4 * f * dr * Math.exp(-5 * p) * Math.min(1, p * 9), Y = 740 + 7 * Math.sin(t * 2.1); sh.at(960, 846, 250, 0.22, 22); m.at(960 + 2 * big, Y, { r: big + sm }).paint(t * 2.8, { v: 2.8 });
  ar.forEach((b, i) => b.draw(1, f * (dr === (i ? -1 : 1) ? Math.max(0, 1 - p * 1.3) : 0))); const l = land(t, t3); pn.at(960, 930, { s: l.s, o: l.o }); pn.set(String(Math.round(500 * seg(t, t3 + 0.1, te - 0.1, E.lin))));
}, -1, B + 1);
sc.done();
