// p18: so he loads his donkeys and sends them off
const sc = COLD.open(PART, { date: "AN OLD POEM" }), CAM = sc.world(-1, B + 1), H = 1020; TR.bg(CAM, "tr-b-pass", { w: 2300 }); const cl = V4.clouds(CAM, [[1, 500, 170, 330, 12, 0.6]]), D = [0, 1, 2].map(() => TR.BEASTS.donkey ? TR.beast(CAM, 470, "donkey") : V4.pic(CAM, "tr-donkey", { h: 430, ax: 0.5, ay: 0.985 })), M = TR.man(CAM, 640, "driver");
sc.on((t) => { cl(t); const w = 205 * (t - A + 0.4); D.forEach((d, i) => { const x = 1010 - i * 520 + w; if (d.walk) d.walk(x, H - 6 * i, w + i * 60, {}); else d.at(x, H - 6 * i, { r: 1.4 * Math.sin(w / 34 + i) }); }); M.walk(1390 + w, H, w, { a: 1 }); }, -1, B + 1);
sc.done();
