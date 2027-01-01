// p28: and sailors from Southeast Asia cross the whole ocean
const sc = COLD.open(PART, { date: "MORE THAN 1,000 YEARS AGO" }), CAM = sc.world(-1, B + 1); GPS.sky(CAM, "dawn"); const cl = V4.clouds(CAM, [[1, 300, 190, 340, 14, 0.7], [3, 1400, 130, 300, 11, 0.6]]), s0 = V4.sea(CAM, { x0: -200, x1: 2150, y: 640, rows: 2, wl: 110, amp: 7, step: 44, to: 1400, colors: ["#7DB3BE", "#68A3B1"] }), sh = V4.pic(CAM, "tr-outrigger", { h: 720, ax: 0.5, ay: 0.93 }), s1 = V4.sea(CAM, { x0: -200, x1: 2150, y: 870, rows: 4, wl: 170, amp: 15, step: 58, to: 1500, colors: ["#4B8E9E", "#3B7D8E", "#2E6C7D", "#245B6B"] });
sc.on((t) => { cl(t * 2); s0.paint(t * 1.2); sh.at(900 - 40 * (t - A), 912 + 12 * Math.sin(t * 1.5), { r: 3 * Math.sin(t * 1.3), sx: -1 }); s1.paint(t * 1.2); }, -1, B + 1);
sc.done();
