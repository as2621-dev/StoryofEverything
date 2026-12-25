// p27: October 1957, the first satellite, and its beep
const sc = GPS.open(PART, { date: "October 1957", theme: "navy" }), G0 = sc.world(-1, B + 1), tP = W(28, "put the"), tF = W(28, "the first"), tS = W(28, "into space"), tN = W(28, "sputnik"), tB = W(28, "beeped"), D2 = Math.PI / 180; GPS.sky(G0, "space"); const s1 = V4.stars(G0, "sp-a", 340, [0, 0, 1920, 1080]), s2 = SPACE.bigStars(G0, "sp-b", 14, [60, 150, 1860, 520]), RW = 1750, CY = 690 + RW, G = V4.globe(G0, { r: RW, x: 960, y: CY, sea: "#3E7288", land: "#C6C694", res: "50m" });
const tr = S("path", { fill: "none", stroke: GPS.GOLD, "stroke-width": 7, "stroke-dasharray": "3 17", "stroke-linecap": "round" }, G0), pu = [0, 1, 2, 3].map(() => S("circle", { fill: "none", stroke: C.tealLight, "stroke-width": 9 }, G0)), sp = GPS.sputnik(G0, 46), tg = V4.tag(G0, "Sputnik", { size: 72 });
const RO = RW + 330, pos = (a) => { const up = 1 - Math.pow(1 - clamp((a + 25) / 16, 0, 1), 2.4), r = mix(RW - 60, RO, up); return [960 + r * Math.sin(a * D2), CY - r * Math.cos(a * D2)]; };
sc.on((t) => {
  s1(t); s2(t); G.look(58 + 1.6 * (t - A), -26, RW, 960, CY); const a = track(t, [[tP - 0.5, -25], [tS + 0.4, -8.6, E.out2], [B + 0.6, 7.4, E.lin]]), p = pos(a); let d = ""; for (let q = -25; q <= a; q += 0.3) { const z = pos(q); d += (d ? " L" : "M") + f2(z[0]) + "," + f2(z[1]); } tr.setAttribute("d", d || "M-99,-99"); V4.op(tr, 0.85);
  const tilt = Math.atan2(pos(a + 0.3)[1] - p[1], pos(a + 0.3)[0] - p[0]) / D2; sp.at(p[0], p[1], { r: 90 + tilt, o: seg(t, tP - 0.35, tP) }); const l = land(t, tN); tg.at(p[0] + 20, p[1] - 118, { s: l.s, o: l.o });
  pu.forEach((c, i) => { const t0 = tB + 0.02 + i * 0.2, u = clamp((t - t0) / 1.05, 0, 1), q = pos(track(t0, [[tP - 0.5, -25], [tS + 0.4, -8.6, E.out2], [B + 0.6, 7.4, E.lin]])); c.setAttribute("cx", f2(q[0])); c.setAttribute("cy", f2(q[1])); c.setAttribute("r", f2(50 + 520 * E.out2(u))); V4.op(c, u > 0 && u < 1 ? 0.95 * (1 - u) : 0); });
}, -1, B + 1);
sc.done();
