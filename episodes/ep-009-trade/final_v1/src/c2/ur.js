// p14: the city of Ur; archaeologists at work a hundred years ago
const sc = COLD.open(PART, { date: "ABOUT A HUNDRED YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 958; TR.bg(CAM, "tr-b-ur"); const cl = V4.clouds(CAM, [[2, 700, 130, 340, 8, 0.6]]), M = TR.man(CAM, 590, "worker"), dg = V4.pic(CAM, "tr-digger", { h: 430, ax: 0.5, ay: 0.985 }), tg = V4.tag(CAM, "Ur, in Mesopotamia", { size: 74, color: C.red, sub: "in the south of today's Iraq" });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.08, 1100, 620); cl(t); const w = 215 * (t - A), l = land(t, W(14, "ur") - 0.05); dg.at(1160 + 3 * Math.sin(t * 6), H, { r: 0.9 * Math.sin(t * 6) }); M.walk(250 + w, H - 34, w, { a: 1 }); tg.at(600, 222, { s: l.s, o: l.o }); }, -1, B + 1);
sc.done();
