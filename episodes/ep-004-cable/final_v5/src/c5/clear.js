// c5 "clear" (new times 22.2-39.2): a beam dies in 65 feet of cloudy glass; under a magnifier the dirt in it stops the light; the glass turns clear;
// then the picture zooms out, at one true scale, from 65 feet to 60 miles of night country with the light running all the way under it.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 22.2, LEN = 17.0, sc = V4.scene("clear", LEN, { t0: T0, date: "1960s", active: 3, theme: "navy" }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p), uid = st.ctx.id;
V4.wipe(sc);
// ================================================================ the country at night (screen = world at scale 1)
const LW = sc.world(35.25, T0 + LEN + 0.1); rect(LW, -20, -20, 1960, 1120, "#33291F");
const L = S("g", null, LW), sky = S("g", null, L), GY = 700, YT = 806, XA = 200, XB = 1640, PXF = 1370 / 65, SCALE = (60 * 5280 * PXF) / (XB - XA);
rect(sky, -3000, -2600, 8000, 3400, "#16283A"); rect(sky, -3000, 330, 8000, 420, "#22394B"); S("path", { d: "M-3000,520 C-1000,470 600,540 1500,500 S3600,480 5000,520 V760 H-3000 Z", fill: paper("#2F4A5A") }, sky);
const tw = V4.stars(sky, "cl-stars", 170, [-200, -160, 2120, 470]); S("circle", { cx: 1180, cy: 210, r: 62, fill: paper("#F1E6C4") }, sky); S("circle", { cx: 1206, cy: 198, r: 54, fill: paper("#16283A") }, sky);
const nt = FX.tint(st, "cl-night" + uid, [0.27, 0, 0, 0, 0.03, 0, 0.33, 0, 0, 0.07, 0, 0, 0.46, 0, 0.12, 0, 0, 0, 1, 0]), land_ = S("g", { filter: nt }, L);
const FW = 940, FH = FW * 1210 / 2150; V4.strip(land_, "fields", { x: -120, y: GY - 0.86 * FH, w: FW, tiles: [-1, 0, 1, 2] });
V4.pic(land_, "aachen", { w: 700, ax: 0.5, ay: 0.875 }).at(1010, GY + 2); V4.pic(land_, "brussels", { w: 620, ax: 0.5, ay: 0.79 }).at(1690, GY + 2);
V4.draw(L, [{ d: "M-3000," + (GY - 6) + " H5000 V3000 H-3000 Z", fill: "#3D3024" }, { d: "M-3000," + (GY + 34) + " C-800," + (GY + 24) + " 500," + (GY + 52) + " 1300," + (GY + 32) + " S3500," + (GY + 40) + " 5000," + (GY + 34) + " V3000 H-3000 Z", fill: "#33291F", flat: true }, { d: "M-3000," + (GY + 230) + " C-800," + (GY + 214) + " 500," + (GY + 246) + " 1300," + (GY + 226) + " S3500," + (GY + 236) + " 5000," + (GY + 230) + " V3000 H-3000 Z", fill: "#281F18", flat: true }]);
{ const r = Kit.rng("cl-win"); let d = ""; for (let i = 0; i < 64; i++) { const a = i % 2 ? [720, 1300] : [1420, 1930], x = a[0] + r() * (a[1] - a[0]), y = GY - 22 - r() * 58; d += "M" + f2(x) + "," + f2(y) + "h5v7h-5z"; } d += "M358,652h7v9h-7z M376,652h7v9h-7z"; S("path", { d, fill: "#F6CF72" }, L); }
// the lab at the left end of the line
const lab = S("g", null, L); V4.draw(lab, [{ d: "M110," + (GY - 74) + " h170 v72 h-170 Z", fill: "#8E9BA2" }, { d: "M98," + (GY - 74) + " h194 v-16 h-194 Z", fill: "#5C6A73" }, { d: "M130," + (GY - 54) + " h28 v24 h-28 Z M176," + (GY - 54) + " h28 v24 h-28 Z M222," + (GY - 54) + " h28 v24 h-28 Z", fill: "#F6CF72", flat: true }]);
const drop = V4.path([[XA, GY - 4], [XA, YT]]);
// ================================================================ the line itself, at screen size (it is there at every zoom)
const UI = sc.world(35.25, T0 + LEN + 0.1), dim = S("path", { fill: "none", stroke: "#8FA9AC", "stroke-width": 5, opacity: 0.55 }, UI), dn = S("path", { d: drop.d, fill: "none", stroke: "#8FA9AC", "stroke-width": 5, opacity: 0.55 }, UI), lit = [["#2FB3A0", 26, 0.28], ["#7FEFDC", 9, 0.95], ["#FFFFFF", 3, 0.9]].map(([c, w, o]) => S("path", { fill: "none", stroke: c, "stroke-width": w, opacity: o, "stroke-linecap": "round" }, UI));
const marks = [[1, "1 mile"], [10, "10 miles"], [20, "20"], [30, "30"], [40, "40"], [50, "50"]].map(([m, s]) => { const g = S("g", null, UI); S("path", { d: "M0,-26 V26", stroke: "#F4EFE2", "stroke-width": 5, "stroke-linecap": "round" }, g); V4.txt(g, s, { y: 84, size: 46, fill: "#F4EFE2" }); return [m, g]; });
const hd = V4.glow(UI, "teal", 120), hd2 = V4.glow(UI, "white", 26), t60 = V4.tag(UI, "60 miles", { size: 80, color: C.red, point: "up" });
// ================================================================ the bench with the glass (a true 65 feet long at the zoom's start)
const BW = sc.world(T0, 36.6), G = S("g", null, BW), back = S("g", null, G); rect(back, -14000, -14000, 28000, 14900, "#1D2F3F"); { let d = ""; for (let x = -13910; x < 14000; x += 150) d += "M" + x + ",-14000 V800"; S("path", { d, stroke: "#24394B", "stroke-width": 5 }, back); }
V4.draw(back, [{ d: "M-14000,800 H14000 V14000 H-14000 Z", fill: "#4B3726" }, { d: "M-14000,800 H14000 V826 H-14000 Z", fill: "#6E5236", flat: true }]);
const Y = 520, R = 92, X0 = 330, X1 = 1700, stand = (x) => [{ d: "M" + (x - 60) + ",802 L" + (x - 34) + "," + (Y + 58) + " H" + (x + 34) + " L" + (x + 60) + ",802 Z", fill: "#7A5A3A" }];
V4.draw(back, [].concat(stand(520), stand(1015), stand(1510)));
// ruler on the front of the bench
V4.draw(back, [{ d: V4.rr(X0 - 24, 856, X1 - X0 + 48, 108, 8), fill: "#D9B777" }]); { let d = "", e = ""; for (let f = 0; f <= 65; f++) { const x = X0 + f * PXF; (f % 5 ? (d += "M" + f2(x) + ",858 v20") : (e += "M" + f2(x) + ",858 v38")); if (f % 10 === 0) V4.txt(back, String(f), { x: x + (f ? 0 : 12), y: 942, size: 42 }); } S("path", { d, stroke: C.ink, "stroke-width": 2.5 }, back); S("path", { d: e, stroke: C.ink, "stroke-width": 4.5 }, back); }
// the glass: cloudy colour, specks, clear colour on top
const rod = "M" + X0 + "," + (Y - R) + " H" + X1 + " a26," + R + " 0 0 1 0," + 2 * R + " H" + X0 + " a26," + R + " 0 0 1 0," + -2 * R + " Z", gb = S("g", { filter: Kit.filter(st.svg, "lift") }, G), cid = "cl-c" + uid, cp = S("clipPath", { id: cid }, st.ctx.defs); S("path", { d: rod }, cp);
S("path", { d: rod, fill: paper("#66704C") }, gb); const inn = S("g", { "clip-path": "url(#" + cid + ")" }, G), blot = S("g", null, inn), specks = [], r0 = Kit.rng("cl-speck");
for (let i = 0; i < 26; i++) { const x = X0 + r0() * (X1 - X0), y = Y + (r0() - 0.5) * 2 * R; specks.push([S("ellipse", { rx: f2(46 + 70 * r0()), ry: f2(14 + 20 * r0()), fill: ["#4C5538", "#7E8459", "#585E3C"][i % 3], opacity: 0.55 }, blot), x, y, r0(), 0]); }
const clear = S("path", { d: rod, fill: paper("#9DBDBC"), opacity: 0 }, inn);
for (let i = 0; i < 120; i++) { const x = X0 + 10 + r0() * (X1 - X0 - 10), y = Y + (r0() - 0.5) * 1.9 * R; specks.push([i % 5 ? S("circle", { r: f2(3 + 7 * r0()), fill: ["#2E3322", "#8E5F36", "#3D452C", "#B8A86A"][i % 4] }, blot) : S("circle", { r: f2(7 + 9 * r0()), fill: "none", stroke: "#A8AE84", "stroke-width": 3 }, blot), x, y, r0(), 1]); }
const mid = "cl-m" + uid, lg = S("linearGradient", { id: mid + "g", gradientUnits: "userSpaceOnUse", x1: X0, x2: X1, y1: 0, y2: 0 }, st.ctx.defs); [[0, 1], [0.12, 0.88], [0.3, 0.66], [0.5, 0.45], [0.7, 0.27], [0.88, 0.1], [0.97, 0.02], [1, 0]].forEach(([o, a]) => S("stop", { offset: o, "stop-color": "#fff", "stop-opacity": a }, lg)); const mk = S("mask", { id: mid, maskUnits: "userSpaceOnUse", x: 0, y: 0, width: 1920, height: 1080 }, st.ctx.defs); S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "url(#" + mid + "g)" }, mk);
const ax = V4.path([[X0 - 20, Y], [X1 + 10, Y]]), bm = (g, cs) => cs.map(([c, w, o]) => S("path", { fill: "none", stroke: c, "stroke-width": w, opacity: o }, g)), soft = (p, i) => { const id = "cl-f" + i + uid, gr = S("linearGradient", { id: id + "g", x1: 0, x2: 1, y1: 0, y2: 0 }, st.ctx.defs); [[0, 1], [0.3, 0.86], [0.65, 0.36], [1, 0]].forEach(([o, a]) => S("stop", { offset: o, "stop-color": "#fff", "stop-opacity": a }, gr)); const m = S("mask", { id, maskUnits: "userSpaceOnUse", x: 0, y: 0, width: 1920, height: 1080 }, st.ctx.defs), q = S("g", null, m); S("rect", { x: -4000, y: 0, width: 3801, height: 1080, fill: "#fff" }, q); S("rect", { x: -200, y: 0, width: 200, height: 1080, fill: "url(#" + id + "g)" }, q); return { g: S("g", { mask: "url(#" + id + ")" }, p), at: (x) => q.setAttribute("transform", "translate(" + f2(x) + ",0)") }; }, // the light has a soft front, not a cut edge
  dimG = S("g", { mask: "url(#" + mid + ")" }, inn), F1 = soft(dimG, 1), b1 = bm(F1.g, [["#C9D98E", 150, 0.4], ["#E7F0B8", 84, 0.7], ["#FBFFE6", 26, 0.95]]), f1 = V4.flow(F1.g, ax, { color: "#FFFFFF", r: 5, dash: 46, gap: 120, halo: 0.25 });
