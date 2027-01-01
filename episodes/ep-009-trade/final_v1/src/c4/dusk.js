// p38: but ships like these also carry people. One ship in the dusk, small and quiet
const sc = COLD.open(PART, {}), CAM = sc.world(-1, B + 1); GPS.sky(CAM, "dusk"); const s0 = V4.sea(CAM, { x0: -200, x1: 2150, y: 650, rows: 2, wl: 130, amp: 5, step: 48, to: 1400, colors: ["#8A6F86", "#725C78"] }), sh = GPS.shade(CAM, "tr-sailship", "#2B2436", { h: 330, ax: 0.5, ay: 0.93 }), s1 = V4.sea(CAM, { x0: -200, x1: 2150, y: 716, rows: 4, wl: 180, amp: 8, step: 58, to: 1500, colors: ["#5D4C68", "#4C3F5B", "#3D344D", "#30293F"] });
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.06, 1060, 660); s0.paint(t * 0.7); sh.at(1150 - 16 * (t - A), 738 + 4 * Math.sin(t * 1.1), { r: 1.1 * Math.sin(t * 0.9), sx: -1 }); s1.paint(t * 0.7); }, -1, B + 1);
sc.done();
