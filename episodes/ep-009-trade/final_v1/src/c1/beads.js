// p10: the oldest are about 33,000 years old
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), tY = W(10, "thirty three"); S("rect", { x: -40, y: -40, width: 2000, height: 1160, fill: TR.paper(G0, "#7A5C41") }, G0); COLD.halo(G0, "#F3D9A8", 760).at(960, 450, 0.75, 1); const b = V4.pic(G0, "tr-bead1", { w: 560, shadow: true }), g = [[-150, -130, 80], [130, 60, 64]].map((q) => [TR.glint(G0, q[2]), q[0], q[1]]), tg = V4.tag(G0, "about 33,000 years old", { size: 84, color: C.red });
sc.on((t) => { const l = land(t, tY - 0.05); b.at(960, 440, { r: 10 * (t - A) - 12, s: 1 + 0.02 * (t - A) }); g.forEach((q, i) => q[0].at(960 + q[1], 440 + q[2], t, A + 0.6 + i * 0.9, 0.8)); tg.at(960, 850, { s: l.s, o: l.o, r: -1.5 }); }, -1, B + 1);
sc.done();
