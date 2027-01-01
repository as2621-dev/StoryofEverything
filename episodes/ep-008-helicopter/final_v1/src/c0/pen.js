// p1: the page. His pen draws the screw of cloth, then the people who push it; "It will rise high"; then how to test it
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0, { pen: true }), pen = H8.penhand(pg.g, 640);
const tC = WE(1, "cloth"), tP = W(1, "pushed"), tQ = WE(1, "people"), q1 = W(1, "it will rise"), q2 = W(1, "rise"), q3 = W(1, "high"), qE = WE(1, "he wrote"), tA = W(1, "he also wrote"), tT = WE(1, "to test it");
const w1 = V4.words(pg.over, [["It", q1], ["will", W(1, "will rise")]], { x: 560, y: -120, size: 104, italic: true, fill: H8.INK }), w2 = V4.words(pg.over, [["rise", q2], ["high.", q3]], { x: 560, y: -8, size: 104, italic: true, fill: H8.INK });
const ink = (t) => track(t, [[A + 0.35, 0], [tC + 0.35, 0.63, E.io2], [tP - 0.25, 0.63], [tQ + 0.25, 1, E.io2]]);
// where the pen is on the page (its own places when it does not draw)
const way = (t) => track(t, [[tQ + 0.25, pg.pen(1)], [q1 - 0.1, [470, -130], E.io2], [q2 - 0.06, [640, -120]], [q2 + 0.02, [470, -20]], [q3 + 0.35, [690, -14]], [qE + 0.2, [760, 60], E.io2], [tA - 0.05, [724, 372], E.io2], [tA + 0.75, [422, 372], E.lin], [tA + 0.9, [724, 410]], [tT + 0.1, [600, 410], E.lin], [B, [640, 470]]]);
sc.date(A + 0.4, "Milan, around 1489");
sc.on((t) => {
  const c = track(t, [[A, [-28, -150, 1.18]], [tP - 0.2, [-28, -90, 1.24], E.lin], [tQ, [-28, 190, 1.32], E.io2], [q1 - 0.05, [330, 0, 1.08], E.io2], [qE + 0.2, [330, 0, 1.12], E.lin], [tA + 0.2, [370, 62, 1.06], E.io2], [B, [376, 70, 1.08], E.lin]]), i = ink(t), draw = t < tQ + 0.25, d = draw ? pg.pen(i) : way(t), busy = (draw && i > 0 && i < 1 && !(t > tC + 0.35 && t < tP - 0.25)) || (t > q1 && t < q3 + 0.35) || (t > tA && t < tT), z = busy ? 5 : 1.5;
  pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] }).paint(t, { ink: i, note: [0, clamp((t - tA) / (tT - tA + 0.1), 0, 1)] }); w1.paint(t); w2.paint(t);
  const u = seg(t, A - 0.1, A + 0.35, E.out3); pen.at(d[0] + z * Math.sin(t * 31) + 700 * (1 - u), d[1] + z * Math.sin(t * 23 + 1) + 500 * (1 - u), { r: 2.2 * Math.sin(t * 7) });
}, -1, B + 1);
sc.done();
