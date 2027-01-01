// p11: their own bats, each one bigger: the brothers run past and there it stands. They thought: the bigger, the higher (dotted). It was the other way round
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.field(st, G, { x0: -200, x1: 2120, y: 760, top: -200 }); PLACE.tree(G, 120, 800, 430); PLACE.tree(G, 330, 780, 300, { c: "#86A268" });
const t1 = W(11, "their own"), t2 = W(11, "each one"), t3 = W(11, "bigger than"), t4 = W(11, "a bigger bat"), t6 = W(11, "instead"), t7 = W(11, "the bigger the bat"), t8 = W(11, "the less"), Y = 985, HH = [130, 215, 335, 500], XX = [690, 905, 1200, 1610], TL = [t1 - 0.1, t2 - 0.05, t3 - 0.05, W(11, "the last") - 0.05];
const br = H8.poses(G, ["bro-run-b", "bro-run-mid"], { h: 470, a: [[0.55, 0.985], [0.5379, 0.984]], shadow: true }), RUN = [[A - 0.4, [-560, 0]], ...XX.map((x, i) => [TL[i] + 0.14, [x + 30, 0]]), [TL[3] + 1.35, [2420, 0]]], sh = [0, 1, 2, 3, 4].map(() => H8.shade(G)), gr = PLACE.grass(G, { x0: -100, x1: 2020, y: 985, dy: 80, n: 64, h: 32 });
const HOPE = [150, 270, 400, 540].map((h, i) => { const y = Y - HH[i] - 26; return H8.bow(G, [[XX[i], y], [XX[i], Math.max(178, y - h)]], { w: 13 }); }), TY = HH.map((h) => H8.toy(G, h)), FLY = [600, 330, 110, 0];
HOPE.forEach((e) => { [...e.g.children][0].setAttribute("stroke-dasharray", "3 30"); });
const TN = HH.map((_, i) => { const s0 = t7 - 0.35 + i * 0.32, v = i < 3 ? 2.8 : 2.1; return H8.turns([[s0, 0], [s0 + 0.5, v], [B + 1, v]]); });
sc.on((t) => {
  const c = track(t, [[A, [980, 560, 1.06]], [t4 - 0.2, [980, 540, 1.0], E.io2], [B, [980, 540, 1.03], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] });
  const go = t < TL[3] + 1.3, x = go ? spline(t, RUN)[0] : 2420, n = x / 66, j = Math.abs(Math.sin(Math.PI * n)) * 18; V4.op(br.g, go ? 1 : 0); br.show(Math.abs(Math.floor(n)) % 2).at(x, Y - j, { r: 1.1 * Math.sin(n * 1.5) }); sh[4].at(x, Y, 170, go ? 0.18 : 0, 14);
  TY.forEach((e, i) => {
    const l = land(t, TL[i], 0.45), s0 = t7 - 0.35 + i * 0.32, v = (i < 3 ? 2.8 : 2.1) * seg(t, s0, s0 + 0.5), up = FLY[i] * seg(t, s0 + 0.3, s0 + 0.3 + [1.6, 1.5, 1.2, 1][i], E.io2) * (i === 0 ? 1 : 1 - seg(t, s0 + 1.75, s0 + 2.8, E.in2)), rat = i === 3 ? 6 * Math.sin(t * 31) * win(t, s0 + 0.2, B, 0.3, 0.5) : 0;
    e.at(XX[i] + rat, Y - HH[i] / 2 - 8 - Math.max(0, up) - 0.8 * Math.abs(rat), { s: l.s, o: l.o, r: rat * 0.9 + (up > 5 ? 3 * Math.sin(t * 5 + i) : 0) }).paint(TN[i](t), { v, wind: 0.95 }); sh[i].at(XX[i], Y, HH[i] * 0.36 * (1 - Math.max(0, up) / 900), 0.2 * l.o * (1 - Math.max(0, up) / 800), HH[i] * 0.05);
    HOPE[i].draw(seg(t, t4 + 0.05 + i * 0.3, t4 + 0.6 + i * 0.3, E.io2), 1 - seg(t, t6 - 0.05, t6 + 0.35));
  }); gr.paint(t, 0.3 * seg(t, t7, t8), 1200);
}, -1, B + 1);
sc.done();
