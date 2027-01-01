// p0: it is shiny and sharp. Then the ground around: only pale round stones
const sc = COLD.open(PART, { date: "KENYA, ABOUT 300,000 YEARS AGO" }), G0 = sc.world(-1, B + 1), tB = W(0, "but there") - 0.15, HA = S("g", null, G0), GR = S("g", null, G0);
S("rect", { x: -40, y: -40, width: 2000, height: 1160, fill: TR.paper(HA, "#E5C98F") }, HA); COLD.halo(HA, "#FFF4D2", 900).at(960, 640, 0.95, 1); const h = V4.pic(HA, "tr-handdark", { w: 740, ax: 0.5, ay: 0 }), s = V4.pic(HA, "tr-stone", { w: 440, shadow: true }), gl = [[-112, -122, 74], [62, -160, 90], [172, 46, 66], [-150, 0, 58]].map((q) => [TR.glint(HA, q[2]), q[0], q[1]]);
S("rect", { x: -40, y: -40, width: 2000, height: 1160, fill: TR.paper(GR, "#C9A66C") }, GR); TR.pebbles(GR, { n: 78, y0: 60, y1: 1060, r0: 34, r1: 74, seed: "sh", free: [960, 560, 250, 190] }); const s2 = V4.pic(GR, "tr-stone", { w: 330, shadow: true }), rg = V4.rings(GR, "#C03F27", 2);
sc.on((t) => {
  const u = seg(t, tB, tB + 0.55, E.io3), y = 12 * Math.sin(t * 1.3); HA.setAttribute("transform", `translate(0,${f2(-1120 * u)})`); GR.setAttribute("transform", `translate(0,${f2(1120 * (1 - u))})`);
  h.at(966, 40 + y + 240 * (1 - seg(t, A - 0.1, A + 0.6, E.out3))); s.at(952, 735 + y + 200 * (1 - seg(t, A - 0.1, A + 0.6, E.out3)), { r: -5 + 3 * Math.sin(t * 0.8), s: 1 + 0.03 * (t - A) }); gl.forEach((g, i) => g[0].at(952 + g[1], 735 + y + g[2], t, W(0, i < 2 ? "shiny" : "sharp") - 0.05 + (i % 2) * 0.35, 0.8));
  s2.at(960, 560, { r: 8, s: 1 + 0.04 * seg(t, tB, B, E.lin) }); GR.lastChild && rg(t, W(0, "stone like it"), 960, 560, 260);
}, -1, B + 1);
sc.done();
