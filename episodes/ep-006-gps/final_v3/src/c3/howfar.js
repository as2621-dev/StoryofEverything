// p21, cut v3 (notes of 2026-12-28), shot 31: the radio tower stands on its concrete foot on the headland, its wires are anchored in the grass. Clouds, gulls, sea and smoke move, the steamer sails on and rocks a little.
// "a radio signal": waves leave the top of the tower and reach her aerial. "how far": the line runs from the tower to the ship, never from the land, and then the signal runs along it
const sc = GPS.open(PART, { date: "", active: 2 }), G0 = sc.world(-1, B + 1), tR = W(22, "radio signal"), tF = W(22, "how far"), tC = W(22, "it has come"), CO = GPS.coast(G0, { t0: A, x: 1392, v: 27 }), [TX, TY] = CO.tip, t0 = tR - 0.12, SP = 900, LY = 648;
const ring = Array.from({ length: 8 }, () => S("circle", { fill: "none", stroke: "#1F8A86", "stroke-width": 10, cx: TX, cy: TY }, CO.sky)), gT = V4.glow(G0, "teal", 120), gS = V4.glow(G0, "teal", 95), hit = [0, 1].map(() => S("circle", { fill: "none", stroke: "#1F8A86", "stroke-width": 6 }, G0)), ln = GPS.span(G0), pk = S("g", null, G0), tg = V4.tag(G0, "how far?", { size: 92, color: C.red });
S("circle", { r: 25, fill: "#1F8A86", stroke: "#FFFDF4", "stroke-width": 7 }, pk); const pa = S("path", { fill: "none", stroke: "#1F8A86", "stroke-width": 8, "stroke-linecap": "round", d: "M40,-26 A44,44 0 0 1 40,26 M58,-40 A66,66 0 0 1 58,40" }, pk);
sc.on((t) => {
  CO.paint(t); const v = CO.ship(t), D = Math.hypot(v.top[0] - TX, v.top[1] - TY), ta = t0 + D / SP;
  ring.forEach((c, i) => { const r = (t - t0 - 0.3 * i) * SP; c.setAttribute("r", f2(Math.max(1, r))); V4.op(c, r > 8 ? 0.95 * Math.min(1, r / 70) * clamp(1.25 - r / (D * 1.12), 0, 1) : 0); }); gT.at(TX, TY, seg(t, t0 - 0.25, t0) * (0.8 + 0.2 * Math.sin(t * 9)), 1);
  // the waves reach the ship: her aerial answers
  gS.at(v.top[0], v.top[1], seg(t, ta, ta + 0.12) * (0.7 + 0.25 * Math.sin((t - ta) * 9)), 1); hit.forEach((c, i) => { const u = ((t - ta - 0.3 * i) % 0.6) / 0.6; c.setAttribute("cx", f2(v.top[0])); c.setAttribute("cy", f2(v.top[1])); c.setAttribute("r", f2(10 + 58 * Math.max(0, u))); V4.op(c, t > ta + 0.3 * i ? 0.9 * (1 - u) : 0); });
  const u = seg(t, tF - 0.22, tC + 0.02, E.io2), l = land(t, tF + 0.12), X1 = v.at(LY), p = seg(t, tC + 0.02, tC + 0.85, E.sine); ln.paint(TX, LY, X1, LY, u); tg.at((TX + X1) / 2, LY - 98, { s: l.s, o: l.o });
  V4.xf(pk, mix(TX, X1, p), LY, { s: 1, o: win(t, tC, tC + 1.0, 0.1, 0.16) }); void pa;
}, -1, B + 1);
GPS.lit(sc, 2); GPS.lit2(sc, 1, -1, B + 2); // the chapter's own icon and the clock
sc.done();
