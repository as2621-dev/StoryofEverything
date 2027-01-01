// p9: the oldest toys of this kind come from China: a stick with blades that flies out of the hands
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.field(st, G, { kind: "spring", x0: -200, x1: 2120, y: 800, top: -300 });
[[1500, 850, 620], [1790, 880, 520], [230, 850, 480]].forEach((q) => PLACE.tree(G, q[0], q[1], q[2], { c: "#E3A9A6", c2: "#EFC3BC", trunk: "#6B4A38", blossom: "#FBE8E2" }));
const cl = V4.clouds(G, [[1, 700, 210, 420, 8, 0.8], [2, 1250, 130, 340, 5, 0.7]]), t2 = W(9, "china"), kd = V4.pic(G, "kid-china", { h: 660, ax: 0.42, ay: 0.985, shadow: true }), sh = H8.shade(G), X = 640, Y = 1000;
const st1 = S("g", null, G), bk = S("g", null, st1); S("path", { d: "M-5,0 H5 V190 H-5 Z", fill: "#C9A25C" }, st1); const ro = H8.rotor(st1, { R: 120, n: 2, k: 0.15, w: 30, shape: "paddle", pitch: 14, twist: 14, color: "#E3C27C", under: "#B98F4B", back: bk, disk: 0.3, diskColor: "#F0DCA6" }), tg = V4.tag(G0, "China", { size: 92, color: C.red, sub: "LONG BEFORE LEONARDO" });
const pt = [...Array(14)].map((_, i) => { const r = Kit.rng("pt" + i); return [S("ellipse", { rx: 9, ry: 5, fill: i % 2 ? "#F3CFC9" : "#E9B0AC" }, G), 1100 + 900 * r(), r(), 60 + 60 * r(), r() * 6]; });
const tn = H8.turns([[A, 2.4], [B, 3]]);
sc.on((t) => {
  const c = track(t, [[A, [900, 560, 1.12]], [B, [960, 500, 1.02], E.io2]]); cam({ x: c[0], y: c[1], s: c[2] }); cl(t); kd.at(X, Y, { r: 0.7 * Math.sin(t * 2.2) }); sh.at(X, Y - 2, 150, 0.2, 16);
  const u = seg(t, A + 0.35, t2 + 1.1, E.io2), x = X + 178 + 210 * u, y = Y - 640 - 230 * u + 8 * Math.sin(t * 4); V4.xf(st1, x, y, { r: 5 * Math.sin(t * 2.7) + 4 }); ro.paint(tn(t), { v: 3, cone: 0, droop: 0 });
  pt.forEach((p) => { const v = ((t * 0.16 + p[2]) % 1); V4.xf(p[0], p[1] - 260 * v + 30 * Math.sin(v * 9 + p[4]), 420 + 560 * v, { r: 400 * v, o: Math.min(1, 6 * v, 6 * (1 - v)) }); }); const l = land(t, t2 - 0.03); tg.at(1310, 560, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
