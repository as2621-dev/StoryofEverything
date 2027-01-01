// p14: Kyiv, an evening in the 1890s. A mother tells her son about Leonardo and his flying machines; they come alive in the dark room
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-kyiv", { w: 1980 }).at(960, 540);
const t1 = W(14, "a mother"), t2 = W(14, "leonardo"), t3 = W(14, "his flying"), t4 = W(14, "the boy's name"), t5 = W(14, "igor"), lamp = V4.glow(G, "warm", 330), hl = COLD.halo(G, "#7FA9C6", 560), scw = H8.screw(G, { R: 170, y0: 62, w: 8 }), ft = H8.foot(G, 150), fl = SHOW.flapper(G, 400), tg = V4.tag(G, "Igor Sikorsky", { size: 60 }), dots = [...Array(20)].map((_, i) => { const r = Kit.rng("ky" + i); return [S("circle", { r: 2 + 3 * r(), fill: "#F4DDA0" }, G), 1040 + 800 * r(), 180 + 620 * r(), r() * 6]; });
sc.date(A + 0.4, "Kyiv, around 1897"); st.date.cur.style.color = "#F1E8D2";
sc.on((t) => {
  const c = track(t, [[A, [860, 560, 1.16]], [t1, [860, 560, 1.16]], [t2 + 0.5, [985, 530, 1.02], E.io2], [t4 - 0.1, [985, 530, 1.05], E.lin], [t4 + 0.8, [985, 575, 1.13], E.io2], [B, [985, 577, 1.16], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); lamp.at(92, 620, 0.6 + 0.06 * Math.sin(t * 7.3), 1);
  const a = land(t, t2 - 0.05, 0.6), b = land(t, t3 + 0.15, 0.6), y = 455 + 12 * Math.sin(t * 1.5); hl.at(1430, 470, 0.5 * seg(t, t2 - 0.1, t2 + 0.8), 1.1); scw.at(1185, y, { s: a.s, o: a.o }).paint((t - t2) * 0.75, {}); ft.at(1185, y + 62 * a.s, { s: a.s, o: a.o }); fl.at(1615, 420 + 26 * Math.sin(t * 2.6 + 1), { s: b.s, o: b.o, r: 4 * Math.sin(t * 1.3) }).paint(t);
  dots.forEach((d) => { d[0].setAttribute("cx", f2(d[1] + 16 * Math.sin(t * 0.8 + d[3]))); d[0].setAttribute("cy", f2(d[2] - 14 * (t - t2) + 10 * Math.sin(t + d[3]))); V4.op(d[0], seg(t, t2, t2 + 0.8) * (0.35 + 0.35 * Math.sin(t * 2.2 + d[3]))); });
  const l = land(t, t5); tg.at(1190, 860, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
