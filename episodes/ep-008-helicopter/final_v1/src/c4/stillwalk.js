// p39: so you still have to walk: the climbers of the opening, step by step up the snow
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-everest", { w: 2060, flip: true }).at(960, 540);
const t1 = W(39, "have to walk"), cl = [0, 1, 2].map(() => H8.walk(G, ["climb-a", "climb-b"], { h: 250, step: 0.235, lean: 0.8, foot: [[0.5, 0.975], [0.46, 0.985]], shadow: true })), g1 = V4.tag(G, "you still walk", { size: 60 }), ED = [[500, 890], [700, 860], [850, 838], [950, 818], [1000, 785], [1100, 722], [1200, 668], [1300, 630], [1400, 580], [1500, 500], [1600, 410], [1800, 260]], edge = (x) => { let i = 1; while (i < ED.length - 1 && x > ED[i][0]) i++; const a = ED[i - 1], b = ED[i]; return mix(a[1], b[1], (x - a[0]) / (b[0] - a[0])); };
sc.on((t) => {
  const c = track(t, [[A, [1010, 590, 1.24]], [B, [1080, 560, 1.32], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); cl.forEach((k, i) => { const w = 58.75 * (Math.floor((t - A) / 0.42 + i * 0.33) + 0.5), x0 = 1050 - i * 210; k.at(x0, edge(x0 + w) + 24, w, {}); }); const l = land(t, t1); g1.at(960, 330, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
