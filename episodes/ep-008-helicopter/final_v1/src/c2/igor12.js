// p14: 1901, he is twelve: a small helicopter with a rubber band. Now he wants one he can sit in
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); COLD.room(G, { wall: "#3E566B", floor: "#7A5642", y: 880, x0: -300, x1: 2220 });
const wn = S("g", { transform: "translate(250,360)" }, G); S("path", { d: V4.rr(-150, -200, 300, 400, 8), fill: H8.paper(G, "#8A6243"), filter: H8.lift(G) }, wn); [[-130, -180], [8, -180], [-130, 8], [8, 8]].forEach((q) => S("rect", { x: q[0], y: q[1], width: 122, height: 172, fill: H8.paper(G, "#A9CBD6") }, wn)); S("path", { d: "M-130,180 V96 C-90,60 -60,110 -8,84 V180 Z M8,180 V70 C50,96 90,50 130,92 V180 Z", fill: "#7E9A7A" }, wn);
const X = 640, Y = 1000, K = 0.74, sh = H8.shade(G), kd = V4.pic(G, "igor12", { h: 941 * K, ax: 0.42, ay: 0.985, shadow: true }), t1 = W(14, "1901"), t2 = W(14, "he was twelve"), t3 = W(14, "a small helicopter"), t4 = W(14, "a rubber band"), t5 = W(14, "now he wanted"), t6 = W(14, "one he could"), hl = COLD.halo(G, "#FFF1C9", 190);
G.insertBefore(hl.g, kd.g);
// the small one close up, on a card
const cd = S("g", null, G), cw = 620; S("path", { d: V4.rr(-cw / 2, -330, cw, 660, 12), fill: H8.paper(G, "#EFE6CF"), filter: H8.lift(G) }, cd); const ty = H8.toy(cd, 440), g1 = V4.tag(cd, "a rubber band", { size: 54, color: C.red }), ln = GPS.dim(cd, { color: C.ink, w: 5, tick: 0 });
const bb = GPS.bubble(G, 800, 660, -1), dr = SHOW.dream(bb.g, 440), g2 = V4.tag(G, "12 years old", { size: 56 });
sc.date(A + 0.35, "1901"); st.date.cur.style.color = "#F1E8D2";
sc.on((t) => {
  const c = track(t, [[A, [900, 560, 1.06]], [t3 - 0.3, [900, 560, 1.06]], [t3 + 0.6, [985, 545, 1.02], E.io2], [B, [985, 545, 1.05], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); kd.at(X, Y, { r: 0.6 * Math.sin(t * 1.9) }); sh.at(X, Y - 2, 120, 0.24, 15); hl.at(X + 118, Y - 0.86 * 941 * K, 0.8 * seg(t, t3 - 0.1, t3 + 0.4) * (1 - seg(t, t5, t5 + 0.4)), 1);
  const a = land(t, t3 + 0.05, 0.5), o = 1 - seg(t, t5 - 0.05, t5 + 0.25), v = Math.max(0, t - t4 - 0.25); V4.xf(cd, 1370, 480, { s: a.s * mix(0.7, 1, o), o: a.o * o }); ty.at(0, -20, { r: 4 * Math.sin(t * 1.4) }).paint(v * 1.5, { v: v > 0 ? 1.5 : 0, wind: seg(t, t4 - 0.3, t4 + 0.2) * (1 - 0.4 * clamp(v / 2, 0, 1)) }); const l = land(t, t4); ln.paint(16, -20, 118, 238, seg(t, t4, t4 + 0.25), 1); g1.at(118, 262, { s: l.s, o: l.o });
  const b = land(t, t5 + 0.15, 0.6); bb.at(1340, 790, { s: b.s, o: b.o }); dr.at(0, -70 + 6 * Math.sin(t * 2.2)).paint((t - t5) * 1.9, 1.9); const m = land(t, t2 + 0.1); g2.at(X - 330, 930, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
