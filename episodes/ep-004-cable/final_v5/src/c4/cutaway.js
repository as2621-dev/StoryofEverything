// c4 "cutaway" (paragraphs 26-27, chapter 0-29.5): into the dead cable, cut it open, build it up layer by layer on one axis; the yard in the sun; soft gum.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 0, LEN = 29.55, sc = V4.scene("cutaway", LEN, { t0: T0, date: "September 1858", active: 2, theme: "navy" }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
sc.date(20.95, "Summer 1857"); sc.theme(2.95, "cream", 0.45); [22.17, 23.59].forEach((n) => sc.theme(n, "navy", 0.14).theme(n + 0.34, "cream", 0.14)); // light ink for the two short nights over the yard
const AX = 590; // the one axis every layer shares (screen y)

// ================================================================ the page for the cut-away (cream), under the dark sea
const PG = sc.world(1.2, 21.3), glowP = V4.glow(PG, "warm", 900);
// ================================================================ the dark sea floor the last chapter part ended on
const SE = sc.world(T0, 3.6), SG = S("g", null, SE); rect(SG, -900, -500, 3700, 2600, "#223C52"); [["#1D3448", 210], ["#182C3F", 430], ["#132434", 640]].forEach(([c, y]) => { let d = "M-900," + y; for (let x = -900; x <= 2800; x += 80) d += " L" + x + "," + f2(y + 10 * Math.sin(x / 190 + y)); S("path", { d: d + " V2100 H-900 Z", fill: paper(c) }, SG); });
V4.pic(SG, "seafloor", { w: 1960, ax: 0.5, ay: 1 }).at(960, 1100); rect(SG, -900, 1096, 3700, 900, "#101E2C"); const cp = V4.path(V4.curve([[-60, 838], [220, 852], [520, 846], [820, 872], [1130, 860], [1440, 884], [1700, 872], [1990, 886]], 14)); [["#0C151D", 30], ["#59656D", 20], ["#7D888E", 6]].forEach(([c, w]) => S("path", { d: cp.d, fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round" }, SG));
const deepG = S("g", null, SE); rect(deepG, -20, -20, 1960, 1120, "#25405A"); [["#1E3650", 250, 300, 90, 60], ["#18304A", 380, 330, 300, 250], ["#142943", 820, 900, 700, 860], ["#101F35", 960, 1010, 930, 990]].forEach(([c, a, b, d, e]) => S("path", { d: "M-20," + a + " C500," + b + " 1300," + d + " 1940," + e + " V1120 H-20 Z", fill: paper(c), stroke: "#3E5D7C", "stroke-width": 5, "stroke-opacity": 0.5 }, deepG));
const TP = S("g", null, SE); S("rect", { x: -40, y: 0, width: 2000, height: 210, fill: paper("#F4EFE2"), filter: Kit.filter(st.svg, "lift") }, TP); S("path", { d: "M-40,150 H1600", stroke: C.ink, "stroke-width": 7 }, TP); S("path", { d: "M1600,150 H1960", stroke: "#CFC7B2", "stroke-width": 3 }, TP); V4.draw(S("g", { transform: "translate(1600,150)" }, TP), [{ d: "M6,-6 L420,-96 V-80 L10,5 Z", fill: GEAR.BRASS }, { d: "M-3,4 L8,-15 L40,-21 L36,-1 Z", fill: "#4B555C" }, { circle: [0, 0, 6], fill: C.ink }]);

// ================================================================ the cable, cut
const steps = { iron: 130, hemp: 330, gum: 570, core: 760 }, SC = 1.25, X0 = 180, CUT = X0 + 760 * SC, RI = 150 * SC, OV = sc.world(0.9, 21.3), cabG = S("g", null, OV), axis = S("path", { stroke: C.ink, "stroke-width": 4, "stroke-dasharray": "26 14", opacity: 0, fill: "none" }, OV);
const cab = CableCutaway(st, { parent: cabG, x: X0, y: AX, scale: SC, steps }); cab.setFlush(); const L = cab.layers, flush = cab.flushOffsets();
const rG = S("g", null, OV), rid = "rc-" + st.ctx.id, rcp = S("clipPath", { id: rid }, st.ctx.defs); S("path", { d: "M" + CUT + "," + (AX - RI - 14) + " V" + (AX - RI) + " A" + RI * 0.3 + "," + RI + " 0 0 0 " + CUT + "," + (AX + RI) + " V" + (AX + RI + 14) + " H3400 V" + (AX - RI - 14) + " Z" }, rcp);
const right = CableCutaway(st, { parent: S("g", { "clip-path": "url(#" + rid + ")" }, rG), x: 1900, y: AX, scale: SC, steps, x0: -2400 }); right.setFlush();
const blade = S("g", null, OV); V4.draw(blade, [{ d: "M-150,-760 H150 V-40 L-150,40 Z", fill: "#AEB6BA" }, { d: "M-150,40 L150,-40 V-66 L-150,14 Z", fill: "#DDE3E5" }, { d: "M-168,-800 H168 V-740 H-168 Z", fill: "#7A5230" }]);
const inn = V4.path([[-80, AX], [CUT + 8, AX]]), fl = V4.flow(OV, inn, { color: "#FFE3B4", r: 9, gap: 84, halo: 0.5 }), hal = V4.glow(cabG, "copper", 420); cabG.insertBefore(hal.g, cabG.firstChild); hal.g.setAttribute("transform", "translate(0,0)");
// ---------------- end-on: the same layers as rings round one centre
const DX = 1560, DS = 1.62, dg = S("g", null, OV), ring = (R, r) => "M" + -R + ",0 a" + R + "," + R + " 0 1 0 " + 2 * R + ",0 a" + R + "," + R + " 0 1 0 " + -2 * R + ",0 Z" + (r ? " M" + -r + ",0 a" + r + "," + r + " 0 1 1 " + 2 * r + ",0 a" + r + "," + r + " 0 1 1 " + -2 * r + ",0 Z" : "");
const dl = { iron: S("g", null, dg), hemp: S("g", null, dg), gum: S("g", null, dg), core: S("g", null, dg) }; Object.values(dl).forEach((g) => { g.__i = S("g", { filter: Kit.filter(st.svg, "piece") }, g); });
S("path", { d: ring(150, 124), fill: paper("#5E656B"), "fill-rule": "evenodd" }, dl.iron.__i); for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; S("circle", { cx: f2(137.5 * Math.cos(a)), cy: f2(137.5 * Math.sin(a)), r: 21.5 / 2 + 1.6, fill: "#B4B9BC", stroke: "#5E656B", "stroke-width": 2 }, dl.iron.__i); }
S("path", { d: ring(126, 98), fill: paper(C.hemp), "fill-rule": "evenodd" }, dl.hemp.__i); { const r = Kit.rng("hemp"); let d = ""; for (let i = 0; i < 110; i++) { const a = r() * 6.283, q = 103 + 19 * r(), b = a + 0.09; d += "M" + f2(q * Math.cos(a)) + "," + f2(q * Math.sin(a)) + "L" + f2(q * Math.cos(b)) + "," + f2(q * Math.sin(b)); } S("path", { d, stroke: "#8A6540", "stroke-width": 2.4, "stroke-linecap": "round" }, dl.hemp.__i); }
S("path", { d: ring(100, 41), fill: paper(C.gum), "fill-rule": "evenodd" }, dl.gum.__i); S("circle", { r: 86, fill: "none", stroke: "#D9A95A", "stroke-width": 7, opacity: 0.45, "stroke-dasharray": "150 390", transform: "rotate(-140)" }, dl.gum.__i);
S("circle", { r: 42, fill: paper(C.copper) }, dl.core.__i); [[0, 0], [0, -1], [0, 1], [0.87, -0.5], [0.87, 0.5], [-0.87, -0.5], [-0.87, 0.5]].forEach(([x, y]) => S("circle", { cx: x * 27, cy: y * 27, r: 12.6, fill: "#E39A5C", stroke: "#8E4A22", "stroke-width": 1.6 }, dl.core.__i));
const dGlow = V4.glow(dg, "copper", 105); dg.insertBefore(dGlow.g, dl.core);
// ---------------- labels
const lab = (s, x, sw) => { const g = S("g", null, OV), y1 = AX - sw * SC; S("path", { d: "M" + x + ",372 V" + f2(y1 + 14), stroke: C.ink, "stroke-width": 5, "stroke-linecap": "round" }, g); S("circle", { cx: x, cy: f2(y1 + 16), r: 9, fill: C.ink }, g); const t = V4.tag(g, s, { size: 48 }); t.at(x + (s === "Iron wire" ? -14 : s === "Tarred hemp" ? 4 : 0), 330); g.__t = t; g.__x = x; return g; };
const lC = lab("Copper", 1012, 42), lG = lab("Gum", 744, 100), lH = lab("Tarred hemp", 470, 126), lI = lab("Iron wire", 186, 150), show = (g, t, a, b) => { const l = land(t, a), q = b ? 1 - seg(t, b, b + 0.3) : 1; g.setAttribute("transform", "translate(" + g.__x + ",330) scale(" + l.s.toFixed(3) + ") translate(" + -g.__x + ",-330)"); V4.op(g, l.o * q); };
const pull = [-1, 1].map((k) => { const g = S("g", null, OV); V4.draw(g, [{ d: "M0,-22 H92 V-52 L168,0 L92,52 V22 H0 Z", fill: C.red }]); g.__k = k; return g; }), prob = V4.tag(OV, "Problem 1: the gum", { size: 78, color: C.red });
const HID = -1900, sl = (t, n, a, d) => { const back = n === "core" ? 0 : seg(t, 3.95 + (n === "iron" ? 0 : n === "hemp" ? 0.06 : 0.12), 4.75, E.io3), on = seg(t, a, a + d, E.out3); L[n].p.dx = mix(mix(flush[n], HID, back), 0, on); };
sc.on((t) => { // the dive
  const u = seg(t, 0.55, 1.72, E.io3), s = Math.exp(mix(0, Math.log(12.5), u)), Y = mix(866, AX, u); SG.setAttribute("transform", "translate(" + f2(960 - 960 * s) + "," + f2(Y - 866 * s) + ") scale(" + s.toFixed(4) + ")"); TP.setAttribute("transform", "translate(0," + f2(300 - 620 * seg(t, 0.3, 0.95, E.in2)) + ")"); V4.op(SE, 1 - seg(t, 2.95, 3.4)); V4.op(deepG, seg(t, 1.12, 1.42));
}, T0, 3.6);
sc.on((t) => {
  const u = seg(t, 0.55, 1.72, E.io3), s = Math.exp(mix(0, Math.log(12.5), u)) / 12.5, Y = mix(866, AX, u), vis = seg(t, 1.05, 1.3), dv = "translate(" + f2(960 - 960 * s) + "," + f2(Y - AX * s) + ") scale(" + s.toFixed(4) + ")"; glowP.at(760, AX, 0.35 * seg(t, 3.0, 3.8), 1);
  const cut = t >= 2.2, fall = seg(t, 2.42, 3.25, E.in2), st2 = 1 + 0.012 * win(t, 16.45, 17.5, 0.12, 0.4) * (1 + 0.3 * Math.sin(t * 40)); cabG.setAttribute("transform", t < 1.8 ? dv : "translate(" + f2(X0 - X0 * st2) + ",0) scale(" + st2.toFixed(4) + ",1)"); V4.op(cabG, vis); rG.setAttribute("transform", t < 1.8 ? dv : "translate(" + f2(26 * seg(t, 2.2, 2.42) + 330 * fall) + "," + f2(900 * fall) + ") rotate(" + f2(13 * fall) + "," + CUT + "," + AX + ")"); V4.op(rG, t < 3.3 ? vis : 0);
  const bd = seg(t, 1.86, 2.22, E.in3), bu = seg(t, 2.4, 2.95, E.in2); blade.setAttribute("transform", "translate(" + CUT + "," + f2(mix(-140, AX + RI + 60, bd) - bu * 1100) + ")"); V4.op(blade, t > 1.84 && t < 3 ? 1 : 0);
  // the layers: all away, bare copper; then each one slides on over the same axis
  sl(t, "gum", 8.0, 0.75); sl(t, "hemp", 11.95, 0.6); sl(t, "iron", 13.95, 0.65); { const q = seg(t, 18.95, 19.6, E.io3) * -470; L.iron.p.dx += q; L.hemp.p.dx += q * 1; } cab.paint();
  const gumE = X0 + (steps.gum + L.gum.p.dx) * SC, bare = seg(t, 5.5, 6.2), covered = seg(t, 8.0, 8.8); hal.at(0, 0, 0.8 * bare * mix(1, 0.8, covered), 1); hal.g.setAttribute("transform", "translate(" + f2(mix(560, (Math.max(gumE, 0) + CUT) / 2 + 20, covered)) + "," + AX + ") scale(" + f2(mix(2.3, 0.62, covered)) + "," + f2(mix(0.5, 0.42, covered)) + ")"); fl.paint(t * 230, Math.max(0, gumE + 80 + 34), inn.L, bare * (1 - seg(t, 20.7, 21.1)));
  axis.setAttribute("d", "M" + (CUT + 34) + "," + AX + " H" + f2(mix(CUT + 34, DX, seg(t, 4.3, 5.0, E.io2)))); V4.op(axis, 0.75 * seg(t, 4.3, 4.5));
  // end-on
  const dIn = seg(t, 3.3, 3.95, E.out3), pk = 1 + 0.025 * Math.sin(t * 5) * bare; V4.xf(dg, mix(2300, DX, dIn), AX, { s: DS }); const out = seg(t, 4.0, 4.6, E.io2), rr = (g, on, a) => { const k = on ? Math.max(1 - out, land(t, a, 0.5).o * land(t, a, 0.5).s) : 1; V4.xf(g, 0, 0, { s: on ? mix(1.35, 1, t < a ? 1 - out : 1) * (t < a ? 1 : land(t, a, 0.45).s) : 1, o: t < a ? (on ? 1 - out : 1) : land(t, a).o }); };
  rr(dl.iron, 1, 14.5); rr(dl.hemp, 1, 12.35); rr(dl.gum, 1, 8.5); V4.xf(dl.core, 0, 0, { s: land(t, 4.75, 0.4).s * (t < 4.75 ? 0 : 1) + (t < 4.75 ? 1 : 0) }); dGlow.at(0, 0, 0.9 * bare * mix(1, 0.6, covered), pk);
  show(lC, t, 4.78, 18.95); show(lG, t, 8.75, 20.75); show(lH, t, 12.4, 18.95); show(lI, t, 14.5, 18.95); { const f = seg(t, 19.95, 20.2); lG.__t.text.el.setAttribute("fill", f > 0.5 ? C.red : C.ink); }
  pull.forEach((g) => { const a = win(t, 16.4, 17.75, 0.15, 0.3), x = g.__k < 0 ? 128 : CUT + 40; V4.xf(g, x + g.__k * (7 * Math.sin(t * 9) + 14 * seg(t, 16.4, 16.8, E.out3)), AX, { sx: g.__k * 0.62, sy: 0.8, o: a }); });
  const p = land(t, 19.05); prob.at(560, 176, { s: p.s, o: p.o * (1 - seg(t, 20.75, 21.0)) });
}, 0.9, 21.3);

// ================================================================ months in the yard, in the sun (20.8-26.1)
const YD = sc.world(20.8, 26.15), yS = S("g", null, YD), ySun = S("g", null, YD), yW = S("g", null, YD), base = rect(yS, -300, -300, 2600, 1800, "#EFE0B9"), dusk = rect(yS, -300, -300, 2600, 1800, "#6F8296"); const sunG = V4.glow(ySun, "warm", 520), sun = S("circle", { r: 122, fill: paper("#F2C04C") }, ySun), rays = S("g", null, ySun); for (let i = 0; i < 14; i++) S("path", { d: "M-9,-150 L0,-206 L9,-150 Z", fill: "#F2C04C", transform: "rotate(" + f2(i * 360 / 14) + ")" }, rays);
const yc = V4.clouds(yS, [[2, 200, 90, 420, -22], [3, 1300, 40, 380, -18]]), YWD = 2250, yH = YWD * 1210 / 2150; V4.pic(yW, "yard", { w: YWD, ax: 0.5, ay: 0.93 }).at(960, 980); rect(yW, -300, 980 + yH * 0.068, 2600, 500, "#6C523B"); const shade = rect(yW, -300, -400, 2600, 1900, "#2C3A4C"), heat = []; [[250, 800], [560, 800], [860, 800], [1160, 800], [1460, 800], [1720, 800]].forEach(([x, y], i) => { for (let j = 0; j < 3; j++) heat.push([S("path", { fill: "none", stroke: "#E0823C", "stroke-width": 8, "stroke-linecap": "round" }, YD), x + (j - 1) * 44, y, i * 0.7 + j * 1.3]); });
const mo = V4.tag(YD, "Months in the sun", { size: 84 });
sc.on((t) => {
  yc(t); const n = 3, q = (t - 20.95) / 1.42, k = Math.min(n - 1, Math.max(0, Math.floor(q))), u = clamp(q - k, 0, 1), hold = k === n - 1, uu = hold ? Math.min(u, 0.52) : u, a = Math.PI * (1 - (uu * 1.24 - 0.12)), x = 960 + 900 * Math.cos(a), y = 760 - 560 * Math.sin(a), up = clamp(Math.sin(a) * 1.5, 0, 1); V4.xf(sun, x, y); V4.xf(rays, x, y, { r: t * 14 }); sunG.at(x, y, 0.75 * up, 1); V4.op(dusk, 1 - up); V4.op(shade, (1 - up) * 0.5);
  const z = 1 + 0.05 * seg(t, 20.9, 26.1, E.lin); yW.setAttribute("transform", "translate(" + f2(960 - 960 * z) + "," + f2(980 - 980 * z) + ") scale(" + z.toFixed(4) + ")"); heat.forEach(([p, hx, hy, ph]) => { let d = ""; for (let i = 0; i <= 9; i++) d += (i ? "L" : "M") + f2(hx + 13 * Math.sin(i * 1.15 - t * 5 + ph)) + "," + f2(hy - i * 15); p.setAttribute("d", d); V4.op(p, 0.5 * up * (0.6 + 0.4 * Math.sin(t * 3 + ph))); });
  const l = land(t, 22.05); mo.at(960, 236, { s: l.s, o: l.o * (1 - seg(t, 25.5, 25.75)) });
}, 20.8, 26.15);

// ================================================================ in places the gum had gone soft (25.7-29.6)
const SF = sc.world(25.65, T0 + LEN + 0.1); rect(SF, -200, -200, 2320, 1500, "#EBD9B4"); const warmG = V4.glow(SF, "warm", 900), sCab = CableCutaway(st, { parent: SF, x: 60, y: 610, scale: 1.7, steps: { iron: -400, hemp: -200, gum: 760, core: 960 }, thinAt: 420, seed: "soft" }), soft = V4.tag(SF, "Soft", { size: 96, color: C.red, point: "down" }), wv = []; for (let j = 0; j < 9; j++) wv.push(S("path", { fill: "none", stroke: "#D9702E", "stroke-width": 11, "stroke-linecap": "round" }, SF));
["iron", "hemp"].forEach((n) => { sCab.layers[n].p.dx = -1500; });
sc.on((t) => {
  const z = 1 + 0.035 * seg(t, 25.7, 29.5, E.lin); SF.setAttribute("transform", "translate(" + f2(774 - 774 * z) + "," + f2(610 - 610 * z) + ") scale(" + z.toFixed(4) + ")"); sCab.setSoft(1.5 * seg(t, 26.5, 28.2, E.io2) + 0.12 * Math.sin(t * 2.4) * seg(t, 27.6, 28.4)); warmG.at(774, 610, 0.65, 1);
  wv.forEach((p, j) => { const x = 180 + j * 170, u = ((t * 0.55 + j * 0.37) % 1), y0 = 250 - 0 * u; let d = ""; for (let i = 0; i <= 9; i++) d += (i ? "L" : "M") + f2(x + 15 * Math.sin(i * 1.1 - t * 4.6 + j)) + "," + f2(y0 + 12 + i * 15); p.setAttribute("d", d); V4.op(p, 0.55 * seg(t, 26.0, 26.6) * (0.65 + 0.35 * Math.sin(t * 3 + j)) * (Math.abs(x - 774) < 160 ? 1 - seg(t, 27.6, 27.9) : 1)); });
  const l = land(t, 27.95); soft.at(774, 330, { s: l.s, o: l.o });
}, 25.65, T0 + LEN + 0.1);
V4.slide(sc, OV, YD, 20.82, 0.42, "x", 1); V4.iris(sc, SF, 25.7, 0.5, 960, 690);
sc.on((t) => { V4.op(PG, t < 21.3 ? 1 : 0); }, 20.8, 21.3);
sc.done();
