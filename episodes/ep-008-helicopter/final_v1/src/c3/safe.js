// p30: the pilot flies him to the beach like that, hanging on the line
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), OV = S("g", null, G0), t1 = W(30, "flew him"), t2 = W(30, "the beach"), t3 = W(30, "like that"); PLACE.storm(st, G, { x0: -600, x1: 4600, top: -500 });
const wv = PLACE.waves(G, { x0: -600, x1: 4600, y: 850, rows: 4, step: 62, wl: 330, amp: 30 }), rn = GPS.rain(OV, { n: 110, seed: "sf", color: "#E6EDEE" }); S("path", { d: "M2650,1300 C2720,1000 2840,900 3010,872 C3200,842 3700,836 4600,830 V1300 Z", fill: H8.paper(G, "#CDBB93"), filter: H8.lift(G) }, G); S("path", { d: "M2820,1300 C2900,1080 3060,985 3300,962 C3600,936 4000,934 4600,930 V1300 Z", fill: H8.paper(G, "#BDA87C") }, G);
[[3330, 852, 420], [3480, 850, 330], [3660, 846, 460]].forEach((q) => PLACE.tree(G, q[0], q[1], q[2], { c: "#5F7A5C", c2: "#6F8A66", trunk: "#5B4636" })); const pp = V4.pic(G, "blanket-1", { h: 118, ax: 0.5, ay: 0.985, shadow: true }), h = STORM.hoist(G, 700, { mh: 0.19 }), ta = A - 0.5, tb = B + 0.5, X = (t) => mix(300, 3020, E.io2(clamp((t - ta) / (tb - ta), 0, 1)));
sc.on((t) => {
  const x = X(t), v = (X(t + 0.05) - X(t - 0.05)) / 0.1; cam({ x: x + 120, y: 540, s: 1.0 }); wv.paint(t * 1.7); rn.paint(t, 0.5, { vx: -900, vy: 1500 }); pp.at(3150, 975, { r: 0.8 * Math.sin(t * 2) });
  const y = 215 + 8 * Math.sin(t * 2.4); h.at(x, y, { r: 7 * clamp(v / 1000, 0, 1) }).paint(t * 2.8, { v: 2.8 }); const s = h.start(), th = -(17 * clamp(v / 1000, 0, 1) + 3.5 * Math.sin(t * 2.5)) * Math.PI / 180, L = 470, px = s[0] + L * Math.sin(th), py = s[1] + L * Math.cos(th); h.line(px, py, { b: -16 * clamp(v / 1000, 0, 1) }).man(2, px, py, { r: -th * 57 * 0.7 + 3 * Math.sin(t * 3.3) });
}, -1, B + 1);
sc.done();
