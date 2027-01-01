// p56: and maybe one day one will even take you up Everest; a climber is still walking up
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PEAK.summit(st, G, { x0: -700, x1: 2700 });
const t1 = W(56, "maybe one"), t2 = W(56, "will even"), t3 = W(56, "take you"), t4 = W(56, "everest"), fl = PEAK.flags(G, [[560, 880], [745, 772]], { n: 6, h: 26, sag: 14 }), cl = H8.walk(G, ["climb-a", "climb-b"], { h: 170, step: 0.235, lean: 0.8, foot: [[0.5, 0.975], [0.46, 0.985]], shadow: true }), sh = H8.shade(G), m = H8.machine(G, "ecopter", { w: 700, ax: 0.4, ay: 0.985, blades: 1.2 }), du = H8.dust(G, { color: ["#FFFFFF", "#EEF4F4", "#DCE9EC"], n: 26, r: 10, up: 90, seed: "t6" }), g1 = V4.tag(G0, "maybe one day", { size: 62, color: BLUE });
const kid = V4.pic(S("g", null, m.mid), "mask-kid", { h: 10 }); V4.op(kid.g, 0); PEAK.crew(m, [[0.155, 0.27, 0.265, 0.6, "mask-kid", 0.5, 0.17, 250, true]]);
const ED = [[240, 1010], [470, 905], [640, 812], [760, 770]], edge = (x) => { let i = 1; while (i < ED.length - 1 && x > ED[i][0]) i++; const a = ED[i - 1], b = ED[i]; return mix(a[1], b[1], (x - a[0]) / (b[0] - a[0])); };
sc.on((t) => {
  const c = track(t, [[A, [1040, 520, 1.0]], [t2, [1020, 540, 1.06], E.lin], [t4 + 0.1, [960, 610, 1.3], E.io2], [B, [960, 610, 1.33], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); fl.paint(t, 1.1); const w = 40 * Math.floor(Math.max(0, t - A) / 0.44) + 20; cl.at(330, edge(330 + w) + 14, w, {});
  const u = seg(t, A - 0.5, t4 + 0.05, E.io2), f = 1 - u, x = 1010 + 980 * f, y = 768 - 300 * Math.sin(Math.PI * Math.pow(u, 0.8)) * (1 - u) + 420 * f * f + 5 * f * Math.sin(t * 3); sh.at(990, 772, 270, 0.24 * u * u, 16); m.at(x, y, { r: -5 * Math.sin(Math.PI * clamp(u * 1.05, 0, 1)) }).paint(0.95 * (t - A), { v: 0.95 }); du.paint(t * 1.3, 990, 770, 420, 0.6 * seg(t, t4 - 0.5, t4));
  const l = land(t, t1 - 0.03); g1.at(300, 110, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
