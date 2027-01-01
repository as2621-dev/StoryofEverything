// p33: so it flies: far away, over the hills in the evening
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), G1 = S("g", null, G0), G2 = S("g", null, G0), cam = V4.cam([[G, 0.35], [G1, 0.7], [G2, 1]]), o = { x0: -500, x1: 2600 }; PLACE.sky(st, G, "#F6DDA9", [["#F1CC97", 640, 0.6], ["#E9BC90", 480, 2.1], ["#D9AB93", 320, 3.3], ["#BE9A9A", 150, 4.4]], { x0: -500, x1: 2600, top: -200 }); GPS.sun(G, 96, {}).at(1420, 560);
PLACE.hill(G, o, 720, 70, "#C78F76", 1.7); PLACE.hill(G1, o, 790, 60, "#A97A5E", 0.3); PLACE.acacia(G1, 520, 830, 200); PLACE.acacia(G1, 1660, 822, 240); const sl = WILD.sling(G1, 620, { rw: 0.46 }); PLACE.hill(G2, o, 930, 30, "#7D6A47", 2.4); [[180, 960, 330], [1500, 965, 270]].forEach((q) => PLACE.acacia(G2, q[0], q[1], q[2])); const t1 = W(33, "it flies");
sc.on((t) => {
  const u = (t - A + 0.4) / (B - A + 0.8), x = mix(-160, 1500, u), y = 285 - 40 * Math.sin(Math.PI * u) + 7 * Math.sin(t * 2.2); cam({ x: mix(860, 1040, u), y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); sl.at(x, y, { r: 5 }).paint(t * 2.6, { v: 2.6 }); const s = sl.start(), th = -(11 + 2.5 * Math.sin(t * 2.3)) * Math.PI / 180, L = 170, px = s[0] + L * Math.sin(th), py = s[1] + L * Math.cos(th); sl.line(px, py, {}).rhino(px, py, { r: -th * 57 * 0.3 + 2 * Math.sin(t * 1.9) });
}, -1, B + 1);
sc.done();
