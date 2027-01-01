// p16: an archaeologist tried to drill such a bead the old way; an hour goes by
const sc = COLD.open(PART, { date: "TODAY" }), CAM = sc.world(-1, B + 1); COLD.room(CAM, { wall: "#D9CDB0", floor: "#A98A61", y: 860 }); const m = V4.pic(CAM, "tr-drillnow", { h: 760, ax: 0.5, ay: 0.985 }), ck = GPS.clock(CAM, 200, { num: "arabic" }), tH = W(16, "the old way");
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.06, 900, 700); m.at(700 + 2 * Math.sin(t * 8), 1035, { r: 0.7 * Math.sin(t * 8) }); const u = seg(t, tH - 0.6, B + 0.05, E.lin); ck.at(1420, 420); ck.set(600 + 60 * u, 0); }, -1, B + 1);
sc.done();
