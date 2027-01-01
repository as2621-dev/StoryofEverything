// p31: but the net ends at the great oceans. What is behind them?
const sc = COLD.open(PART, {}), CAM = sc.world(-1, B + 1); TR.bg(CAM, "tr-b-edge"); const cl = V4.clouds(CAM, [[2, 1300, 170, 360, 9, 0.6]]), se = V4.sea(CAM, { x0: -300, x1: 2150, y: 800, rows: 3, wl: 170, amp: 13, step: 62, to: 1500, colors: ["#6D8E9C", "#5B7E8D", "#4A6D7D"] }), k = TR.still(CAM, 300, "oceanchild");
sc.on((t) => { TR.push(CAM, t, A, B, 1.12, 1, 700, 520); cl(t); se.paint(t); k.at(560, 560, t); }, -1, B + 1);
sc.done();
