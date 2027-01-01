// p31: why can't an airplane do that? It rushes past, and its line with it
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), OV = S("g", null, G0), se = STORM.gale(st, G, { y: 800, over: OV });
const t1 = W(31, "why can't"), t2 = W(31, "do that"), wr = STORM.wreck(G, 1040); se.slot(wr.g, 2); const ln = S("path", { stroke: "#2F3437", "stroke-width": 5, fill: "none", "stroke-linecap": "round" }, G), pl = V4.pic(G, "airliner", { w: 1050, shadow: true }), wd = [...Array(9)].map((_, i) => S("path", { stroke: "#FFFFFF", "stroke-width": 6, "stroke-linecap": "round", opacity: 0.6 }, G)), q = V4.txt(G, "?", { size: 300, fill: C.red, halo: "#F4EFE2", hw: 26 });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); se.paint(t, 0.45); wr.at(900, 895).paint(t, { rock: 1.2 }); const u = (t - t1 + 0.15) / 1.15, x = -900 + 3700 * u, y = 330 - 20 * u; pl.at(x, y, { r: -1 }); ln.setAttribute("d", `M${f2(x - 30)},${f2(y + 110)} C${f2(x - 190)},${f2(y + 250)} ${f2(x - 420)},${f2(y + 280 + 20 * Math.sin(t * 20))} ${f2(x - 660)},${f2(y + 250 + 40 * Math.sin(t * 17))}`);
  wd.forEach((e, i) => { const X = x - 560 - (i * 137) % 700, Y = y - 60 + (i * 53) % 240, l = 90 + (i * 37) % 120; e.setAttribute("d", `M${f2(X)},${Y} h${-l}`); }); const l = land(t, t2 + 0.05, 0.45); q.at(960, 520, { s: l.s, o: l.o, r: 4 * Math.sin(t * 3) });
}, -1, B + 1);
sc.done();
