// p28: the pepper travels on to Rome
const sc = COLD.open(PART, { date: "ROME, ABOUT 1,900 YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 972; TR.bg(CAM, "tr-b-rome", { w: 2500, x: 900, y: 471 }); const a = TR.still(CAM, 700, "seller"), b = TR.still(CAM, 660, "buyer", { ph: 2 });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.06, 960, 640); a.at(640, H, t); b.at(1120, H, t); }, -1, B + 1);
sc.done();
