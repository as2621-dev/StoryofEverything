// c5 "same" (paragraph 40, chapter 74.6-86.5): a modern cable is cut and opened; the 1858 cable lies above it; thread, coat and steel are pointed out in both at once.
// Both cables are the shared coaxial drawing, and the end-on views are rings round one centre.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 74.6, LEN = 11.9, sc = V4.scene("same", LEN, { t0: T0, date: " ", active: 3 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), uid = st.ctx.id;
V4.wipe(sc);
const A = sc.world(T0, T0 + LEN + 0.1), AX = 560, SC = 1.2, X0 = 200, CUT = X0 + 800 * SC, K = 0.3, Y1 = 318, Y2 = 806, SR = 0.92, XR = 430, DX = 1590;
const gw = V4.glow(A, "teal", 900), gw1 = V4.glow(A, "copper", 900);
// the modern cable
const mG = S("g", null, A), sT = { armour: 130, coat: 570, copper: 650, glass: 800 }, mod = CableCutaway(st, { parent: mG, variant: "today", x: X0, y: AX, scale: SC, steps: sT }); mod.setFlush(); const fl = mod.flushOffsets(), ML = mod.layers;
const rG = S("g", null, A), rid = "sm-r" + uid, rcp = S("clipPath", { id: rid }, st.ctx.defs), RI = 150 * SC; S("path", { d: "M" + CUT + "," + (AX - RI - 14) + " V" + (AX - RI) + " A" + RI * K + "," + RI + " 0 0 0 " + CUT + "," + (AX + RI) + " V" + (AX + RI + 14) + " H3600 V" + (AX - RI - 14) + " Z" }, rcp); const right = CableCutaway(st, { parent: S("g", { "clip-path": "url(#" + rid + ")" }, rG), variant: "today", x: 2100, y: AX, scale: SC, steps: sT, x0: -2400 }); right.setFlush();
const blade = S("g", null, A); V4.draw(blade, [{ d: "M-150,-760 H150 V-40 L-150,40 Z", fill: "#AEB6BA" }, { d: "M-150,40 L150,-40 V-66 L-150,14 Z", fill: "#DDE3E5" }, { d: "M-168,-800 H168 V-740 H-168 Z", fill: "#7A5230" }]);
// the 1858 cable
const oG = S("g", null, A), old = CableCutaway(st, { parent: oG, x: 0, y: 0, scale: SR, steps: { iron: 130, hemp: 300, gum: 570, core: 800 } }), OL = old.layers;
// the end-on views: rings round one centre
const ring = (R, r) => "M" + -R + ",0 a" + R + "," + R + " 0 1 0 " + 2 * R + ",0 a" + R + "," + R + " 0 1 0 " + -2 * R + ",0 Z" + (r ? " M" + -r + ",0 a" + r + "," + r + " 0 1 1 " + 2 * r + ",0 a" + r + "," + r + " 0 1 1 " + -2 * r + ",0 Z" : "");
const wires = (g, dark, light) => { S("path", { d: ring(150, 124), fill: paper(dark), "fill-rule": "evenodd" }, g); for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; S("circle", { cx: f2(137.5 * Math.cos(a)), cy: f2(137.5 * Math.sin(a)), r: 12.4, fill: light, stroke: dark, "stroke-width": 2 }, g); } };
const e1 = S("g", null, A), i1 = S("g", { filter: Kit.filter(st.svg, "lift") }, e1), e2 = S("g", null, A), i2 = S("g", { filter: Kit.filter(st.svg, "lift") }, e2);
wires(i1, "#5E656B", "#B4B9BC"); S("path", { d: ring(126, 98), fill: paper(C.hemp), "fill-rule": "evenodd" }, i1); S("path", { d: ring(100, 41), fill: paper(C.gum), "fill-rule": "evenodd" }, i1); S("circle", { r: 42, fill: paper(C.copper) }, i1); [[0, 0], [0, -1], [0, 1], [0.87, -0.5], [0.87, 0.5], [-0.87, -0.5], [-0.87, 0.5]].forEach(([x, y]) => S("circle", { cx: x * 27, cy: y * 27, r: 12.6, fill: "#E39A5C", stroke: "#8E4A22", "stroke-width": 1.6 }, i1));
wires(i2, "#5E656B", "#B4B9BC"); S("path", { d: ring(126, 45), fill: paper("#E3E0D6"), "fill-rule": "evenodd" }, i2); S("path", { d: ring(46, 33), fill: paper(C.copper), "fill-rule": "evenodd" }, i2); S("circle", { r: 34, fill: paper("#DDEBE8") }, i2); [[0, 0], [0, -18], [0, 18], [15.6, -9], [15.6, 9], [-15.6, -9], [-15.6, 9]].forEach(([x, y]) => S("circle", { cx: x, cy: y, r: 6.6, fill: "#2FB3A0", stroke: "#0E6B60", "stroke-width": 1.6 }, i2));
const hlR = (g, R, r) => S("path", { d: ring(R, r), fill: "#FFE9A8", "fill-rule": "evenodd", opacity: 0 }, g), R1 = [hlR(i1, 42, 0), hlR(i1, 100, 41), hlR(i1, 151, 124)], R2 = [hlR(i2, 34, 0), hlR(i2, 126, 45), hlR(i2, 151, 124)];
// the visible part of one tube, to light it up
const tube = (p, s, e, R, r) => { const xr = r ? f2(e + R * K * Math.sqrt(1 - r * r / (R * R))) : 0; return S("path", { d: "M" + s + "," + -R + " H" + e + " A" + f2(R * K) + "," + R + " 0 0 1 " + e + "," + R + " H" + s + " A" + f2(R * K) + "," + R + " 0 0 1 " + s + "," + -R + " Z" + (r ? " M" + e + "," + -r + " A" + f2(r * K) + "," + r + " 0 0 0 " + e + "," + r + " H" + xr + " A" + f2(R * K) + "," + R + " 0 0 0 " + xr + "," + -r + " Z" : ""), fill: "#FFE9A8", "fill-rule": "evenodd", opacity: 0 }, p); } , H1 = S("g", { transform: "scale(" + SR + ")" }, oG), H2 = S("g", { transform: "translate(" + X0 + "," + AX + ") scale(" + SC + ")" }, mG);
const T1 = [tube(H1, 570, 800, 42), tube(H1, 300, 570, 100, 42), tube(H1, -2400, 130, 150, 126)], T2 = [tube(H2, 650, 800, 34), tube(H2, 130, 570, 104, 46), tube(H2, -2400, 130, 150, 104)];
// words between the two cables, with a line to the same part in each
const xAt = (l) => XR + SR * l, lab = (s, x, a, b, col) => { const g = S("g", null, A); S("path", { d: "M" + x + "," + (Y1 + a * SR + 12) + " V" + (Y2 - b * SR - 12), stroke: C.ink, "stroke-width": 6, "stroke-linecap": "round" }, g); [[Y1 + a * SR + 10], [Y2 - b * SR - 10]].forEach(([y]) => S("circle", { cx: x, cy: y, r: 11, fill: C.ink }, g)); const t = V4.tag(g, s, { size: 68, color: col }); t.at(x, (Y1 + Y2) / 2); g.__x = x; return g; };
const LB = [[lab("Thread", xAt(725), 42, 34, C.red), 80.35], [lab("Coat", xAt(430), 100, 104, C.red), 82.35], [lab("Steel", xAt(16), 150, 150, C.red), 84.35]];
const n1 = V4.tag(A, "1858", { size: 64, color: C.copperDark }), n2 = V4.tag(A, "Today", { size: 64, color: "#0E6B60" }), axes = [Y1, Y2].map((y) => S("path", { d: "M" + (xAt(800) + 34) + "," + y + " H" + (DX - 160 * SR), stroke: C.ink, "stroke-width": 4, "stroke-dasharray": "22 12" }, A));
sc.on((t) => {
  // cut
  const c = seg(t, 75.12, 75.42, E.in2); blade.setAttribute("transform", "translate(" + CUT + "," + f2(mix(-60, 1960, c)) + ")"); V4.op(blade, t < 75.45 ? 1 : 0); const go = seg(t, 75.42, 75.95, E.in2); rG.setAttribute("transform", "translate(" + f2(26 * seg(t, 75.27, 75.42, E.out3) + 1300 * go) + "," + f2(30 * go) + ") rotate(" + f2(3 * go) + " " + CUT + " " + AX + ")"); V4.op(rG, go >= 1 ? 0 : 1);
  const op = (n, a) => { ML[n].p.dx = mix(fl[n], 0, seg(t, a, a + 0.55, E.io3)); }; op("copper", 76.25); op("coat", 76.05); op("armour", 75.8); mod.paint();
  const u = seg(t, 77.3, 78.15, E.io3); mG.setAttribute("transform", "translate(" + f2(mix(0, XR - X0 * SR / SC, u)) + "," + f2(mix(0, Y2 - AX * SR / SC, u)) + ") scale(" + mix(1, SR / SC, u).toFixed(4) + ")");
  ML.glass.halo.setAttribute("opacity", f2(0.55 * seg(t, 76.7, 77.1) + 0.2 * Math.sin(t * 5) * seg(t, 77, 77.3))); ML.glass.lights.setAttribute("opacity", f2(seg(t, 76.7, 77.0))); ML.glass.lights.setAttribute("transform", "translate(" + f2((t * 420) % 150) + ",0)");
  const v = seg(t, 78.2, 78.95, E.out3); oG.setAttribute("transform", "translate(" + f2(mix(-900, XR, v)) + "," + Y1 + ")"); V4.op(oG, t < 78.2 ? 0 : 1); OL.core.halo.setAttribute("opacity", f2(0.5 * seg(t, 79.2, 79.6)));
  const d2 = land(t, 78.0, 0.42), d1 = land(t, 79.0, 0.42); V4.xf(e2, DX, Y2, { s: SR * d2.s, o: d2.o }); V4.xf(e1, DX, Y1, { s: SR * d1.s, o: d1.o }); V4.op(axes[1], seg(t, 78.3, 78.6) * 0.7); V4.op(axes[0], seg(t, 79.2, 79.5) * 0.7);
  const a1 = land(t, 78.75), a2 = land(t, 77.95); n1.at(178, Y1 - 172, { s: a1.s, o: a1.o }); n2.at(178, Y2 - 172, { s: a2.s, o: a2.o });
  gw.at(xAt(800), Y2, 0.35 * u); gw1.at(xAt(800), Y1, 0.28 * v * (t > 78.2 ? 1 : 0));
  LB.forEach(([g, a], i) => { const l = land(t, a), f = win(t, a, a + 1.35, 0.12, 0.7) * 0.72; g.setAttribute("transform", "translate(" + g.__x + "," + (Y1 + Y2) / 2 + ") scale(" + l.s.toFixed(3) + ") translate(" + -g.__x + "," + -(Y1 + Y2) / 2 + ")"); V4.op(g, l.o); [T1[i], T2[i], R1[i], R2[i]].forEach((p) => p.setAttribute("opacity", f2(f))); });
}, T0, T0 + LEN + 0.1);
sc.done();
