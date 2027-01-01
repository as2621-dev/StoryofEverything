// p56: the first electric flying taxis are being tested now: one flies from one landing place to the other, over the water of a big city
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]), O = { x0: -400, x1: 2320, top: -300 }; PLACE.sky(st, G, "#F6E9CF", [["#EFE0C4", 640, 0.4], ["#D5DFD6", 470, 1.7], ["#B5D0D6", 300, 3], ["#97BECD", 130, 4.2]], O);
NEXT.houses(G, O, 770, 90, 330, 60, 120, "dx1", ["#CDBFA6", "#C3B8A8", "#B9BDB8"]); NEXT.houses(G, O, 800, 70, 210, 90, 170, "dx2", ["#D8BF98", "#C9A987", "#B9A48C"], [34, 42, 13, 19]);
const se = V4.sea(G, { x0: -400, x1: 2320, y: 812, rows: 3, wl: 132, amp: 8, step: 46, to: 1500, colors: ["#5FA3AC", "#46909C", "#347D8B"] }), pad = (x) => { S("path", { d: `M${x - 170},840 V1300 M${x + 170},840 V1300`, stroke: "#7C8A8E", "stroke-width": 26 }, G); S("path", { d: V4.rr(x - 260, 806, 520, 44, 10), fill: H8.paper(G, "#C9CFC9"), filter: H8.lift(G) }, G); S("path", { d: `M${x - 190},812 H${x + 190}`, stroke: "#FBF6E8", "stroke-width": 10, "stroke-linecap": "round" }, G); };
pad(1500); pad(330); const t1 = W(56, "the first"), t2 = W(56, "flying taxis"), t3 = W(56, "being tested"), sh = [0, 1].map(() => H8.shade(G)), m = NEXT.taxi(G, 620), g1 = V4.tag(G0, "being tested", { size: 62, color: BLUE });
sc.on((t) => {
  const c = track(t, [[A, [1200, 560, 1.18]], [B, [860, 545, 1.08], E.io2]]); cam({ x: c[0], y: c[1], s: c[2] }); se.paint(t); const up = seg(t, A - 0.3, t1 + 0.55, E.io2), go = seg(t, t1 + 0.25, B + 0.25, E.io2), x = mix(1500, 330, go), y = 806 - 330 * up * (1 - 0.35 * seg(t, B - 0.9, B + 0.3)) + 6 * Math.sin(t * 2.2); sh[0].at(1500, 812, 210 * (1 - 0.4 * up), 0.25 * (1 - up), 12); m.at(x, y, { r: -5 * Math.sin(Math.PI * go) }).paint(3.1 * t, { v: 3 });
  const l = land(t, t3 - 0.03); g1.at(290, 110, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
