// p46: the dot gets smaller: at sixteen feet the phone knows the house. The street is drawn in feet
const sc = GPS.open(PART, { date: "", active: 4 }), G0 = sc.world(-1, B + 1), tG = W(47, "the dot gets"), tS = W(47, "smaller"), t16 = W(47, "sixteen feet"), tP = W(47, "your phone"), tH = W(47, "which house"), tY = W(47, "you are at"), SR = GPS.street(G0), H = SR.houses.filter((h) => h[1] > 20 && h[1] < 45 && h[0] > -90 && h[0] < 60).sort((a, b) => Math.abs(a[0] + a[2] / 2) - Math.abs(b[0] + b[2] / 2))[0], hx = H[0] + H[2] / 2, hy = H[1] + H[3] / 2;
const v = `M${f2(H[0])},${f2(H[1])} v${f2(H[3])} h${f2(H[2])} v${f2(-H[3])} Z`, dk = S("path", { d: `M-700,-600 h1400 v1200 h-1400 Z ${v}`, "fill-rule": "evenodd", fill: "#13263A" }, SR.g), lit = S("path", { d: v, fill: "#FFE9A8", "fill-opacity": 0.32, stroke: "#FFFDF4", "stroke-width": 2.2, "stroke-linejoin": "round" }, SR.g), OV = S("g", null, G0), d = GPS.dot(OV, { fill: 0.3 }), dm = GPS.dim(d.g, { w: 9 }), tg = V4.tag(OV, "16 feet", { size: 84, color: C.red }); d.g.insertBefore(d.g.lastChild, d.core);
sc.on((t) => {
  const k = Math.exp(track(t, [[A, Math.log(2.6)], [tG, Math.log(2.75)], [t16 + 0.2, Math.log(9.4), E.io2], [B, Math.log(9.9)]])), r = track(t, [[tG, 90], [tS + 0.2, 60, E.io2], [t16 + 0.1, 16, E.io2]]), X = 960, Y = 560; SR.at(X, Y, hx, hy, k); d.at(X, Y, { s: 1.15, r: r * k, t: t }); const a = seg(t, t16 - 0.25, t16 + 0.3, E.io2), l = land(t, t16 + 0.05); dm.paint(0, 0, r * k, 0, a); tg.at(X + r * k + 206, Y, { s: l.s, o: l.o });
  const q = seg(t, tH - 0.3, tH + 0.25, E.io2); V4.op(dk, 0.5 * q); V4.op(lit, q * (0.85 + 0.15 * Math.sin(t * 4))); tP; tY;
}, -1, B + 1);
GPS.lit(sc, 4); // cut v3: the chapter's own icon stays lit
sc.done();
