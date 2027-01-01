// p58: and what they can't print, maybe they'll swap with their neighbors, as at the river long ago
const sc = COLD.open(PART, { date: "SOME DAY" }), CAM = sc.world(-1, B + 1), H = 985, tS = W(58, "swap") - 0.4; TR.bg(CAM, "tr-b-mars"); const a = TR.still(CAM, 720, "mars1"), b = TR.still(CAM, 740, "mars2", { ph: 2 });
sc.on((t) => { TR.push(CAM, t, A, B, 1.05, 1.15, 980, 660); const u = seg(t, tS, tS + 0.9, E.io2); a.at(mix(520, 700, u), H, t, { r: 1.2 * u }); b.at(mix(1440, 1250, u), H, t, { r: -1.2 * u }); }, -1, B + 1);
sc.done();
