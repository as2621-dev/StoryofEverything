// p3: we fly on Mars, but up Mount Everest you still walk
const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-everest", { w: 2060, flip: true }).at(960, 540);
const t1 = W(3, "we can fly"), t2 = W(3, "why do you"), t3 = W(3, "still have"), t4 = W(3, "walk to"), t5 = W(3, "mount everest"), cl = H8.walk(G, ["climb-a", "climb-b"], { h: 300, step: 0.235, lean: 0.8, foot: [[0.5, 0.975], [0.46, 0.985]], shadow: true });
const fr = GPS.frame(G0, 560, 380), tg = V4.tag(G0, "Mount Everest", { size: 64, color: C.red, point: "down" }); PLACE.mars(st, fr.in, { x0: -290, x1: 290, y: 70, top: -260 }); const m = H8.machine(fr.in, "marsheli", { w: 240, ax: 0.518, ay: 0.98 }), sh = H8.shade(fr.in, { color: "#4A1F12" });
// the edge of the white slope, from below up to the right
const ED = [[700, 860], [850, 838], [950, 818], [1000, 785], [1100, 722], [1200, 668], [1300, 630], [1400, 580], [1500, 500], [1600, 410]], edge = (x) => { let i = 1; while (i < ED.length - 1 && x > ED[i][0]) i++; const a = ED[i - 1], b = ED[i]; return mix(a[1], b[1], (x - a[0]) / (b[0] - a[0])); };
const way = (t) => 70.5 * Math.floor(Math.max(0, t - t3 + 0.35) / 0.4) + 70.5 * 0.5;
sc.on((t) => {
  const c = track(t, [[A, [960, 540, 1]], [B, [1000, 560, 1.07], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); const w = way(t), x0 = 960, x = x0 + w; cl.at(x0, edge(x) + 26, w, {});
  const u = land(t, A + 0.12, 0.5), v = 1 - seg(t, t2 - 0.12, t2 + 0.2, E.in2); fr.at(470, 330, { s: u.s * mix(0.4, 1, v), o: u.o * v, r: -2 }); const h = 60 + 14 * Math.sin(t * 1.4); sh.at(0, 122, 90, 0.3, 12); m.at(0, 122 - h).paint(t * 2.7, { v: 2.7 }); const l = land(t, t5 - 0.05); tg.at(662, 88, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
