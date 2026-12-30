// p0: the cabinet, as big as a big fridge; then in through its window: a tiny cloud of atoms
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), CAM = S("g", null, G0), tF = W(0, "the size of"), tN = W(0, "in november"), tI = W(0, "what they"), tC = W(0, "a tiny cloud"); COLD.station(CAM);
const c = COLD.cabinet(CAM, 830), fr = V4.pic(CAM, "fridge", { h: 830, ax: 0.5, ay: 0.985, shadow: true }), dm = GPS.dim(CAM, { color: C.red, w: 6, tick: 0, dash: "2 17" }), cl = COLD.cloud(c.in, { n: 54, r: 7.5, seed: "box" }), Y = 968; sc.date(tN, "November 2026");
sc.on((t) => {
  const i = seg(t, tF - 0.35, tF + 0.3, E.io3), o = seg(t, tN - 0.5, tN + 0.2, E.io3), k = i - o, z = seg(t, tI - 0.1, tC + 0.25, E.io3), s = mix(1.06 + 0.05 * seg(t, A, tI), 3.5, z), wy = Y - 0.59 * 830;
  c.at(960 - 235 * k, Y); fr.at(mix(2320, 1230, i) + 1100 * o, Y); dm.paint(960 - 235 * k - 215, Y - 836, 1230 + 215, Y - 836, seg(t, tF + 0.3, tF + 0.75, E.io2), 1 - seg(t, tN - 0.5, tN - 0.3)); const x = 960, y = mix(540, wy, z); CAM.setAttribute("transform", `translate(960,540) scale(${f2(s * 1000) / 1000}) translate(${f2(-x)},${f2(-y)})`);
  const l = land(t, tC - 0.12, 0.6), b = 1 + 0.06 * Math.sin(t * 1.6); cl.paint(t, 0, 0, 34 * l.s * b, 0.03 + 0.5 * (1 - seg(t, tC - 0.1, tC + 1.1)), { o: l.o, glow: 0.75, s: 0.62 });
}, -1, B + 1);
sc.done();
