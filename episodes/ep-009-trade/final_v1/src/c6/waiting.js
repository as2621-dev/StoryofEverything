// p57: NASA is still waiting: the empty jar on the gray ground
const sc = COLD.open(PART, { theme: "navy", date: "TODAY" }), CAM = sc.world(-1, B + 1); const s1 = V4.stars(CAM, "wt1", 190, [0, 0, 1920, 760]), gl = V4.globe(CAM, { sea: "#4B93B4", land: "#E3D8B6" }); TR.moonland(CAM, 720, { free: [960, 330], seed: "do" }); const J = S("g", null, CAM), jar = COLD.jar(J, 300, 420, "#B9D3DC"), g = TR.glint(CAM, 80);
sc.on((t) => { TR.push(CAM, t, A, B, 1.02, 1.1, 960, 760); s1(t); gl.look(20 + 22 * (t - A), 12, 130, 1470 + 20 * (t - A), 400); if (jar.fill) jar.fill(0, t); V4.xf(J, 960, 940, {}); g.at(890, 640, t, A + 0.8, 0.8); }, -1, B + 1);
sc.done();
