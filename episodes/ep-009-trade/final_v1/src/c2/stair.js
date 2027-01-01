// p14: they open graves that are 4,500 years old: a stair leads down to a small room with a chest
const sc = COLD.open(PART, { date: "ABOUT A HUNDRED YEARS AGO" }), CAM = sc.world(-1, B + 1), tY = W(14, "forty five"); TR.bg(CAM, "tr-b-stair"); const dk = S("rect", { x: -40, y: -40, width: 2000, height: 1160, fill: "#120C08", opacity: 0.35 }, CAM), gl = COLD.halo(CAM, "#FFD88A", 420), tg = V4.tag(CAM, "4,500 years old", { size: 84, color: C.red });
sc.on((t) => { TR.push(CAM, t, A, B, 1.02, 1.3, 1250, 760); const u = seg(t, A, B - 0.6, E.io2), l = land(t, tY - 0.05); gl.at(mix(420, 1180, u), mix(300, 720, u), 0.8 + 0.06 * Math.sin(t * 13), 1); tg.at(1130, 330, { s: l.s, o: l.o }); }, -1, B + 1);
sc.done();
