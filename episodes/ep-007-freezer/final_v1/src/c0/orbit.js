// p0: the night side of the Earth, and China's space station above it
const sc = COLD.open(PART, { theme: "navy" }), st = sc.st, G0 = sc.world(-1, B + 1); GPS.sky(G0, "space"); const s1 = V4.stars(G0, "or-a", 420, [0, 0, 1920, 900]), s2 = SPACE.bigStars(G0, "or-b", 18, [60, 60, 1860, 640]), WD = S("g", null, G0); COLD.night(WD, { x: 960, y: 3570, r: 2700 });
const CAM = S("g", null, G0), gl = COLD.halo(CAM, "#6FB2EE", 560), sp = V4.pic(CAM, "tiangong", { w: 1120, ax: 0.5, ay: 0.5 }), tg = V4.tag(G0, "Tiangong", { size: 74, sub: "CHINA'S SPACE STATION" }), tH = W(0, "high above");
sc.on((t) => {
  s1(t); s2(t); WD.setAttribute("transform", `rotate(${f2(-0.9 * (t - A))} 960 3570)`); const u = seg(t, A - 0.5, A + 2.2, E.out3), z = seg(t, B - 1.25, B + 0.1, E.in2);
  CAM.setAttribute("transform", `translate(${f2(1010)},${f2(mix(560, 470, u))}) scale(${f2(1000 * (mix(0.86, 1, u) + 0.9 * z)) / 1000})`); gl.at(0, 0, 0.42, 1); sp.at(0, 0, { r: -2 + 0.8 * (t - A) }); const l = land(t, A + 0.35); tg.at(330, 905, { s: l.s, o: l.o * (1 - z) }); tH;
}, -1, B + 1);
sc.done();
