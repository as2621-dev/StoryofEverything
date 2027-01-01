// p6: or did they get it from people who lived there?
const sc = COLD.open(PART, { date: "ABOUT 300,000 YEARS AGO" }), CAM = sc.world(-1, B + 1); TR.bg(CAM, "tr-b-volcano"); const cl = V4.clouds(CAM, [[2, 500, 140, 360, 9, 0.7]]), g1 = TR.grass(CAM, { y: 985, h: 110, n: 230, seed: "me1" }), b = TR.still(CAM, 660, "earlyw", { ph: 2 }), M = TR.man(CAM, 690, "early"), g2 = TR.grass(CAM, { y: 1105, h: 140, n: 190, seed: "me2" }), H = 1015, tE = W(6, "lived there") + 0.1;
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.08, 1000, 660); cl(t); g1.paint(t, 0); g2.paint(t + 2, 0); const x = 740 - 250 * Math.max(0, tE - t); M.walk(x, H, x + 900, { a: 1 - seg(t, tE - 0.4, tE) }); b.at(1190, H, t, { dir: -1 }); }, -1, B + 1);
sc.done();
