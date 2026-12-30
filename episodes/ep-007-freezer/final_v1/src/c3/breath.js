// p33: what is in the air: a breath in the light of the lamp turns into dots, and about one in five is oxygen
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), ST = COLD.stairs(G0), kid = COLD.kid(ST.g, 250), p = ST.pos(33), t0 = W(33, "because"), t2 = W(33, "a mix"), t3 = W(33, "a fifth"), t4 = W(33, "oxygen"), t5 = W(33, "your body"), MX = 540, MY = 468, GS = COLD.GAS;
const hl = COLD.halo(G0, "#F3DDA8", 640), mi = COLD.mist(G0, { n: 16, wide: 16, rise: 30, drift: 760, r0: 16, r1: 140, speed: 0.22, seed: "br" }), hc = COLD.halo(G0, "#F0B23C", 170), N = 96, D = COLD.dots(G0, N, 15), r = Kit.rng("breath"), P = [], tg = V4.tag(G0, "oxygen", { size: 96, sub: "ONE FIFTH OF THE AIR" });
while (P.length < N) { const a = r() * 6.283, q = Math.sqrt(r()), x = 1240 + 560 * q * Math.cos(a), y = 470 + 300 * q * Math.sin(a); if (!P.some((z) => Math.hypot(z[0] - x, z[1] - y) < 44)) P.push([x, y, r(), r() * 6.28, 0.6 + 0.8 * r()]); }
sc.on((t) => {
  ST.at(p[0], p[1] - 125, 2.5, 430, 660); kid.at(p[0], p[1], { dir: 1, pose: "b", t }); hl.at(1180, 480, 0.3 * seg(t, t0, t0 + 1.5), 1); mi.paint(t, MX, MY, 0.36 * win(t, t0 - 0.1, t2 + 0.5, 0.4, 0.9)); const lit = seg(t, t3 - 0.1, t3 + 0.35), gone = seg(t, t5 - 0.15, t5 + 0.9);
  P.forEach((q, i) => { const k = i % 5 === 2 ? "o" : i === 8 ? "a" : "n", u = seg(t, t0 - 0.1 + q[2] * 1.1, t0 + 1.4 + q[2] * 1.1, E.out2), c = seg(t, t2 - 0.1 + q[2] * 0.5, t2 + 0.15 + q[2] * 0.5), w = k === "o" ? seg(t, t5 - 0.2 + q[2] * 0.55, t5 + 0.6 + q[2] * 0.55, E.in2) : 0, x = mix(MX, q[0] + 16 * Math.sin(t * q[4] + q[3]), u), y = mix(MY, q[1] + 14 * Math.cos(t * 0.9 * q[4] + q[3]), u); D.put(i, mix(x, 506, w), mix(y, MY, w), COLD.blend("#F1F6F7", GS[k], c), k === "o" ? (1 + 0.7 * lit) * (1 - 0.5 * w) : 1, u < 0.02 || w >= 1 ? 0 : k === "o" ? 1 : 1 - 0.55 * lit); });
  hc.at(446, 590, 0.9 * gone * (0.8 + 0.2 * Math.sin(t * 4)), 1); const l = land(t, t4); tg.at(1190, 884, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
