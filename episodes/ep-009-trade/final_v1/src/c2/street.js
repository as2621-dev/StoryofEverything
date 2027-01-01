// p15: brick houses, straight streets
const sc = COLD.open(PART, { date: "HARAPPA, ABOUT 4,500 YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 1010; TR.bg(CAM, "tr-b-harappa"); const M = TR.man(CAM, 640, "indusman"), bs = TR.beast && TR.BEASTS.goat ? TR.beast(CAM, 330, "goat") : null, g = bs ? null : V4.pic(CAM, "tr-goat", { h: 300, ax: 0.5, ay: 0.985 });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.05, 960, 640); const w = 235 * (t - A + 0.3); M.walk(430 + w, H, w, { a: 1 }); if (bs) bs.walk(1760 - w * 0.9, H + 20, w * 0.9, { dir: -1 }); else g.at(1660, H + 10, { sx: -1 }); }, -1, B + 1);
sc.done();
