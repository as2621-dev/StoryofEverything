// p1: only the cloud is cold; the cabinet is as warm as the room, and the air round it is full of fast red dots
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), CAM = S("g", null, G0), t1 = W(1, "the cloud was"), tn = W(1, "not the cabinet"); COLD.station(CAM); const gas = COLD.gas(CAM, { n: 74, r: 7, seed: "room", box: [380, 170, 1540, 950] }), c = COLD.cabinet(CAM, 830), cl = COLD.cloud(c.in, { n: 60, r: 7.5, seed: "box" }), tc = V4.tag(G0, "cold", { size: 78, color: "#1F62B4" }), th = V4.tag(G0, "not cold", { size: 78, color: COLD.RED }), ar = S("path", { fill: "none", stroke: "#1F62B4", "stroke-width": 9, "stroke-linecap": "round" }, G0), Y = 968, wy = Y - 0.59 * 830;
sc.on((t) => {
  const s = 1.55 + 0.04 * (t - A) / (B - A), h = seg(t, tn - 0.15, tn + 0.35), l = land(t, t1 - 0.05), m = land(t, tn); CAM.setAttribute("transform", `translate(960,540) scale(${f2(s * 1000) / 1000}) translate(-960,${f2(-(wy + 60))})`); c.at(960, Y).warm(h); gas.paint(t * 330, 0.95, { o: h }); cl.paint(t, 0, 0, 62 * (1 + 0.05 * Math.sin(t * 1.6)), 0.03, { glow: 0.9 * (1 + 0.15 * h), s: 0.85 });
  tc.at(330, 330, { s: l.s, o: l.o }); const u = seg(t, t1 + 0.05, t1 + 0.4, E.io2); ar.setAttribute("d", `M462,342 L${f2(mix(462, 850, u))},${f2(mix(342, 436, u))}`); V4.op(ar, u > 0.02 ? 1 : 0); th.at(1560, 800, { s: m.s, o: m.o });
}, -1, B + 1);
sc.done();
