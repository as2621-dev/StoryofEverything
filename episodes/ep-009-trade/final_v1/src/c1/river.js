// p8: two groups meet at a river. They don't speak the same language
const sc = COLD.open(PART, { date: "ABOUT 300,000 YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 1010; TR.bg(CAM, "tr-b-river"); const cl = V4.clouds(CAM, [[1, 420, 120, 330, 8, 0.7], [2, 1500, 160, 360, 6, 0.6]]);
const L = [["woman2", 600, 330], ["early", 690, 520]].map((q) => [TR.man(CAM, q[1], q[0]), q[2]]), R = [["man2", 650, 1580], ["fur", 670, 1370]].map((q) => [TR.man(CAM, q[1], q[0]), q[2]]), tE = W(8, "at a river") + 0.25, tS = W(8, "they don't") - 0.1;
const b1 = GPS.bubble(CAM, 330, 150, 1), g1 = TR.signs(b1.g, "aa", "#C03F27", 5, 1.1), b2 = GPS.bubble(CAM, 330, 150, -1), g2 = TR.signs(b2.g, "q7", "#1E6E8C", 5, 1.1); g1.at(0, -76); g2.at(0, -76);
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.06, 960, 660); cl(t); const d = 250 * Math.max(0, tE - t), a = 1 - seg(t, tE - 0.4, tE); L.forEach((q) => q[0].walk(q[1] - d, H, q[1] - d + 2000, { a })); R.forEach((q) => q[0].walk(q[1] + d, H, d + 700, { a, dir: -1 })); const u = land(t, tS), v = land(t, tS + 0.75); b1.at(560, 262, { s: u.s, o: u.o }); b2.at(1340, 282, { s: v.s, o: v.o }); }, -1, B + 1);
sc.done();
