// p33: on its way to a new home: the truck drives through the picture and leaves the rhino in the green
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.field(st, G, { x0: -500, x1: 2500, y: 760, top: -300 }); [[190, 830, 420], [560, 815, 300], [1480, 822, 360]].forEach((q) => PLACE.acacia(G, q[0], q[1], q[2])); [[330, 900, 120], [1700, 905, 150]].forEach((q) => WILD.bush(G, q[0], q[1], q[2]));
const t1 = W(33, "a new home"), sh = [0, 1].map(() => H8.shade(G)), rh = V4.pic(G, "rhino", { w: 560, ax: 0.5, ay: 0.985, shadow: true }), tr = MORE.truck(G, "truck-now", 900), du = H8.dust(G, { color: ["#C8BE8A", "#B3AE78"], n: 18, r: 11, up: 70, seed: "ho" }), gr = PLACE.grass(G, { x0: -100, x1: 2100, y: 985, dy: 80, n: 76, h: 42 }), ok = H8.tick(G, 86), XR = 960;
sc.on((t) => {
  cam({ x: 960, y: 550, s: track(t, [[A, 1.0], [B, 1.06, E.lin]]) }); const x = mix(-140, 2350, seg(t, A - 0.25, t1 + 0.35, E.io2)), on = x + 330 >= XR ? 1 : 0; tr.at(x, 1000, x + 800); sh[0].at(x + 450, 998, 430, 0.24, 20); du.paint(t, x - 20, 1000, 190, 0.7); rh.at(XR, 955, { o: on, r: 0.5 * Math.sin(t * 1.5) }); sh[1].at(XR, 953, 240, 0.2 * on, 16); gr.paint(t, 0.2, 0); ok.draw(seg(t, t1 + 0.4, t1 + 0.8)).at(XR + 330, 560);
}, -1, B + 1);
sc.done();
