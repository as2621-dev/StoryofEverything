// p60: the box from the beginning
const sc = COLD.open(PART), G0 = sc.world(-1, B + 1), CAM = S("g", null, G0), t1 = W(60, "the box"); COLD.station(CAM); const c = COLD.cabinet(CAM, 830), cl = COLD.cloud(c.in, { n: 54, r: 7.5, seed: "box" }), Y = 968;
sc.on((t) => { c.at(960, Y); const s = mix(1.04, 1.16, seg(t, A, B, E.io2)); CAM.setAttribute("transform", `translate(960,540) scale(${f2(s * 1000) / 1000}) translate(-960,-540)`); cl.paint(t, 0, 0, 34 * (1 + 0.05 * Math.sin(t * 1.6)), 0.04, { glow: 0.85, s: 0.62 }); t1; }, -1, B + 1);
sc.done();
