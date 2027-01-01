// p15: whole workshops for beads. One of these cities is Harappa
const sc = COLD.open(PART, { date: "ABOUT 4,500 YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 1020; TR.bg(CAM, "tr-b-yard"); const a = V4.pic(CAM, "tr-driller", { h: 470, ax: 0.5, ay: 0.985 }), b = V4.pic(CAM, "tr-stringer", { h: 520, ax: 0.5, ay: 0.985 }), c = V4.pic(CAM, "tr-polisher", { h: 440, ax: 0.5, ay: 0.985 }), tg = V4.tag(CAM, "Harappa", { size: 104, color: C.red });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.08, 960, 720); const l = land(t, W(15, "harappa") - 0.05); c.at(330 + 2.5 * Math.sin(t * 5), H - 60, { sx: -1, r: 0.8 * Math.sin(t * 5) }); a.at(930, H, { r: 0.7 * Math.sin(t * 7) }); b.at(1540, H - 10, { r: 0.6 * Math.sin(t * 1.7) }); tg.at(960, 235, { s: l.s, o: l.o }); }, -1, B + 1);
sc.done();
