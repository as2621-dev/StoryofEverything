// p47: so it can fly, but nobody can steer it: a tick and a cross
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.dunes(st, G, { y: 960 });
const t1 = W(47, "could fly"), t2 = W(47, "but nobody"), t3 = W(47, "steer it"), R = 270, a1 = FAR.disc(G, R, "#4A6272"), a2 = FAR.disc(G, R, "#CFE0E4"), X = [530, 1390], Y = 450; S("ellipse", { cx: 0, cy: 210, rx: 230, ry: 40, fill: "#D9CDB4" }, a1.in);
const m = H8.machine(a1.in, "marsheli", { w: 330, ax: 0.518, ay: 0.98 }), jy = FAR.stick(a2.in, 590), ok = H8.tick(G, 96), no = GPS.cross(G, 120), g1 = V4.tag(G, "it can fly", { size: 66, color: H8.GREEN }), g2 = V4.tag(G, "nobody can steer it", { size: 66, color: C.red });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); const a = land(t, A + 0.15), b = land(t, t2 - 0.25), l = land(t, t1 + 0.15), n = land(t, t3 - 0.1); a1.at(X[0], Y, { s: a.s, o: a.o }); a2.at(X[1], Y, { s: b.s, o: b.o }); m.at(14 * Math.sin(t * 1.4), 118 + 9 * Math.sin(t * 2.2), { r: 3 * Math.sin(t * 1.8) }).paint(t * 2.7, { v: 2.7 }); jy.at(-305, 185).paint(4.5 * Math.sin(t * 5.2) * (1 - seg(t, t3, t3 + 0.4)));
  ok.draw(seg(t, t1 + 0.05, t1 + 0.45)).at(X[0] + 205, Y - 190); no.at(X[1], Y, { u: seg(t, t3 - 0.05, t3 + 0.4) }); g1.at(X[0], Y + R + 92, { s: l.s, o: l.o }); g2.at(X[1], Y + R + 92, { s: n.s, o: n.o });
}, -1, B + 1);
sc.done();
