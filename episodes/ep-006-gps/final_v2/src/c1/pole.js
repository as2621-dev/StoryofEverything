// p6: a night at sea; the whole sky turns, and one star stands still
const sc = GPS.open(PART, { date: "300 years ago", theme: "navy" }), G0 = sc.world(-1, B + 1), PX = 1190, PY = 268, tOne = W(6, "one star"), tP = W(6, "pole star"); GPS.sky(G0, "night");
const R = Kit.rng("c1-pole"), L = []; for (let i = 0; i < 210; i++) L.push([46 + 1560 * Math.pow(R(), 0.72), R() * 360, i % 3]);
const TR = [0, 1, 2].map((k) => S("path", { fill: "none", stroke: "#BFD0DB", "stroke-width": [1.8, 2.4, 3.2][k], "stroke-linecap": "round" }, G0)), HD = [0, 1, 2].map((k) => S("path", { fill: "none", stroke: "#F7F2E4", "stroke-width": [3.4, 4.8, 6.6][k], "stroke-linecap": "round" }, G0));
const star = GPS.star(G0, 40), FAR = S("g", null, G0), s0 = V4.sea(FAR, { x0: -200, x1: 2120, y: 700, rows: 1, wl: 110, amp: 6, to: 1300, colors: ["#3C6076"] }), ship = V4.pic(FAR, "ship3", { w: 330, ax: 0.5, ay: 0.965 }), lamp = [V4.glow(FAR, "warm", 26), V4.glow(FAR, "warm", 20)], s1 = V4.sea(FAR, { x0: -200, x1: 2120, y: 716, rows: 4, wl: 150, amp: 8, step: 42, to: 1500, colors: ["#335469", "#2A475C", "#213A4E", "#1A2F42"] });
const DK = S("g", null, G0); GPS.deck(DK, 908, { c: ["#4F3A2C", "#3A2A20", "#6B4E38"], rail: 170 }); S("path", 
{ d: "M-70,150 L236,790 M-40,96 L300,790 M-60,360 L244,600 M-60,560 L282,730", stroke: "#2A211A", "stroke-width": 9, fill: "none", "stroke-linecap": "round" }, DK);
const man = V4.pic(DK, "sailor", { h: 640, ax: 0.42, ay: 0.985 }), tg = V4.tag(G0, "Pole Star", { size: 62 });
sc.on((t) => {
  const rot = -3.4 * (t - A), tail = 6 + 30 * seg(t, A, tP + 0.5, E.lin), d = ["", "", ""], h = ["", "", ""], D = Math.PI / 180;
  L.forEach(([r, a, k]) => { const a1 = (a + rot) * D, a0 = (a + rot + tail) * D, x1 = PX + r * Math.sin(a1), y1 = PY - r * Math.cos(a1), x0 = PX + r * Math.sin(a0), y0 = PY - r * Math.cos(a0); if (y1 > 740 && y0 > 740) return; d[k] += `M${f2(x0)},${f2(y0)} A${f2(r)},${f2(r)} 0 0 0 ${f2(x1)},${f2(y1)} `; h[k] += `M${f2(x1)},${f2(y1)}h0.01`; });
  TR.forEach((p, k) => { p.setAttribute("d", d[k]); p.setAttribute("opacity", f2([0.26, 0.34, 0.42][k])); }); HD.forEach((p, k) => p.setAttribute("d", h[k]));
  const up = seg(t, tOne - 0.1, tOne + 0.7, E.out3), l = land(t, tP - 0.05, 0.5); star.at(PX, PY, { s: 0.42 + 0.75 * up + 0.35 * seg(t, tP - 0.1, tP + 0.35, E.out3), t: t }); tg.at(PX, PY + 128, { s: l.s, o: l.o });
  s0.paint(t); s1.paint(t); const sx = 700 + 9 * (t - A), sy = 716 + 3 * Math.sin(t * 1.1); ship.at(sx, sy, { r: 1.2 * Math.sin(t * 0.8) }); lamp[0].at(sx - 146, sy - 62, 0.9 + 0.1 * Math.sin(t * 9), 1); lamp[1].at(sx + 108, sy - 44, 0.85, 1);
  DK.setAttribute("transform", `rotate(${f2(0.55 * Math.sin(t * 0.75))} 960 1000)`); man.at(452, 992, { r: 0.5 * Math.sin(t * 0.75 + 0.4) });
}, -1, B + 1);
sc.done();
