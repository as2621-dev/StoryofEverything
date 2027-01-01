// p0: Kenya, about 300,000 years ago. Somebody walks through the dry grass and picks up a black stone
const sc = COLD.open(PART, { date: "KENYA, ABOUT 300,000 YEARS AGO" }), CAM = sc.world(-1, B + 1), tP = W(0, "picks up"), X = 1130, H = 690, Y = 1010;
TR.bg(CAM, "tr-b-savanna"); const cl = V4.clouds(CAM, [[1, 380, 170, 380, 9, 0.7], [3, 1420, 110, 330, 7, 0.6]]), g1 = TR.grass(CAM, { y: 985, h: 120, n: 240, seed: "f1", cols: ["#CDB074", "#BD9A57", "#D9C088"] }), M = TR.man(CAM, H, "early"), P = V4.pic(CAM, "tr-earlypick", { h: H * 0.66, ax: 0.42, ay: 0.985 }), L = TR.man(CAM, H, "earlylook"), s = V4.pic(CAM, "tr-stone", { w: 74 }), g2 = TR.grass(CAM, { y: 1100, h: 150, n: 200, seed: "f2" });
sc.on((t) => {
  TR.push(CAM, t, A, B, 1, 1.07, 1000, 700); cl(t); g1.paint(t, 0); g2.paint(t + 2, 0); const x = X - 128 - 235 * Math.max(0, tP - 0.2 - t), w = x + 900, k = t < tP - 0.05 ? 0 : t < tP + 1.0 ? 1 : 2;
  M.walk(x, Y, w, { a: 1 - seg(t, tP - 0.6, tP - 0.2), o: k === 0 ? 1 : 0 }); P.at(X - 110, Y, { o: k === 1 ? 1 : 0 }); L.walk(X - 110, Y, 0, { a: 0, r: 0.6 * Math.sin(t * 1.4), o: k === 2 ? 1 : 0 }); s.at(X + 30, Y - 22, { r: -12, o: k === 0 ? 1 : 0 });
}, -1, B + 1);
sc.done();
