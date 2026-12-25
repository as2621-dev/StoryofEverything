// c5 "build" (new times 82.3-85.3): the threads become a cable: a copper tube, a pale coat and steel wires slide over them one after the other.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 82.3, LEN = 3.0, sc = V4.scene("build", LEN, { t0: T0, date: " ", active: 3, theme: "navy" }), st = sc.st;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc);
const A = sc.world(T0, T0 + LEN + 0.1); rect(A, -20, -20, 1960, 1120, "#223A4C"); { let d = ""; for (let x = 90; x < 1920; x += 150) d += "M" + x + ",-20 V900"; S("path", { d, stroke: "#294457", "stroke-width": 5 }, A); } V4.draw(A, [{ d: "M-20,900 H1940 V1100 H-20 Z", fill: "#4B3726" }, { d: "M-20,900 H1940 V926 H-20 Z", fill: "#6E5236", flat: true }]);
const G = S("g", { transform: "translate(690,520) scale(1.12)" }, A), gl = V4.glow(G, "teal", 430), th = [];
for (let i = 0; i < 7; i++) { const v = i - 3, P = V4.path(V4.curve([[430, v * 7], [520, v * 13], [640, v * 38], [780, v * 72], [920 - 13 * v * v, v * 97]], 14)); th.push([V4.wire(G, P, [["#6F9C98", 13], ["#EAF5F2", 8.5]]), V4.flow(G, P, { color: "#4FD0BD", r: 4, gap: 70, dash: 42, halo: 0.4 }), V4.glow(G, "teal", 74), V4.glow(G, "white", 22), P]); }
const cab = CableCutaway(st, { parent: G, x: 0, y: 0, scale: 1, variant: "today", x0: -2400, steps: { armour: 0, coat: 250, copper: 370, glass: 470 } }), L = cab.layers; L.glass.lights.setAttribute("opacity", 1);
const ON = [["copper", 83.02], ["coat", 83.38], ["armour", 83.8]];
sc.on((t) => {
  G.setAttribute("transform", "translate(" + f2(700 + 6 * (t - T0)) + ",500) rotate(" + f2(-3 + 0.7 * Math.sin(t * 0.9)) + ") scale(1.12)"); ON.forEach(([n, a]) => { L[n].p.dx = -1500 * (1 - seg(t, a, a + 0.5, E.out3)) - (t < a ? 900 : 0); }); cab.paint();
  L.glass.lights.setAttribute("transform", "translate(" + f2((t * 420) % 150) + ",0)"); L.glass.halo.setAttribute("opacity", f2(0.4 + 0.12 * Math.sin(t * 5)));
  gl.at(690, 0, 0.5 + 0.08 * Math.sin(t * 2.1), 1); th.forEach((h, i) => { h[1].paint(t * 420 + i * 31, 0, h[4].L); const e = h[4].at(1), u = 0.72 + 0.28 * Math.sin(t * 6.3 + i * 1.7); h[2].at(e[0], e[1], u, 1); h[3].at(e[0], e[1], u, 1); });
}, T0, T0 + LEN + 0.1);
sc.done();
