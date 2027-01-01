// p55: big blades that turn slowly need very little power: the same weight under small fast blades (five batteries) and under big slow ones (one battery)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.plain(st, G0, { c: "#DDE4DA" }); S("rect", { x: -200, y: 905, width: 2320, height: 400, fill: H8.paper(G0, "#B7C4B4") }, G0);
const t1 = W(55, "big blades"), t2 = W(55, "turn slowly"), t3 = W(55, "very little"), t4 = W(55, "power"), XX = [400, 1240], YR = 330, col = { color: "#5B656C", under: "#3E474E", hub: 12 };
const E1 = XX.map((x, i) => { const g = S("g", null, G0), ln = S("path", { d: `M0,-14 V210`, stroke: "#59646A", "stroke-width": 8 }, g), w = SHOW.weight(g, 170).at(0, 372), r = H8.rotor(g, Object.assign({ R: i ? 520 : 128, n: 2, k: 0.15, w: i ? 34 : 17, pitch: 9 }, col)); return { g, r }; });
const bt = [[0, 1, 2, 3, 4].map(() => NEXT.battery(G0, 132)), [NEXT.battery(G0, 132)]], ar = H8.bow(G0, H8.arc(XX[1], YR, 440, 205, 335, 0.2).map((p) => [p[0], p[1] - 34]), { w: 15 }), tk = H8.tick(G0, 52), f = H8.turns([[A, 5], [B, 5]]);
sc.on((t) => {
  const a = land(t, A + 0.12), b = land(t, t1 - 0.1); [[a, 0], [b, 1]].forEach(([l, i]) => { V4.xf(E1[i].g, XX[i], YR + 6 * Math.sin(t * (i ? 1.2 : 2.3) + i), { s: l.s, o: l.o }); }); E1[0].r.paint(f(t), { v: 3 }); E1[1].r.paint(0.32 * (t - A), { v: 0.32 }); ar.draw(seg(t, t2 - 0.1, t2 + 0.6, E.io2));
  bt[0].forEach((q, i) => { const l = land(t, A + 0.4 + i * 0.09); q.at(XX[0] - 200 + 100 * i, 835, { s: l.s, o: l.o }); }); const l = land(t, t3 - 0.05); bt[1][0].at(XX[1], 835, { s: l.s, o: l.o }); tk.draw(seg(t, t4, t4 + 0.35, E.io2)).at(XX[1] + 108, 830);
}, -1, B + 1);
sc.done();
