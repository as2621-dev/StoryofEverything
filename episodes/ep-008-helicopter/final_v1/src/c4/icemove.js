// p36: it moves, and it breaks: the blocks slide down the slope; one tower tips over, far away from everybody
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.sky(st, G, "#EFEFE0", [["#D3E2E3", 430, 0.4], ["#AFCEDA", 260, 1.7], ["#8AB4CA", 90, 3]], { x0: -500, x1: 2420, top: -300 });
const SL = S("g", { transform: "rotate(-10 960 540)" }, G), ic = PEAK.ice(SL, { x0: -800, x1: 3200, y: 410, rows: 5, step: 128, size: 285, seed: "mv" }), TW = S("g", null, SL), tw = PEAK.tower(TW, 440), du = [0, 1].map((i) => H8.dust(SL, { color: ["#FFFFFF", "#EAF2F3", "#D6E6EA"], n: 36, r: 15, up: 200, seed: "mvd" + i })), ar = H8.bow(G, PEAK.curve([[1360, 150], [1040, 200], [720, 282]]), { w: 22, color: "#2E6A9E" }), t1 = W(36, "it moves"), t2 = W(36, "it breaks"), tb = t2 - 0.05, ti = t2 + 0.6;
ic.slot(TW, 2); du.forEach((d) => ic.slot(d.g, 3)); const V = (i) => 40 + 26 * i;
sc.on((t) => {
  const u = t - A, f = seg(t, tb, ti, E.in2), k = t > ti - 0.03 ? Math.exp(-5 * (t - ti + 0.03)) : 0; cam({ x: 960, y: 540 + 16 * k * Math.sin(t * 42), s: track(t, [[A, 1.0], [B, 1.07, E.lin]]) }); ic.paint(t, 1); ic.rows.forEach((r, i) => r.g.setAttribute("transform", `translate(${f2(-V(i) * u)},${f2((4 + 3 * i) * u)})`));
  const x = 1190 - V(2) * u, y = ic.rows[2].y + 46; tw.at(x, y + 130 * f, { r: -3 * seg(t, tb - 0.35, tb) - 82 * f }).paint(seg(t, tb - 0.5, tb - 0.05)); du.forEach((d, i) => d.paint(t * 1.3 + i * 0.4, x - 150 - i * 170, y + 80, 330, win(t, ti - 0.08, B + 1, 0.1, 0.2))); ar.draw(seg(t, t1 - 0.05, t1 + 0.75, E.io2), 1 - seg(t, tb - 0.2, tb + 0.1));
}, -1, B + 1);
sc.done();
