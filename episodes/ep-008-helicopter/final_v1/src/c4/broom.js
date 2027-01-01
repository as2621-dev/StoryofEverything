// p42: like a broom that you balance on your hand: the hand always runs under it
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 1000 });
const t1 = W(42, "a broom"), t2 = W(42, "you balance"), hd = V4.pic(G, "hand-open", { w: 900, ax: 0.43, ay: 0.42, shadow: true }), br = PEAK.broom(G, 720), ar = [1, -1].map((s) => H8.bow(G, [[s * 60, 0], [s * 235, 0]], { w: 20, color: "#2E6A9E" }));
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); const w = 3.1, th = 13 * Math.sin((t - t1) * w) * (0.8 + 0.2 * Math.sin(t * 1.3)), x = 930 + 150 * Math.sin((t - t1) * w - 0.55), y = 850 - 8 * Math.abs(Math.sin((t - t1) * w)); hd.at(x, y, { r: 0.12 * th }); br.at(x, y + 4, { r: th }); const v = Math.cos((t - t1) * w - 0.55); ar.forEach((b, i) => { b.g.setAttribute("transform", `translate(${f2(x - 40)},1002)`); b.draw(clamp(((i ? -1 : 1) * v - 0.25) / 0.6, 0, 1) * (t > t2 - 0.1 ? 1 : 0)); });
}, -1, B + 1);
sc.done();
