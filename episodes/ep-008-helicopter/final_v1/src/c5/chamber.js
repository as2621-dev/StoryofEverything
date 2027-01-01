// p46: California 2014: engineers put a small helicopter into a big chamber and pump the air out; the people stay behind the thick wall
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-chamber", { w: 1920 }).at(960, 540);
const t1 = W(46, "engineers"), t2 = W(46, "a small"), t3 = W(46, "into a big"), t4 = W(46, "pumped"), t5 = W(46, "as thin"), t6 = W(46, "on mars"), ho = S("g", null, G), OUT = [1722, 596]; S("circle", { cx: OUT[0], cy: OUT[1], r: 46, fill: H8.paper(G, "#8C979D"), filter: H8.lift(G) }, ho); S("circle", { cx: OUT[0], cy: OUT[1], r: 34, fill: "#141F28" }, ho); S("path", { d: `M${OUT[0] - 27},${OUT[1] - 13} h54 M${OUT[0] - 32},${OUT[1]} h64 M${OUT[0] - 27},${OUT[1] + 13} h54`, stroke: "#8C979D", "stroke-width": 5 }, ho);
const sh = H8.shade(G), ln = S("path", { stroke: "#D5DEE2", "stroke-width": 4, fill: "none" }, G), m = H8.machine(G, "marsheli", { w: 240, ax: 0.518, ay: 0.98 }), air = FAR.suck(G, { n: 135, keep: 2, cx: 1235, cy: 490, rx: 480, ry: 350, floor: 800, out: OUT, r: 9, seed: "ch", stay: [[985, 430], [1480, 520]] }), g1 = V4.tag(G, "air like on Mars", { size: 64, color: C.red }), X = 1190, Y = 862;
sc.date(A + 0.4, "California, December 2014"); st.date.cur.style.color = "#F1E8D2";
sc.on((t) => {
  const c = track(t, [[A, [960, 540, 1.0]], [t1 - 0.35, [955, 545, 1.03], E.lin], [t1 + 0.3, [560, 640, 1.62], E.io2], [t2 - 0.15, [566, 640, 1.64], E.lin], [t2 + 0.5, [1116, 560, 1.2], E.io2], [t4 - 0.1, [1130, 560, 1.22], E.lin], [B, [1044, 548, 1.1], E.io2]]); cam({ x: c[0], y: c[1], s: c[2] });
  const u = seg(t, t2 - 0.25, t3 + 0.4, E.io2), y = mix(-330, Y, u), up = seg(t, t3 + 0.6, t3 + 1.2, E.in2), top = y - 0.71 * 240; ln.setAttribute("d", `M${X},-900 V${f2(mix(top, -400, up))}`); V4.op(ln, up < 1 ? 1 : 0); sh.at(X, Y + 2, 118, 0.3 * u * u, 13); m.at(X, y, { r: 1.2 * Math.sin(t * 4) * (1 - u) }).paint(0.1, { v: 0 });
  air.paint(t, seg(t, t4 - 0.15, t5 + 0.55, E.lin), 0.95); const l = land(t, t5 + 0.35); g1.at(X, 268, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
