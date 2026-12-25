// c5 "web" (paragraphs 40-41, chapter 86.05-101.25; the map stays until the round opening onto the volcano has covered it): 600 lines of light on one map of the world; some of them break; then down to Tonga and its one cable; January 2022.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 86.05, LEN = 15.2, sc = V4.scene("web", LEN, { t0: T0, date: "Today", active: 3, theme: "navy" }), st = sc.st, tl = sc.tl, top = sc.top;
const uid = st.ctx.id, NS = { "vector-effect": "non-scaling-stroke" };
V4.wipe(sc); sc.date(99.15, "January 2022");
const A = sc.world(T0, T0 + LEN + 0.1); S("rect", { x: -20, y: -20, width: 1960, height: 1120, fill: "#1D3247" }, A); const W = S("g", null, A);
const proj = d3.geoNaturalEarth1().rotate([-160, 0]).scale(372).translate([0, 0]).precision(0.2), gp = d3.geoPath(proj), P = (q) => proj(q), ld = gp(V4.landOf("50m"));
S("path", { d: gp(d3.geoGraticule().step([20, 20])()), fill: "none", stroke: "#FFFFFF", "stroke-width": 1.2, opacity: 0.06, ...NS }, W);
[[16, 0.05], [9, 0.07]].forEach(([w, o]) => S("path", { d: ld, fill: "none", stroke: "#9FD0D6", "stroke-opacity": o, "stroke-width": w, "stroke-linejoin": "round", ...NS }, W));
const LP = S("path", { d: ld, fill: "#486A72", stroke: "#8FB0B2", "stroke-width": 1.8, "stroke-linejoin": "round", ...NS }, W);
// ---------------- the lines; they start from the busy coasts and fill the map
const LG = S("g", { opacity: 0.62 }, W), Q = Kit.rng("web-order"), lines = window.CABLES.map((ll) => ({ ll, d: gp({ type: "LineString", coordinates: ll }), a: 86.55 + 1.95 * Math.pow(Q(), 0.8) })), el = lines.map((q) => S("path", { d: q.d, fill: "none", stroke: "#86F0DE", "stroke-width": 1.7, "stroke-linecap": "round", pathLength: 1, "stroke-dasharray": "1 1", ...NS }, LG));
const pick = (q) => { let b = 0, m = 1e9, v = null; lines.forEach((l, i) => { if (l.ll.length < 6) return; l.ll.slice(2, -2).forEach((c) => { const d = d3.geoDistance(c, q); if (d < m) { m = d; b = i; v = c; } }); }); return [b, P(v)]; }, brk = [[-150, 33], [118.5, 20.5], [62, 17], [-125, 5], [150, 22], [165, -20]].map(pick), rl = brk.map(([i]) => S("path", { d: lines[i].d, fill: "none", stroke: "#F06A4C", "stroke-width": 5, "stroke-linecap": "round", ...NS }, W));
W.insertBefore(LG, LP); rl.forEach((p) => W.insertBefore(p, LP));
// ---------------- the lines lie under the land: they stop at the coasts. Tonga, Fiji and the line between them
const isl = [[-174.35, -19.8, 0.05], [-174.55, -19.75, 0.03], [-174.8, -20.25, 0.035], [-174.65, -20.0, 0.025], [-175.05, -19.68, 0.028], [-174.95, -20.45, 0.02]].map(([x, y, r]) => { const c = P([x, y]); return S("ellipse", { cx: c[0].toFixed(3), cy: c[1].toFixed(3), rx: (r * 6.2).toFixed(3), ry: (r * 4.4).toFixed(3), fill: "#486A72", stroke: "#8FB0B2", "stroke-width": 1.6, ...NS }, W); });
const VOL = [-175.39, -20.54], tr = V4.curve([[-175.22, -21.06], [-175.78, -20.74], [-177.3, -19.95], [-179.5, -19.05], [-181.45, -18.25]], 14).map(([x, y]) => P([x < -180 ? x + 360 : x, y])), TP = V4.path(tr), one = [["#0E4F48", 17, 0.9], ["#7FEFDC", 9, 1], ["#FFFFFF", 3, 0.9]].map(([c, w, o]) => S("path", { d: "M" + tr.map((p) => p[0].toFixed(3) + "," + p[1].toFixed(3)).join(" L"), fill: "none", stroke: c, "stroke-width": w, opacity: o, "stroke-linecap": "round", "stroke-linejoin": "round", ...NS }, W));
V4.grain(A);
const UI = S("g", null, A), xm = brk.map(() => { const g = S("g", null, UI); S("path", { d: "M-20,-20 L20,20 M20,-20 L-20,20", stroke: "#F4EFE2", "stroke-width": 21, "stroke-linecap": "round" }, g); S("path", { d: "M-20,-20 L20,20 M20,-20 L-20,20", stroke: C.red, "stroke-width": 12, "stroke-linecap": "round" }, g); return g; });
const dots = [0, 1, 2, 3, 4, 5, 6, 7].map(() => V4.glow(UI, "teal", 30)), dw = dots.map(() => V4.glow(UI, "white", 11)), rg = V4.rings(UI, "#86F0DE", 3), rv = V4.rings(UI, "#F06A4C", 3), vol = S("g", null, UI); V4.draw(vol, [{ d: "M-34,26 L-9,-22 L-3,-14 L4,-20 L10,-14 L36,26 Z", fill: "#6E4A3A" }, { d: "M-9,-22 L-3,-14 L4,-20 L10,-14 L4,-4 L-4,-6 Z", fill: "#F28B3A", flat: true }]);
const cnt = V4.tag(UI, "600 cables", { size: 104, w: 640 }); cnt.text.set("0 cables"); const tT = V4.tag(UI, "Tonga", { size: 92, color: C.red }), tF = V4.tag(UI, "Fiji", { size: 58 }), t1 = V4.tag(UI, "One cable", { size: 72, color: "#0E6B60" });
const cT = P([-175.2, -21.1]), cF = P([178.0, -17.9]), cM = P([-178.45, -19.75]), cV = P(VOL), LS = Math.log(24), LV = Math.log(118);
sc.on((t) => {
  // one camera: the world, then Tonga, then the volcano. The place stays under control because the zoom is in log scale and x, y follow it
  const z = seg(t, 93.25, 95.55, E.io2), z2 = seg(t, 99.25, 100.85, E.io2), s = Math.exp(mix(mix(0.012 * (t - 88), LS + 0.03 * (t - 97), z), LV, z2)), k = (a, b) => (1 / a - 1 / s) / (1 / a - 1 / b), f1 = z <= 0 ? 0 : clamp(k(1.06, Math.exp(LS)), 0, 1), f2_ = z2 <= 0 ? 0 : clamp(k(Math.exp(LS + 0.07), Math.exp(LV)), 0, 1);
  const w = [mix(2, cM[0], z < 1 ? f1 : 1), mix(-34, cM[1], z < 1 ? f1 : 1)], v = [mix(w[0], cV[0], f2_), mix(w[1], cV[1], f2_)]; W.setAttribute("transform", "translate(960,540) scale(" + s.toFixed(5) + ") translate(" + (-v[0]).toFixed(4) + "," + (-v[1]).toFixed(4) + ")"); const X = (p) => [960 + (p[0] - v[0]) * s, 540 + (p[1] - v[1]) * s];
  // lines
  if (t < 90.2) lines.forEach((q, i) => { const u = seg(t, q.a, q.a + 0.6, E.io2); el[i].setAttribute("stroke-dashoffset", (1 - u).toFixed(3)); el[i].setAttribute("visibility", u <= 0 ? "hidden" : "visible"); }); if (t >= 89.9) el.forEach((p) => { p.removeAttribute("stroke-dasharray"); p.setAttribute("visibility", "visible"); }); else el.forEach((p) => p.setAttribute("stroke-dasharray", "1 1"));
  LG.setAttribute("opacity", f2(mix(0.62, 0.5, z)));
  const n = t >= 88.55 ? 600 : lines.filter((q) => t > q.a + 0.05).length, l = land(t, 86.85); cnt.text.set(n + " cables"); cnt.at(900, 946, { s: l.s * (1 + 0.05 * Math.max(0, 1 - Math.abs(t - 88.6) / 0.18)), o: l.o * (1 - seg(t, 91.35, 91.6)) });
  // breaks
  const off = 1 - seg(t, 93.35, 93.7); brk.forEach(([, p], i) => { const a = 92.4 + i * 0.1, q = land(t, a), x = X(p); V4.xf(xm[i], x[0], x[1], { s: q.s, o: q.o * off }); V4.op(rl[i], seg(t, a - 0.03, a + 0.08) * off); });
  // Tonga
  const on = seg(t, 96.45, 96.85), pa = win(t, 94.6, 99.2, 0.3, 0.3); one.forEach((p, i) => { V4.op(p, seg(t, 94.7, 95.1) * [0.9, 1, 0.9][i]); p.setAttribute("stroke-width", f2([11, 5, 2][i] * (1 + 0.75 * on))); }); V4.op(isl[0].parentNode === W ? isl[0] : isl[0], 1);
  dots.forEach((g, i) => { const u = ((t * 0.27 + i / 8) % 1 + 1) % 1, p = TP.at(u), x = X(p); g.at(x[0], x[1], on * 0.9); dw[i].at(x[0], x[1], on); });
  const xt = X(cT), xf_ = X(cF), a = land(t, 94.45), b = land(t, 95.35), c = land(t, 96.7), out = 1 - seg(t, 99.1, 99.4), xm1 = X(TP.at(0.5)); rg(t, 95.5, xt[0], xt[1], 130); tT.at(xt[0] + 40, xt[1] + (z >= 1 ? 116 : 116), { s: a.s, o: a.o * out }); tF.at(xf_[0] - 40, xf_[1] - 150, { s: b.s, o: b.o * out }); t1.at(xm1[0] + 90, xm1[1] - 96, { s: c.s, o: c.o * out });
  const xv = X(cV), vv = land(t, 99.75); V4.xf(vol, xv[0], xv[1] - 8, { s: vv.s * mix(0.6, 2.2, z2), o: vv.o }); rv(t, 100.1, xv[0], xv[1], 260);
}, T0, T0 + LEN + 0.1);
sc.done();
