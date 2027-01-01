// p46: if it can fly in here, it can fly on Mars: the same thin air in both frames
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 960 });
const t1 = W(46, "fly in here"), t2 = W(46, "in here"), t3 = W(46, "it could fly on"), t4 = W(46, "on mars", 2), fr = [0, 1].map(() => GPS.frame(G, 790, 620)); V4.pic(fr[0].in, "pl-chamber", { w: 1500 }).at(-205, -20); PLACE.mars(st, fr[1].in, { x0: -430, x1: 430, y: 90, top: -360, seed: "sm" });
const gh = [["#FBF6E8", 0], ["#FFF9EA", 1]].map((q) => FAR.ghost(fr[q[1]].in, 330, q[0], { w: 8 })), dt = [0, 1].map((i) => FAR.dots(fr[i].in, { n: 3, x0: -320, x1: 320, y0: -230, y1: -60, r: 10, seed: "sm3", color: i ? "#3B7FB2" : "#A9D3EA" })), g = [V4.tag(G, "in here", { size: 72 }), V4.tag(G, "on Mars", { size: 72, color: C.red })], ar = H8.bow(G, [[906, 480], [1018, 480]], { w: 24 });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.04, E.lin]]) }); const a = [land(t, A + 0.1), land(t, t3 - 0.35)], T = [t1, t3 + 0.1]; fr.forEach((f, i) => { f.at(i ? 1450 : 470, 470, { s: a[i].s, o: a[i].o }); const u = seg(t, T[i] - 0.05, T[i] + 0.75, E.io2); gh[i].at(4 * Math.sin(t * 1.3) * u, 225 - 170 * u + 6 * Math.sin(t * 2.4) * u, { r: 1.4 * Math.sin(t * 1.9) * u }); dt[i].paint(t); });
  const l = land(t, t2 + 0.1), m = land(t, t4); g[0].at(470, 868, { s: l.s, o: l.o }); g[1].at(1450, 868, { s: m.s, o: m.o }); ar.draw(seg(t, t3 - 0.1, t3 + 0.25, E.io2));
}, -1, B + 1);
sc.done();
