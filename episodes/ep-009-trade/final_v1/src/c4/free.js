// p41: until he can buy himself free. He walks out of the gate, upright
const sc = COLD.open(PART, { date: "NEW ENGLAND, 1765" }), CAM = sc.world(-1, B + 1), H = 1030, tF = W(41, "himself free"); TR.bg(CAM, "tr-b-farmspring"); const cl = V4.clouds(CAM, [[2, 900, 150, 340, 9, 0.7]]), M = TR.man(CAM, 760, "venturefree"), g = TR.grass(CAM, { y: 1098, h: 66, n: 170, cols: ["#8FA65A", "#7F984E", "#A0B56A"], seed: "fr" });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.09, 900, 640); cl(t); const w = 175 * (t - A + 0.6); M.walk(1130 - w * 0.98, H, w, { dir: -1 }); g.paint(t, 0, 0.7); }, -1, B + 1);
sc.done();
