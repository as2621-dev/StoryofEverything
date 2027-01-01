// p53: MiMi Aung tears up the speech; everybody cheers; the torn paper falls
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-first", { w: 1920 }).at(960, 540);
const t1 = W(53, "mimi aung"), t2 = W(53, "tore up"), sr = [0, 1].map((i) => FAR.scraps(G, 11, "scr" + i));
sc.on((t) => { const k = Math.exp(-6 * Math.max(0, t - t2)) * (t > t2 ? 1 : 0), c = track(t, [[A, [1010, 540, 1.62]], [t2 + 0.1, [1030, 548, 1.55], E.lin], [t2 + 1.0, [960, 540, 1.04], E.io2], [B, [960, 540, 1.02], E.lin]]); cam({ x: c[0] + 5 * k * Math.sin(t * 50), y: c[1], s: c[2] }); sr.forEach((s, i) => s.paint(t - t2 - 0.05 - i * 0.32, 1140, 560)); }, -1, B + 1);
sc.done();
