// p11: the bead is a promise
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1); S("rect", { x: -40, y: -40, width: 2000, height: 1160, fill: TR.paper(G0, "#7A5C41") }, G0); COLD.halo(G0, "#F3D9A8", 800).at(960, 540, 0.8, 1); const b = V4.pic(G0, "tr-bead1", { w: 640, shadow: true }), g = TR.glint(G0, 90);
sc.on((t) => { b.at(960, 540, { r: 12 * (t - A), s: 1 + 0.03 * (t - A) }); g.at(790, 390, t, W(11, "promise") - 0.1, 0.9); }, -1, B + 1);
sc.done();
