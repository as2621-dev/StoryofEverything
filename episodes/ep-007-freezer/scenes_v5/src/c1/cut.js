// rough blocks: one man saws, one pulls a block out of the water; behind them the horses take the blocks to the harbor
const p = "the men cut", sc = COLD.open(PART), G0 = sc.world(-1, B + 1), CAM = S("g", null, G0), tR = W(p, "rough blocks"); COLD.pond(CAM, { y: 540 }); const sn = PANELS.snow(S("g", { transform: "translate(960,0)" }, CAM), 80, "cu"), tm = LIFE.team(CAM, 268, { ice: true }), H = COLD.hole(CAM, 860, 138), BL = [[250, 176, "x1"], [214, 190, "x2"], [230, 160, "x3"]].map((q) => COLD.ice(CAM, q[0], q[1], { rough: true, seed: q[2] }));
const sa = LIFE.sawyer(CAM, 600, { who: "b", head: "head-2" }), fl = COLD.ice(CAM, 190, 74, { rough: true, seed: "x4", flat: true }), cb = LIFE.catchBlock(CAM, 262, 214, { seed: "x5" }), pu = LIFE.puller(CAM, 590, { who: "a" }), br = LIFE.breath(CAM, 1.4);
sc.on((t) => {
  sn(t); const s = t - A, v = 236 * s; tm.at(-330 + v, 730, v + 60); BL[0].at(1720, 872); BL[1].at(1880, 888); BL[2].at(1800, 730, { s: 0.9 }); H.at(860, 990); sa.at(230, 984, t); fl.at(690, 1000 + 4 * Math.sin(t * 1.7), { r: 1.6 * Math.sin(t * 1.1) }); br.paint(t, 332, 470, 1);
  const u = seg(t, A + 0.15, B - 0.1, E.io2), x = mix(1500, 1752, u), way = -(x - 1500); pu.at(x, 1010, way, { dir: -1, hold: cb.paint(t, u, { edge: 1252, y: 996, side: 1, far: 8, to: [x - 195, 700] }), lean: -10 - 4 * Math.sin(Math.PI * u) });
}, -1, B + 1);
sc.done();
