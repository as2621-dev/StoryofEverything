// p27: the beach is only a mile away, but no boat can get to them
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), OV = S("g", null, G0), se = STORM.gale(st, G, { y: 740, step: 70, over: OV });
const t1 = W(27, "the beach"), t2 = W(27, "a mile"), t3 = W(27, "but no boat"), t4 = W(27, "get to them"), wr = STORM.wreck(G, 620), bo = V4.pic(G, "rowers", { w: 400, ax: 0.5, ay: 0.8, shadow: true }), sp = H8.dust(G, { color: ["#F6F8F5", "#DDE7E8"], n: 22, up: 150, r: 9, seed: "mi" }); se.slot(wr.g, 2); se.slot(bo.g, 3); se.slot(sp.g, 3);
S("path", { d: "M1330,1300 C1400,1010 1500,880 1640,846 C1800,806 2100,800 2520,790 V1300 Z", fill: H8.paper(G, "#CDBB93"), filter: H8.lift(G) }, G); S("path", { d: "M1480,1300 C1560,1080 1700,960 1900,930 C2100,905 2300,900 2520,890 V1300 Z", fill: H8.paper(G, "#BDA87C") }, G); [[1760, 832, 330], [1880, 822, 420], [2010, 826, 300]].forEach((q) => PLACE.tree(G, q[0], q[1], q[2], { c: "#5F7A5C", c2: "#6F8A66", trunk: "#5B4636" })); const gr = PLACE.grass(G, { x0: 1560, x1: 2200, y: 880, dy: 150, n: 34, h: 42, color: "#8E8A56", seed: "mig" });
const dm = GPS.dim(G, { color: C.ink, w: 9, tick: 30 }), g1 = V4.tag(G, "1 mile", { size: 76 }), k = GPS.cross(G, 62);
sc.on((t) => {
  const c = track(t, [[A, [940, 560, 1.03]], [B, [985, 570, 1.09], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); se.paint(t); gr.paint(t, 0.8, 4000); wr.at(370, 838).paint(t, {});
  dm.paint(560, 520, 1610, 520, seg(t, t1 + 0.05, t2 + 0.35, E.io2), 1); const a = land(t, t2 + 0.05); g1.at(1085, 430, { s: a.s, o: a.o });
  const u = seg(t, t3 - 0.35, t3 + 0.35, E.out2), v = seg(t, t3 + 0.35, t4 + 0.15, E.io2), x = 1420 - 210 * u + 190 * v, y = 850 - 70 * Math.sin(Math.PI * v) + 14 * Math.sin(t * 3); bo.at(x, y, { r: 5 * Math.sin(t * 2.6) + 15 * Math.sin(Math.PI * v), o: seg(t, t3 - 0.5, t3 - 0.3) }); sp.paint(t * 1.4, x - 150, y + 20, 170, seg(t, t3 + 0.2, t3 + 0.5)); k.at(1200, 690, { u: seg(t, t4 - 0.05, t4 + 0.4) });
}, -1, B + 1);
sc.done();
