// c2 "line" (paragraph 11, old clock 42.9-63.95): six years back on a strip of years, then Washington to Baltimore, May 1844.
// The four words print on the paper strip while a pigeon has only just left.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 42.9, LEN = 21.05, sc = V4.scene("line", LEN, { t0: T0, date: "", active: 1 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c); V4.wipe(sc); sc.date(47.1, "May 1844");
const W = S("g", null, top), proj = d3.geoMercator().center([-76.83, 39.09]).scale(89381).translate([0, 0]).clipExtent([[-3600, -2600], [3600, 2600]]), gp = d3.geoPath(proj), P = (ll) => proj(ll);
S("rect", { x: -4000, y: -3000, width: 8000, height: 6000, fill: paper("#8FAFBB") }, W);
const land50 = gp(V4.landOf("50m")); for (let i = 3; i > 0; i--) S("path", { d: land50, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * 30, "stroke-linejoin": "round" }, W);
S("path", { d: land50, fill: "#1B2A33", opacity: 0.25, transform: "translate(6,9)" }, W); S("path", { d: land50, fill: paper("#E3D8B6"), stroke: "#FFFDF4", "stroke-width": 4, "stroke-linejoin": "round" }, W);
const river = (ll, w) => S("path", { d: V4.toD(V4.curve(ll.map(P), 10)), fill: "none", stroke: "#8FAFBB", "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, W);
river([[-77.9, 39.35], [-77.55, 39.27], [-77.45, 39.08], [-77.2, 38.98], [-77.07, 38.9], [-77.03, 38.82], [-77.05, 38.68], [-77.2, 38.45], [-77.0, 38.3]], 26); river([[-77.1, 39.35], [-76.95, 39.2], [-76.82, 39.0], [-76.7, 38.85], [-76.68, 38.6]], 13); river([[-76.75, 39.35], [-76.68, 39.25], [-76.55, 39.24], [-76.42, 39.16]], 24); river([[-76.9, 40.2], [-76.5, 39.95], [-76.15, 39.65], [-76.08, 39.52]], 26);
const A = P([-77.04, 38.90]), B = P([-76.61, 39.29]), rnd = Kit.rng("c2-woods"), LF = V4.landOf("50m"), woods = [];
const dl = (x, y) => { const q = clamp(((x - A[0]) * (B[0] - A[0]) + (y - A[1]) * (B[1] - A[1])) / (Math.hypot(B[0] - A[0], B[1] - A[1]) ** 2), 0, 1); return Math.hypot(x - A[0] - q * (B[0] - A[0]), y - A[1] - q * (B[1] - A[1])); };
for (let i = 0; i < 260 && woods.length < 62; i++) { const x = -1700 + 3300 * rnd(), y = -1000 + 2000 * rnd(); if (dl(x, y) < 165 || !d3.geoContains(LF, proj.invert([x, y]))) continue; woods.push([x, y, 0.6 + 0.45 * rnd()]); }
woods.sort((a, b) => a[1] - b[1]).forEach(([x, y, s], i) => { const g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") scale(" + f2(s) + ")" }, W); if (i % 3 === 2) V4.draw(g, [{ d: "M-150,0 C-90,-52 -40,-70 0,-68 C52,-66 100,-40 150,0 Z", fill: "#C3C59A", flat: true }, { d: "M-60,0 C-20,-34 30,-44 64,-42 C96,-38 124,-18 150,0 Z", fill: "#ADB883", flat: true }]); else [[-34, 0, 26], [0, -8, 34], [38, 2, 24]].forEach(([a, b, r], k) => { S("path", { d: "M" + a + "," + (b + 26) + " v-20", stroke: "#7A5530", "stroke-width": 6 }, g); S("ellipse", { cx: a, cy: b - 18, rx: r * 0.72, ry: r * 1.15, fill: ["#8CA067", "#7E9460", "#9DB07A"][k] }, g); }); });
// forty miles of poles
const xs = []; for (let i = 0; i <= 13; i++) xs.push(mix(A[0] + 8, B[0] - 8, i / 13)); const ly = (x) => A[1] + (x - A[0]) / (B[0] - A[0]) * (B[1] - A[1]) + 34, pl = V4.poleLine(W, { xs, y: ly, h: 112, sag: 8 }), fl = V4.flow(W, pl.P, { color: "#F08A3C", r: 6.5, gap: 46, halo: 0.42 });
const dots = [A, B].map((p) => S("circle", { cx: p[0], cy: p[1] + 44, r: 14, fill: C.red, stroke: "#FFF9EA", "stroke-width": 6 }, W)), pulse = V4.rings(W, C.copper, 3), spk = V4.glow(W, "copper", 62);
const lW = V4.txt(W, "Washington", { size: 60, halo: "#EFE6CC", hw: 12 }), lB = V4.txt(W, "Baltimore", { size: 60, a: "start", halo: "#EFE6CC", hw: 12 }), mi = V4.tag(W, "40 miles", { size: 58, color: C.red });
const bird = V4.bird(W, { w: 230 }), trail = S("path", { d: "M0,0", fill: "none", stroke: C.red, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "0.1 24" }, W), hr = V4.tag(W, "About 1 hour", { size: 48, color: C.red, point: "down" });
// the strip with the four words
const SY = 892, SH = 206, u = 9.4, cd = GEAR.code("WHAT HATH GOD WROUGHT", u), X0 = 960 - cd.W / 2, stripG = S("g", null, top); V4.draw(stripG, [{ d: "M-40," + (SY - SH / 2) + " H1960 V" + (SY + SH / 2) + " H-40 Z", fill: "#FBF5E4" }]); S("path", { d: "M-40," + (SY - SH / 2 + 18) + " H1960 M-40," + (SY + SH / 2 - 18) + " H1960", stroke: "#D9CCAC", "stroke-width": 5, "stroke-dasharray": "5 34", "stroke-linecap": "round", fill: "none" }, stripG);
const WT = [[54.05, 54.6], [54.66, 55.02], [55.04, 55.32], [55.34, 56.05]], wi = []; let wn = 0; "WHAT HATH GOD WROUGHT".split("").forEach((ch) => { if (ch === " ") wn++; else wi.push(wn); });
const cnt = [0, 0, 0, 0], idx = wi.map((w) => cnt[w]++), LT = wi.map((w, i) => mix(WT[w][0], WT[w][1], idx[i] / cnt[w]));
const LX = cd.letters.map((l, i) => { const t = V4.txt(stripG, l.ch, { x: X0 + l.x + l.w / 2, y: SY - 6, size: 66 }); return { t, x: l.x, w: l.w, t0: LT[i] }; });
const mks = []; { let li = 0; cd.marks.forEach((m) => { while (li < cd.letters.length - 1 && m.x >= cd.letters[li + 1].x - 0.01) li++; mks.push({ m, li, p: S("path", { d: "M" + f2(X0 + m.x + 4.5) + "," + (SY + 46) + " h" + f2(Math.max(0.1, m.w - 9)), stroke: C.ink, "stroke-width": 15, "stroke-linecap": "round", fill: "none" }, stripG) }); }); }
const por = Kit.portrait(st, { src: "assets/portraits/morse.jpg", name: "Samuel Morse", x: 330, y: 380, w: 350, seed: 8, fit: "xMidYMin slice" }); st.el.insertBefore(por.el, st.el.querySelector(".kit-vignette")); por.plate.querySelector(".kit-plate-name").style.fontSize = "40px"; por.in(tl, sc.T(47.55));
const cam = V4.cam([[W, 1]], [0, 0]), V = (t) => ({ x: track(t, [[42.9, -150], [52, -235, E.out2], [64, -225, E.lin]]), y: track(t, [[42.9, 140], [52, 196, E.out2], [64, 204, E.lin]]), s: track(t, [[42.9, 0.54], [52, 0.62, E.out2], [64, 0.66, E.lin]]) });
sc.on((t) => {
  const v = cam(V(t)), k = 1 / v.s;
  pl.poles.forEach((_, i) => pl.rise(i, (t - 48.9 - i * 0.14) / 0.42)); pl.wire.draw(0, pl.P.L * seg(t, 49.2, 51.0, E.lin));
  const a = land(t, 50.12), b = land(t, 51.02), m = land(t, 52.32); lW.at(A[0] + 40, A[1] + 44 + 74 * k, { s: a.s * k, o: a.o }); lB.at(B[0] + 34 * k, B[1] + 44 + 18 * k, { s: b.s * k, o: b.o }); V4.op(dots[0], seg(t, 48.8, 49)); V4.op(dots[1], b.o); mi.at(mix(A[0], B[0], 0.5) + 210 * k, mix(A[1], B[1], 0.5) + 66 * k, { s: m.s * k, o: m.o });
  // sending: 54.0-56.1 the words, 59.8-62.0 the same words again, as fast as he can tap
  const s1 = win(t, 53.95, 56.3, 0.1, 0.3), s2 = win(t, 59.7, 62.3, 0.15, 0.4), on = Math.max(s1, s2); fl.paint(t * 560, 0, pl.P.L * (t < 59 ? seg(t, 53.95, 54.4, E.lin) : seg(t, 59.7, 60.1, E.lin)), on); pulse(t, t < 58 ? 54.4 : t < 61 ? 60.1 : 61.1, B[0] - 8, B[1] - 62, 120); const f = pl.P.at(1); spk.at(f[0], f[1], on * (0.55 + 0.45 * Math.sin(t * 23)), 1);
  V4.xf(stripG, 0, 330 * (1 - seg(t, 52.9, 53.6, E.out3)), { o: t > 52.85 ? 1 : 0 });
  LX.forEach((l) => { const q = seg(t, l.t0 - 0.02, l.t0 + 0.08); l.t.o(q); });
  mks.forEach((q) => { const l = LX[q.li], t1 = l.t0 + 0.09 * (q.m.x - l.x) / Math.max(1, l.w), w = 59.9 + 2.0 * q.m.x / cd.W, h = t > w ? 1 - 0.0 * (t - w) : 0; V4.op(q.p, t >= t1 ? 1 : 0); q.p.setAttribute("stroke", h ? C.red : C.ink); });
  // the pigeon has only just set off
  const go = clamp((t - 57.05) / 7, 0, 1), px = mix(A[0], B[0], 0.02 + 0.2 * go) - 40, py = mix(A[1], B[1], 0.02 + 0.2 * go) - 150 - 30 * seg(t, 57.0, 57.8); const bo = seg(t, 56.95, 57.2); bird.paint({ x: px, y: py, s: 0.95 * k * mix(0.5, 1, bo), p: t * 3.5, r: -24, o: bo, note: true }); const th = land(t, 58.42); hr.at(px - 34, py - 242 * k, { s: th.s * k, o: th.o });
}, T0, 64.2);
// six years back: a red dot jumps from the pigeon's year to 1844, then the strip of years drops away
const YG = S("g", null, top), YX = (i) => 240 + i * 240, YY = 606, HOP = (j) => 43.7 + j * 0.42; V4.draw(YG, [{ d: "M-40,300 H1960 V770 H-40 Z", fill: "#FBF5E4" }]);
S("path", { d: "M-40,318 H1960 M-40,752 H1960", stroke: "#D9CCAC", "stroke-width": 5, "stroke-dasharray": "5 34", "stroke-linecap": "round", fill: "none" }, YG); V4.draw(YG, [{ d: "M-40," + YY + " H1960", stroke: C.ink, sw: 7, flat: true }]);
const yr = [0, 1, 2, 3, 4, 5, 6].map((i) => { S("path", { d: "M" + YX(i) + "," + (YY - (i % 6 ? 16 : 26)) + " V" + (YY + (i % 6 ? 16 : 26)), stroke: C.ink, "stroke-width": 7, "stroke-linecap": "round" }, YG); return V4.txt(YG, String(1844 + i), { size: i % 6 ? 50 : 84, fill: i % 6 ? "#94866A" : C.ink }); }), y44 = V4.txt(YG, "1844", { size: 84, fill: C.red });
yr.forEach((q, i) => q.at(YX(i), YY + (i % 6 ? 74 : 100)));
const hopP = [0, 1, 2, 3, 4, 5].map((j) => V4.path([...Array(17)].map((_, k) => [mix(YX(6 - j), YX(5 - j), k / 16), YY - 14 - 96 * 4 * (k / 16) * (1 - k / 16)]))), hopW = hopP.map((p) => S("path", { fill: "none", stroke: C.red, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "0.1 21" }, YG));
const st6 = V4.pic(YG, "pigeon-stand", { h: 176, ay: 0.985, flip: true }), tg = S("g", null, YG); V4.draw(tg, V4.icons.telegraph()); const yd = S("circle", { r: 19, fill: C.red, stroke: "#FFF9EA", "stroke-width": 6 }, YG), yring = V4.rings(YG, C.red, 2);
sc.on((t) => {
  const out = seg(t, 46.95, 47.5, E.in2); V4.xf(YG, 0, 800 * out, { o: t < 47.52 ? 1 : 0 }); st6.at(YX(6) + 4, YY - 2);
  let q = [YX(6), YY - 14]; hopP.forEach((p, j) => { const u = seg(t, HOP(j), HOP(j) + 0.36, E.io2); hopW[j].setAttribute("d", p.part(0, p.L * u) || "M-99,-99"); if (u > 0) q = p.at(u); }); yd.setAttribute("cx", f2(q[0])); yd.setAttribute("cy", f2(q[1] + 14 * (t < HOP(0) ? 1 : 0) + 14 * seg(t, HOP(5) + 0.3, HOP(5) + 0.4)));
  const l = land(t, 46.42, 0.4); V4.xf(tg, YX(0) - 4, YY - 118, { s: 1.62 * l.s, o: l.o }); yr[0].o(1 - clamp((t - 46.4) / 0.1, 0, 1)); y44.at(YX(0), YY + 100, { s: 0.9 + 0.1 * l.s, o: clamp((t - 46.4) / 0.1, 0, 1) }); yring(t, 46.42, YX(0), YY, 90);
}, T0, 47.6);
sc.done();
