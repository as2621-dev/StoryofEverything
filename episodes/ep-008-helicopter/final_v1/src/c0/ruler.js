// p0: Milan. Leonardo swings the ruler (three drawings of him, one after the other), then the ruler seen from its end: tilted, the moving air pushes it up
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), K = 0.62, X = 330, Y = 946;
V4.pic(G, "pl-leo-room", { w: 1980, ax: 0, ay: 0 }).at(-30, -17);
const sh = H8.shade(G), sw = S("g", null, G), leo = H8.poses(G, ["leo-up", "leo-level", "leo-push"], { k: K, shadow: true, a: [[0.42, 0.985], [0.085, 0.985], [0.1, 0.985]] });
const tL = W(0, "leonardo"), tU = W(0, "straight up"), tS = W(0, "swung"), tH = W(0, "through"), tW = W(0, "when he tilted"), tT = W(0, "tilted"), tP = W(0, "pushed");
// the pale strokes that the ruler leaves in the air: round his shoulder, from over his head to straight in front of him
const SX = X + 66, SY = Y - 0.765 * 1203 * K, trail = [1, 0.86, 0.7].map((k, i) => { const P = []; for (let j = 0; j <= 30; j++) { const u = j / 30, a = mix(-104, 1, u) * Math.PI / 180, r = mix(216, 452, u) * k; P.push([SX + r * Math.cos(a), SY + r * Math.sin(a)]); } return [V4.path(P), S("path", { stroke: "#FFF9EA", "stroke-width": 12 - 3 * i, "stroke-linecap": "round", fill: "none" }, sw)]; });
const up = H8.bow(G, [[905, 850], [905, 150]], { w: 17 }), nm = V4.tag(G, "Leonardo da Vinci", { size: 50 }), wg = H8.wing(G0, { w: 860, h: 560 }), cap = V4.tag(G0, "the ruler, seen from its end", { size: 42 });
const hit = [tS, tH + 0.28, tT - 0.1]; // when the ruler is in front of him
sc.date(A + 0.25, "Milan, around 1489");
sc.on((t) => {
  const c = track(t, [[A, [1330, 390, 1.5]], [tL - 0.3, [960, 540, 1], E.io2], [B, [930, 560, 1.05], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] });
  const pose = t < tS ? 0 : t < tS + 0.7 ? 1 : t < hit[1] ? 0 : t < tP + 0.05 ? 1 : 2, kick = pose === 2 ? 2.6 * Math.exp(-3 * (t - tP)) * Math.cos(9 * (t - tP)) : 0; leo.show(pose).at(X, Y, { r: 0.35 * Math.sin(t * 1.5) - kick }); sh.at(X + 110, Y - 4, 240, 0.2, 20);
  trail.forEach((e, i) => { let a = 0, u = 0; hit.slice(0, 2).forEach((h) => { const v = (t - h + 0.14) / 0.42; if (v > 0 && v < 1.6) { u = v; a = 1 - seg(v, 0.8, 1.6); } }); const L = e[0].L; e[1].setAttribute("d", (a > 0 && e[0].part(L * clamp(u - 0.62 - 0.05 * i, 0, 1), L * clamp(u, 0, 1))) || "M-99,-99"); V4.op(e[1], 0.85 * a); });
  up.draw(seg(t, tU - 0.1, tU + 0.55, E.out2), 1 - seg(t, tS - 0.55, tS - 0.2)); const l = land(t, tL + 0.1); nm.at(X + 160, 1012, { s: l.s, o: l.o });
  // the card: first flat, then tilted
  const u = seg(t, tW - 0.35, tW + 0.25, E.out3); wg.at(mix(2420, 1400, u), 392, { o: u > 0 ? 1 : 0 }).paint(t, { tilt: 15 * seg(t, tT - 0.05, tT + 0.45, E.io2), down: seg(t, tP - 0.25, tP + 0.3), push: seg(t, tP, tP + 0.5, E.out2), up: 78 * seg(t, tP + 0.1, tP + 1.5, E.io2) }); const k = land(t, tW + 0.3); cap.at(1400, 716, { s: k.s, o: k.o });
}, -1, B + 1);
sc.done();
