// p2: what will we trade when some of us live on other planets? A swap on Mars
const sc = COLD.open(PART, {}), CAM = sc.world(-1, B + 1); TR.bg(CAM, "tr-b-mars"); const a = TR.still(CAM, 690, "mars1"), b = TR.still(CAM, 710, "mars2", { ph: 2 }), H = 1030;
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.09, 960, 640); const u = seg(t, A - 0.3, A + 1.3, E.out2); a.at(mix(340, 600, u), H, t); b.at(mix(1400, 1125, u), H, t); }, -1, B + 1);
sc.done();
