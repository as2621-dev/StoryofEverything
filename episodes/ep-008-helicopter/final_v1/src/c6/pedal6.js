// p55: he pedals and goes up, eleven feet high, with nothing but his legs
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); NEXT.hall(st, G, { x0: -300, x1: 2220, y: 600 });
const t1 = W(55, "he pedaled"), t2 = W(55, "he went up"), t3 = W(55, "eleven"), t4 = W(55, "high"), t5 = W(55, "with nothing"), t6 = W(55, "his legs"), Y = 740, UP = 121, sh = [0, 1, 2, 3].map(() => H8.shade(G, { color: "#3C5230" })), at = NEXT.atlas(G), dm = GPS.dim(G, { color: "#C7402B", w: 7, tick: 24 }), g1 = V4.tag(G, "11 feet", { size: 64, color: C.red }), rg = H8.ring(G, 23, { w: 2.4 }), tn = H8.turns([[A, 0.03], [t1, 0.05], [t2 + 0.2, 0.17], [B, 0.17]]), pd = H8.turns([[t1 - 0.25, 0], [t1 + 0.25, 1.3], [t2 + 0.4, 1.8], [B, 1.8]]);
sc.on((t) => {
  const h = UP * seg(t, t2 - 0.05, t4 + 0.1, E.io2) + 2.5 * Math.sin(t * 1.7) * seg(t, t4, t4 + 0.5), c = track(t, [[A, [962, 700, 4.6]], [t2 - 0.35, [962, 702, 4.9], E.lin], [t2 + 0.45, [960, 640, 1.06], E.io2], [t5 - 0.15, [960, 632, 1.1], E.lin], [t5 + 0.6, [958, Y - UP - 26, 5.4], E.io2], [B, [958, Y - UP - 26, 5.7], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] });
  sh.forEach((s, i) => s.at(960 + (i % 2 ? 1 : -1) * (i < 2 ? 451 : 485), Y + (i < 2 ? -107 : 107), (i < 2 ? 330 : 350) * (1 - 0.1 * h / UP), 0.13 - 0.03 * h / UP, i < 2 ? 62 : 70)); at.at(960, Y).paint(tn(t) + 0.03 * A, { v: tn.v(t), load: seg(t, t2 - 0.3, t2 + 0.3), pedal: pd(t) + 0.1, up: h });
  const o = 1 - seg(t, t5 - 0.05, t5 + 0.2); dm.paint(1016, Y, 1016, Y - h, seg(t, t2 + 0.2, t2 + 0.5), o); const l = land(t, t3 - 0.02); g1.at(960, Y + 66, { s: l.s, o: l.o * o }); rg.draw(seg(t, t6 - 0.15, t6 + 0.35, E.io2)).at(957, Y - h - 17);
}, -1, B + 1);
sc.done();
