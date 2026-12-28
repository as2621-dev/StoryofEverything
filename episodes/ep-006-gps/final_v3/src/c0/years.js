// p3: the question; then the year runs back three hundred years and the circle round the dot swells over a sea; and four ways to tell the time
const sc = GPS.open(PART, { date: "", reasons: false }), st = sc.st, Q = W(3, "how does your phone"), Y0 = W(3, "about three hundred") - 0.25, Y1 = WE(3, "three hundred years") + 0.25, TD = W(3, "that dot"), T1 = W(3, "almost every step"), T4 = WE(3, "telling the time better");
const X0 = sc.world(-1, B + 1), MW = S("g", null, X0), mp = V4.map(MW, { center: [-7.2, 49.5], scale: 10500, k: 22, edge: 4 }), at = mp.P([-7.2, 49.55]), MI = 10500 / 3959 / Math.cos(49.55 * Math.PI / 180), R60 = 60 * MI; const cam = V4.cam([[MW, 1]], [0, 0]);
const P1 = S("g", null, X0); S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: Kit.paperFill(st.svg, "#E7DEC8") }, P1); const ph = GPS.phone(P1, 1120), SR = GPS.street(ph.screen); SR.at(0, 0, 0, 25, 1.35);
const OV = S("g", null, X0), veil = S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "#EFE6CF" }, OV), d = GPS.dot(OV), qm = V4.txt(OV, "?", { size: 560, fill: C.red }), yr = V4.txt(OV, "2026", { size: 180, halo: "#EFE6CF", hw: 20 });
const row = [320, 725, 1105, 1548], hg = GPS.hourglass(OV, 420), tcG = S("g", null, OV), tc = V4.pic(tcG, "tall-clock", { h: 620, ax: 0.5, ay: 0.5 }), tcF = GPS.clock(tcG, 44, { w: 1.02, rim: "#D9C28E" }), pd = S("g", null, tcG), wa = GPS.watch(OV, 140), sG = S("g", null, OV), sa = GPS.sat(sG, 460), sc4 = GPS.clock(sG, 62, { num: "ticks", rim: "#8D6A2C", sec: true }); sc4.at(0, 0);
V4.draw(pd, [{ d: "M-2.5,0 H2.5 V176 H-2.5 Z", fill: "#C9A24E", flat: true }, { circle: [0, 186, 25], fill: "#D9B25C", flat: true }]); tcF.at((145 - 144) * 620 / 1011, (165 - 505.5) * 620 / 1011);
sc.on((t) => {
  const out = seg(t, Y0 - 0.1, Y0 + 0.7, E.in3), y = seg(t, Y0, Y1, E.io2), yo = win(t, Y0 - 0.1, T1 + 0.25, 0.25, 0.35);
  V4.op(P1, out < 1 ? 1 : 0); ph.at(760, 560, { s: 1 }); P1.setAttribute("transform", `translate(0,${f2(1150 * out)})`); cam({ x: at[0] + mix(200, 0, y), y: at[1] - 20 + 0 * t, s: mix(1.5, 1, y) });
  const l = land(t, Q, 0.45); qm.at(1330, 745, { s: l.s, o: l.o * (1 - seg(t, Y0 - 0.15, Y0 + 0.15)) }); const small = seg(t, T1 - 0.35, T1 + 0.35, E.io2);
  d.at(mix(760, 960, y), 560, { r: mix(24, R60, y) * (1 - small), s: mix(0.62, 1.2, y) * (1 - small), t: t, o: 1 - small }); yr.set(String(Math.round(mix(2026, 1707, y)))).at(960, 208, { o: yo }); V4.op(veil, 0.72 * small);
  [[hg, 0], [tcG, 1], [wa, 2], [sG, 3]].forEach(([g, i]) => { const w = mix(T1 - 0.05, T4 - 0.95, i / 3), q = land(t, w, 0.45), X = row[i], Yy = 590 + (i === 1 ? -6 : i === 2 ? 34 : 0), k = { s: q.s, o: q.o }; if (g.at) g.at(X, Yy, k); else V4.xf(g, X, Yy, k); });
  hg.paint(clamp((t - T1) / 9 + 0.2, 0, 1)); tcF.set(608 + t); pd.setAttribute("transform", `translate(0,${f2((350 - 505.5) * 620 / 1011)}) rotate(${f2(7.5 * Math.sin(t * Math.PI))})`); wa.set(312 + t, 0); sc4.set(730 + t, t * 1.0 * 6 / 6);
}, -1, B + 1);
sc.done();
