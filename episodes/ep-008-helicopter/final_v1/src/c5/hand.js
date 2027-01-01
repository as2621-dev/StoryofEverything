// p49: in the chamber a hand on a joystick is not good enough: the stick moves, the helicopter answers too late and tips more and more
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), F = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-chamber", { w: 1920 }).at(960, 540);
const t1 = W(49, "a hand"), t2 = W(49, "joystick"), t3 = W(49, "not good"), t4 = W(49, "enough"), gl = V4.glow(G, "warm", 400), sh = H8.shade(G), m = H8.machine(G, "marsheli", { w: 330, ax: 0.518, ay: 0.98 }), jy = FAR.stick(F, 1080), no = GPS.cross(F, 150), g1 = V4.tag(F, "not good enough", { size: 70, color: C.red });
sc.on((t) => {
  const c = track(t, [[A, [1080, 560, 1.3]], [B, [1100, 556, 1.36], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); const am = 5 + 15 * seg(t, t1, t4 + 0.6, E.lin), w = 3.6, hd = Math.sin(t * w), he = am * Math.sin(t * w - 1.35), x = 1330 + 60 * Math.sin(t * w - 2.1) * am / 16, y = 660 + 10 * Math.sin(t * 2.3) + Math.abs(he) * 1.6; gl.at(x, y - 110, 0.36, 1); sh.at(x, 868, 130, 0.26, 14); m.at(x, y, { r: he }).paint(t * 2.7, { v: 2.7 });
  const u = seg(t, A - 0.1, A + 0.42, E.out3); jy.at(mix(-1250, -70, u), 1040).paint(4.6 * hd * (1 - seg(t, t4, t4 + 0.4))); const l = land(t, t4 - 0.1); no.at(836, 640, { u: seg(t, t3 - 0.05, t3 + 0.42) }); g1.at(960, 170, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
