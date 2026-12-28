// p29: Sputnik comes nearer: a little higher; it flies away: a little lower
const sc = GPS.open(PART, { date: "October 1957", active: 3, theme: "navy" }), G0 = sc.world(-1, B + 1), tH = W(30, "higher"), tA = W(30, "flew away"), tL = W(30, "lower"), T0 = W(30, "when it") - 0.15, V = 196; GPS.sky(G0, "night"); const s1 = V4.stars(G0, "ps-a", 240, [0, 0, 1920, 760]);
const hill = S("path", { d: "M-100,800 C260,764 620,752 960,754 C1300,752 1680,764 2020,800 V1200 H-100 Z", fill: Kit.paperFill(sc.st.svg, "#2B3F45") }, G0), sq = GPS.squeeze(G0, { n: 15, every: 0.36, c: 285, w: 6 }), sp = GPS.sputnik(G0, 34), men = V4.pic(G0, "radio-men", { w: 380, ax: 0.5, ay: 1 }), tn = GPS.tone(G0, 1180, 200), hi = V4.txt(tn.g, "higher", { size: 54, fill: C.red }), lo = V4.txt(tn.g, "lower", { size: 54, fill: C.red });
const pos = (t) => { const x = 960 + V * (t - T0); return [x, 262 + 0.000075 * (x - 960) * (x - 960)]; };
sc.on((t) => {
  s1(t); sq.paint(t, pos, 0.85); const p = pos(t); sp.at(p[0], p[1], { r: 90 + 0.0086 * (p[0] - 960) }); men.at(960, 770); tn.at(960, 896); const u = clamp(0.5 + (t - T0) / 6.1, 0, 0.995); tn.paint(0, u, 9, 1); const a = land(t, tH), b = land(t, tL); hi.at(tn.x(0.14), 46, { s: a.s, o: a.o }); lo.at(tn.x(0.87), -10, { s: b.s, o: b.o }); V4.op(hill, 1);
}, -1, B + 1);
GPS.lit(sc, 3); // cut v3: the chapter's own icon stays lit
sc.done();
