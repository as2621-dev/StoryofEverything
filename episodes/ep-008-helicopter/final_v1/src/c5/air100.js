// p45: on Mars the air is about a hundred times thinner than ours: two equal boxes, a hundred dots and one dot
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), hr = GPS.half(G0, 960, 1940, "none"), hl = GPS.half(G0, -20, 960, "right"), OL = { x0: -100, x1: 1000, top: -300 };
PLACE.mars(st, hr.in, { x0: 900, x1: 2000, y: 760, top: -300, seed: "a100" }); PLACE.sky(st, hl.in, "#F3EAD0", [["#E2E8DB", 700, 0.4], ["#C4DADD", 520, 1.7], ["#A3C5D3", 330, 3], ["#86B0C7", 140, 4.2]], OL); PLACE.hill(hl.in, OL, 742, 22, "#A9BFA6", 1.2); PLACE.hill(hl.in, OL, 830, 14, "#8FA868", 3.1);
const t1 = W(45, "a hundred"), t2 = W(45, "thinner"), t3 = W(45, "than ours"), b1 = H8.box(hl.in, 600, 600, 100, { seed: "e100", r: 13 }), b2 = H8.box(hr.in, 600, 600, 100, { seed: "m101", r: 13 }), g1 = V4.tag(G0, "Earth", { size: 76, color: BLUE }), g2 = V4.tag(G0, "Mars", { size: 76, color: C.red });
sc.on((t) => {
  const a = land(t, A + 0.12), b = land(t, A + 0.24), k = 1 + 0.045 * Math.sin(Math.PI * seg(t, t3 - 0.05, t3 + 0.5, E.lin)), n = 1 + 99 * (1 - seg(t, t1 - 0.05, t2 + 0.35, E.io2)); b1.at(480, 505, { s: a.s * k, o: a.o }).paint(t, 100); b2.at(1440, 505, { s: b.s, o: b.o }).paint(t, n);
  const l = land(t, W(45, "on mars")), m = land(t, t3); g2.at(1440, 910, { s: l.s, o: l.o }); g1.at(480, 910, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
