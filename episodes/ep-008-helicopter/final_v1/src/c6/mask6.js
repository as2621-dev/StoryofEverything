// p56: "Bring a mask."
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), BG = S("g", { transform: "translate(-640,-560) scale(1.7)" }, G); PEAK.summit(st, BG, { x0: -400, x1: 2400, top: -100 });
const t1 = W(56, "bring"), t2 = W(56, "a mask"), fl = PEAK.flags(G, [[-60, 470], [700, 560]], { n: 9, h: 60, sag: 50 }), kd = V4.pic(G, "mask-kid", { h: 1500, ax: 0.5, ay: 0.2, shadow: true }), rg = H8.ring(G, 128, { w: 15 });
sc.on((t) => { cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [t2 + 0.3, 1.07, E.io2], [B, 1.1, E.lin]]) }); fl.paint(t, 1.2); const b = 4 * Math.sin(t * 2); kd.at(980, 560 + b, { r: 1.2 * Math.sin(t * 1.4) }); rg.draw(seg(t, t2 - 0.1, t2 + 0.4, E.io2)).at(914, 582 + b); }, -1, B + 1);
sc.done();
