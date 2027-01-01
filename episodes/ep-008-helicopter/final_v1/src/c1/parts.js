// p9: the bat, big: cork, bamboo, paper; a twisted rubber band turns two paper screws, one this way, one that way (the approved drawing, moving)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.dunes(st, G0, { y: 950 });
const X = 960, Y = 548, ty = H8.toy(G0, 800, { R: 0.42 }), tC = W(9, "cork"), tB = W(9, "bamboo"), tP = W(9, "paper"), tR = W(9, "a twisted"), tT = W(9, "turned"), t1 = W(9, "one this"), t2 = W(9, "one that"), a = 800 * 0.43;
const LB = [["cork", tC, 1, [X + 46, Y - a * 0.73], [1400, 330]], ["bamboo", tB, -1, [X - 30, Y + 40], [520, 600]], ["paper", tP, -1, [X - 205, Y - a - 4], [470, 330]], ["a twisted rubber band", tR, 1, [X + 14, Y + 10], [1440, 560]]].map((q) => { const ln = GPS.dim(G0, { color: C.ink, w: 5, tick: 0 }), d = S("circle", { r: 9, fill: C.ink }, G0), tg = V4.tag(G0, q[0], { size: 58 }); return { q, ln, d, tg }; });
const b1 = H8.bow(G0, H8.arc(X, Y - a, 420, 212, 330, 0.24).map((p) => [p[0], p[1] - 14]), { w: 16 }), b2 = H8.bow(G0, H8.arc(X, Y + a, 420, 32, 148, 0.24).map((p) => [p[0], p[1] + 14]), { w: 16, color: BLUE }), g1 = V4.tag(G0, "one this way", { size: 54, color: C.red }), g2 = V4.tag(G0, "one that way", { size: 54, color: BLUE });
const tn = H8.turns([[tT - 0.05, 0], [tT + 0.7, 0.55], [B, 0.8]]);
sc.on((t) => {
  const l0 = seg(t, A - 0.1, A + 0.5, E.out3); ty.at(X, Y + 60 * (1 - l0), { s: mix(0.86, 1, l0) }).paint(tn(t) + 0.02, { v: tn.v(t), wind: seg(t, tR - 0.1, tR + 0.6, E.io2) * (1 - 0.35 * seg(t, tT, B, E.lin)) });
  LB.forEach((e) => { const l = land(t, e.q[1] - 0.04), s = e.q[2], x = e.q[4][0] - s * e.tg.w / 2, o = e.q[0] === "paper" ? 1 - seg(t, tT - 0.15, tT + 0.1) : 1; e.ln.paint(e.q[3][0], e.q[3][1], x + s * 6, e.q[4][1], seg(t, e.q[1], e.q[1] + 0.25), o); e.d.setAttribute("cx", e.q[3][0]); e.d.setAttribute("cy", e.q[3][1]); V4.op(e.d, l.o * o); e.tg.at(e.q[4][0], e.q[4][1], { s: l.s, o: l.o * o }); });
  b1.draw(seg(t, t1 - 0.05, t1 + 0.6, E.io2)); b2.draw(seg(t, t2 - 0.05, t2 + 0.6, E.io2)); const u = land(t, t1), v = land(t, t2); g1.at(1550, 190, { s: u.s, o: u.o }); g2.at(400, 905, { s: v.s, o: v.o });
}, -1, B + 1);
sc.done();
