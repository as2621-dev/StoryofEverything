// p3: the cloth with the map of the world, and five small things. They fit in one hand; from each of them a red thread runs to the place it came from
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), CL = TR.cloth(G0), st = sc.st, t1 = W(3, "five small"), tH = W(3, "each of them fits") - 0.1, tL = W(3, "and each of them") - 0.05, tE = WE(3, "a long way") + 0.35;
const THg = S("g", null, G0), HG = S("g", null, G0), hand = V4.pic(HG, "tr-handdark", { w: 640, ax: 0.5, ay: 0 }), N5 = ["tr-stone", "tr-redbead", "tr-pepper", "tr-chili", "tr-rice"], SZ = [190, 220, 150, 250, 180], X = [330, 640, 960, 1280, 1590], PX = [-108, 46, -98, 62, -22], PY = [588, 570, 702, 672, 782], Y = 830;
const GOAL = [[-60, 300], [330, -60], [960, -60], [1580, -60], [1990, 330]], TH = GOAL.map((q, i) => { const w = [-40, 60, -70, -60, 40][i]; return TR.thread(THg, [[X[i], Y], [mix(X[i], q[0], 0.3) + w, mix(Y, q[1], 0.36)], [mix(X[i], q[0], 0.7) - w, mix(Y, q[1], 0.7)], q], 9); });
const O5 = N5.map((n, i) => V4.pic(G0, n, { w: SZ[i], shadow: true }));
sc.on((t) => {
  CL.view(960, 540, 1.0 + 0.03 * seg(t, A, B, E.sine)); const h = seg(t, tH - 0.15, tH + 0.5, E.out3) - seg(t, tL - 0.1, tL + 0.45, E.in2), hy = 1130 - 1060 * h; HG.setAttribute("transform", `translate(960,${f2(hy)})`);
  TH.forEach((q, i) => q.paint(0, seg(t, tL + 0.35 + i * 0.1, tE + i * 0.1, E.io2)));
  O5.forEach((o, i) => { const l = land(t, t1 + 0.05 + i * 0.22, 0.42), k = seg(t, tH + 0.05 + i * 0.05, tH + 0.55 + i * 0.05, E.io2) - seg(t, tL - 0.05 + i * 0.04, tL + 0.4 + i * 0.04, E.io2), x = mix(X[i], 960 + PX[i], k), y = mix(Y, 70 + PY[i], k); o.at(x, y - 40 * Math.sin(Math.PI * k), { s: l.s * mix(1, 0.58, k), o: l.o, r: [-6, 4, 0, 8, -10][i] + 2 * Math.sin(t * 1.2 + i) }); });
}, -1, B + 1);
sc.done();
