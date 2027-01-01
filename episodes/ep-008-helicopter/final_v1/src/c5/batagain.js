// p54: like the bat that bumped against the ceiling in Iowa: the same room, the same two arrows
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-iowa-room", { w: 1980 }).at(960, 540);
const t1 = W(54, "the bat"), t2 = W(54, "bumped"), t3 = W(54, "the ceiling"), t4 = W(54, "in iowa"), lamp = V4.glow(G, "warm", 330), ty = H8.toy(G, 440), a = 440 * 0.43, X = 900, YC = 66 + a, b1 = H8.bow(G, H8.arc(0, -a, 230, 205, 335, 0.24).map((p) => [p[0], p[1] - 10]), { w: 13 }), b2 = H8.bow(G, H8.arc(0, a, 230, 25, 155, 0.24).map((p) => [p[0], p[1] + 12]), { w: 13, color: BLUE }), pop = V4.rings(G, "#FFF6DF", 2);
sc.date(A + 0.25, "Iowa, 1878");
sc.on((t) => {
  const c = track(t, [[A, [930, 560, 1.12]], [t2, [930, 470, 1.12], E.io2], [B, [940, 460, 1.16], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); lamp.at(1078, 625, 0.55 + 0.05 * Math.sin(t * 7), 1); const y = track(t, [[A, 660], [t1 + 0.1, 560, E.io2], [t2 + 0.02, YC, E.in2], [t2 + 0.36, YC + 62, E.out2], [t3 + 0.02, YC, E.in2], [t3 + 0.34, YC + 40, E.out2], [t4 + 0.05, YC, E.in2], [B, YC + 24, E.out2]]), x = X + 26 * Math.sin((t - A) * 1.6); ty.at(x, y, { r: 3 * Math.sin(t * 2.2) }).paint((t - A) * 0.9, { v: 0.9, wind: 0.7 });
  [b1, b2].forEach((b, i) => { b.g.setAttribute("transform", `translate(${f2(x)},${f2(y)})`); b.draw(seg(t, t1 - 0.15 + i * 0.12, t1 + 0.35 + i * 0.12, E.io2), 1 - (i ? 0 : seg(t, t2 - 0.35, t2 - 0.1))); }); pop(t, t2, x, 70, 110);
}, -1, B + 1);
sc.done();