const briG = S("g", null, inn), F2 = soft(briG, 2), b2 = bm(F2.g, [["#8FE9DA", 150, 0.42], ["#C9FBF1", 84, 0.7], ["#FFFFFF", 26, 0.95]]), f2_ = V4.flow(F2.g, ax, { color: "#FFFFFF", r: 5, dash: 46, gap: 120, halo: 0.25 });
S("path", { d: "M" + X0 + "," + (Y - R * 0.68) + " H" + X1, stroke: "#FFFFFF", "stroke-width": 12, opacity: 0.32, "stroke-linecap": "round" }, inn); S("path", { d: rod, fill: "none", stroke: "#DCE9E4", "stroke-width": 5, opacity: 0.75 }, G);
const out = S("path", { d: "M" + (X1 + 18) + "," + (Y - 60) + " L2900," + (Y - 170) + " V" + (Y + 170) + " L" + (X1 + 18) + "," + (Y + 60) + " Z", fill: "#8FE9DA", opacity: 0 }, G);
// the lamp
const lamp = S("g", null, G); V4.draw(lamp, [{ d: "M126,802 h88 v-170 h-88 Z", fill: "#59646B" }, { d: V4.rr(64, Y - 124, 212, 248, 20), fill: "#7E8B92" }, { d: "M92," + (Y - 84) + " h84 M92," + (Y - 52) + " h84 M92," + (Y - 20) + " h84", stroke: "#4C575E", sw: 11, flat: true }, { d: "M274," + (Y - 74) + " h34 v148 h-34 Z", fill: "#59646B" }, { circle: [120, Y + 66, 19], fill: C.red }]);
const lg0 = V4.glow(G, "white", 150), t65 = V4.tag(sc.world(25.7, T0 + LEN + 0.1), "65 feet", { size: 84, point: "down" });
const cam = V4.cam([[sky, 0.4, 0.3], [land_, 1], [lab, 1]]), LK = Math.log(SCALE);
sc.on((t) => {
  tw(t);
  const z = seg(t, 35.35, 36.7, (u) => mix(E.io2(u), E.sine(u), 0.5)), k = Math.exp(-LK * z), s = k * SCALE, px = mix(X0, XA, z), py = mix(Y, YT, z);
  // bench
  if (t < 36.6) {
    G.setAttribute("transform", "translate(" + f2(px) + "," + f2(py) + ") scale(" + k.toFixed(6) + ") translate(" + -X0 + "," + -Y + ")"); V4.op(back, seg(k, 0.12, 0.72, E.lin)); V4.op(G, seg(k, 0.0015, 0.006, E.lin));
    const on = seg(t, 24.12, 24.32), x1 = X0 - 20 + (X1 - X0 + 230) * seg(t, 24.34, 26.2, E.out2), pure = seg(t, 32.95, 34.25), g2 = seg(t, 33.5, 34.2);
    lg0.at(312, Y, on * 0.95); F1.at(x1); b1.forEach((p) => p.setAttribute("d", on ? "M" + X0 + "," + Y + " H" + f2(x1) : "M0,0")); f1.paint(t * 520, 0, x1 - X0 + 20, on * (1 - g2)); const x2 = X0 + (X1 - X0 + 210) * seg(t, 33.4, 34.2, E.io2); F2.at(x2); b2.forEach((p) => p.setAttribute("d", t > 33.4 ? "M" + X0 + "," + Y + " H" + f2(x2) : "M0,0")); f2_.paint(t * 900, 0, x2 - X0 + 20, t > 33.4 ? 1 : 0);
    out.setAttribute("opacity", f2(0.34 * seg(t, 34.15, 34.5) * seg(k, 0.4, 0.9, E.lin))); clear.setAttribute("opacity", f2(0.96 * pure));
    specks.forEach(([e, x, y, q, m]) => { const a = 32.75 + 1.0 * (x - X0) / (X1 - X0) + 0.25 * q, u = seg(t, a, a + 0.35, E.in2); e.setAttribute("transform", "translate(" + f2(x + 5 * Math.sin(t * 0.8 + q * 9)) + "," + f2(y + 4 * Math.sin(t * 0.7 + q * 6) - u * (m ? 60 : 10)) + ") scale(" + f2(1 - u) + ")"); V4.op(e, (m ? 1 : 0.55) * (1 - u)); });
  }
  // the 65-foot mark stays with its place on the line; it ends as a dot at the left end
  { const l = land(t, 25.98), q = mix(1, 0.62, seg(z, 0, 0.35)), e = seg(z, 0.3, 0.52, E.io2); t65.at(px + (X1 + 4 - X0) * k, mix(py - 92 * k - 112 * q, py + 96, e), { s: l.s * q, o: l.o }); t65.g.firstChild.setAttribute("transform", e > 0.5 ? "scale(1,-1)" : "scale(1,1)"); }
  if (t < 35.25) return;
  // country
  const sL = Math.min(s, 9), vx = XA - (px - 960) / sL, vy = YT - (py - 540) / sL; L.setAttribute("transform", "translate(960,540) scale(" + sL.toFixed(4) + ") translate(" + f2(-vx) + "," + f2(-vy) + ")"); V4.op(L, seg(t, 35.35, 35.37) * (1 - seg(s, 5.2, 8.6, E.lin)));
  const go = seg(t, 36.5, 37.5, E.io2), xh = mix(XA, XB, go), vis = seg(t, 35.4, 35.65);
  dim.setAttribute("d", "M" + f2(px) + "," + f2(py) + " H" + (z > 0.985 ? XB : 1960)); V4.op(dim, 0.55 * vis); V4.op(dn, 0.55 * seg(t, 36.45, 36.7));
  marks.forEach(([m, g]) => { const x = px + m * 5280 * PXF * k; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(py) + ")"); V4.op(g, x > 2050 ? 0 : (m === 1 ? seg(x, 420, 560, E.lin) : 1)); });
  const lx = t < 36.5 ? null : "M" + XA + "," + (GY - 4) + " V" + YT + " H" + f2(xh); lit.forEach((p, i) => { p.setAttribute("d", lx || "M-99,-99"); if (i === 0) p.setAttribute("opacity", f2(0.28 + 0.06 * Math.sin(t * 5))); }); const vh = t > 36.5 ? 1 : 0; hd.at(xh, YT, vh * (0.95 - 0.25 * seg(t, 37.6, 38.2)), 1 + 0.06 * Math.sin(t * 8)); hd2.at(xh, YT, vh);
  const l = land(t, 37.06); t60.at(XB, 916, { s: l.s, o: l.o });
}, T0, T0 + LEN + 0.1);
// ================================================================ the magnifier: light runs between the grains of dirt and stops at every one of them
const NW = sc.world(27.6, 33.0), MG = S("g", null, NW), LX = 1010, LY = 470, LR = 316, lid = "cl-l" + uid, lcp = S("clipPath", { id: lid }, st.ctx.defs); S("circle", { r: LR - 6 }, lcp);
V4.draw(MG, [{ d: "M196,250 L250,196 L560,500 a38,38 0 0 1 -54,54 Z", fill: "#7A5A3A" }, { d: "M212,238 l26,-26 l52,50 l-26,28 Z", fill: "#59646B", flat: true }]); S("circle", { r: LR + 20, fill: paper("#59646B"), filter: Kit.filter(st.svg, "lift") }, MG); S("circle", { r: LR, fill: paper("#93A08A") }, MG);
const ln = S("g", { "clip-path": "url(#" + lid + ")" }, MG), r1 = Kit.rng("cl-grain"), GR = [[-96, -168, 50], [64, -74, 62], [-46, 52, 54], [168, 112, 50], [-196, -28, 36], [132, -214, 38], [18, 206, 54], [236, -92, 34], [-168, 178, 42], [262, 12, 26]], RY = [-250, -205, -160, -112, -66, -20, 26, 74, 122, 168, 214, 258];
const rays = RY.map((y) => { let x1 = 330; GR.forEach(([gx, gy, gr]) => { const d = Math.abs(y - gy); if (d < gr * 0.86) x1 = Math.min(x1, gx - Math.sqrt(gr * gr - d * d) + 4); }); const P = V4.path([[-330, y], [x1, y]]); S("path", { d: P.d, stroke: "#F1F8CF", "stroke-width": 15, opacity: 0.42, fill: "none" }, ln); return [V4.flow(ln, P, { color: "#FFFFF0", r: 4.6, dash: 40, gap: 62, halo: 0.3 }), P, x1 < 330 ? V4.glow(ln, "warm", 46) : null, x1, y]; });
const gr = GR.map(([x, y, q], i) => { let d = ""; const n = 9; for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2, w = q * (0.8 + 0.34 * r1()); d += (k ? "L" : "M") + f2(x + Math.cos(a) * w) + "," + f2(y + Math.sin(a) * w * 0.92); } return [S("path", { d: d + " Z", fill: paper(["#5E4229", "#453420", "#7A5230"][i % 3]), "stroke-linejoin": "round", stroke: C.red }, ln), S("path", { d: "M" + f2(x - q * 0.4) + "," + f2(y - q * 0.42) + " l" + f2(q * 0.5) + "," + f2(-q * 0.16), stroke: "#A07B52", "stroke-width": 7, "stroke-linecap": "round" }, ln)]; });
const mark = (y, ok) => { const g = S("g", null, NW); S("circle", { r: 47, fill: paper(ok ? "#2F857A" : C.red), filter: Kit.filter(st.svg, "lift") }, g); S("path", { d: ok ? "M-21,2 L-6,18 L23,-17" : "M-18,-18 L18,18 M18,-18 L-18,18", fill: "none", stroke: "#FFFDF4", "stroke-width": 12, "stroke-linecap": "round", "stroke-linejoin": "round" }, g); return (l, o) => V4.xf(g, 578, y, { s: l.s, o: l.o * o }); };
const tG = V4.tag(NW, "The glass", { size: 80 }), tD = V4.tag(NW, "The dirt", { size: 80 }), kG = mark(176, true), kD = mark(326, false);
sc.on((t) => {
  const a = seg(t, 27.86, 28.36, E.out3), z = seg(t, 32.3, 32.72, E.in2), o = 1 - seg(t, 32.45, 32.72); MG.setAttribute("transform", "translate(" + f2(LX + 760 * (1 - a) + 700 * z) + "," + f2(LY + 860 * (1 - a) + 860 * z) + ") rotate(" + f2(16 * (1 - a) + 12 * z) + ")");
  rays.forEach(([f, P, g, x, y], i) => { f.paint(t * 420 + i * 37, 0, P.L); if (g) g.at(x - 4, y, 0.55 + 0.35 * Math.sin(t * 8 + i * 2)); }); const k = seg(t, 31.0, 31.3); gr.forEach(([p], i) => p.setAttribute("stroke-width", f2(11 * k * (0.85 + 0.15 * Math.sin(t * 7 + i)))));
  const l = land(t, 28.82), l2 = land(t, 29.5), m = land(t, 31.02), m2 = land(t, 31.45); tG.at(300, 176, { s: l.s, o: l.o * o }); kG(l2, o); tD.at(300, 326, { s: m.s, o: m.o * o }); kD(m2, o);
}, 27.6, 33.0);
sc.done();
