// c1 "map": the film shows it twice. "mapA" (new times): where the stock prices are, 75 miles away, no wire anywhere yet.
// "mapB" (paragraph 9): the two wires that already ran, and the stretch that was missing.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const A = PART === "mapA", T0 = A ? 9.7 : 0, LEN = A ? 4.85 : 19.95, sc = V4.scene("map", LEN, { t0: T0, date: "1850", active: 0 }), st = sc.st, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c);
if (A) V4.wipe(sc);

const MP = A ? sc.world(T0, T0 + LEN + 1) : sc.world(3.2, LEN + 0.1), W = S("g", null, MP);
const proj = d3.geoMercator().center([5.4, 50.9]).scale(17189).translate([0, 0]).clipExtent([[-6200, -4200], [6600, 4200]]), gp = d3.geoPath(proj), P = (ll) => proj(ll);
S("rect", { x: -7000, y: -5000, width: 14000, height: 10000, fill: paper("#8FAFBB") }, W);
const land50 = gp(V4.landOf("50m"));
for (let i = 3; i > 0; i--) S("path", { d: land50, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * 46, "stroke-linejoin": "round" }, W);
S("path", { d: land50, fill: "#1B2A33", opacity: 0.25, transform: "translate(9,14)" }, W);
S("path", { d: land50, fill: paper("#E3D8B6"), stroke: "#FFFDF4", "stroke-width": 5, "stroke-linejoin": "round" }, W);
// rivers and small woods, so that the land is never an empty sheet
const river = (ll, w) => S("path", { d: V4.toD(V4.curve(ll.map(P), 10)), fill: "none", stroke: "#93B3BF", "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, W);
river([[7.6, 47.55], [7.75, 48.58], [8.27, 50.0], [7.6, 50.36], [6.96, 50.94], [6.77, 51.22], [6.6, 51.65], [5.9, 51.95], [4.9, 51.9], [4.2, 51.9]], 17);
river([[5.38, 49.0], [4.94, 49.7], [4.87, 50.42], [5.57, 50.6], [5.72, 50.95], [6.15, 51.37], [5.3, 51.72], [4.5, 51.75]], 11);
river([[4.6, 47.9], [4.07, 48.3], [2.35, 48.84], [1.4, 49.2], [1.09, 49.44], [0.1, 49.45]], 13);
river([[13.9, 50.9], [12.8, 51.75], [11.63, 52.13], [10.9, 53.2], [9.99, 53.55], [8.9, 53.9]], 14);
const CITY = { Paris: P([2.35, 48.86]), Brussels: P([4.35, 50.85]), Aachen: P([6.08, 50.78]), Berlin: P([13.4, 52.52]) };
const LAND_ = [["France", P([6.35, 48.98]), 4.25], ["Germany", P([10.35, 50.35]), 4.45]];
const rnd = Kit.rng("c1-woods"), LF = V4.landOf("50m"), woods = [], onLine = (x, y) => { const d = (a, b) => { const q = clamp(((x - a[0]) * (b[0] - a[0]) + (y - a[1]) * (b[1] - a[1])) / (Math.hypot(b[0] - a[0], b[1] - a[1]) ** 2), 0, 1); return Math.hypot(x - a[0] - q * (b[0] - a[0]), y - a[1] - q * (b[1] - a[1])); }; return Math.min(d(CITY.Paris, CITY.Brussels), d(CITY.Brussels, CITY.Aachen), d(CITY.Aachen, CITY.Berlin)); };
for (let i = 0; i < 260 && woods.length < 92; i++) { const x = -2000 + 5200 * rnd(), y = -1100 + 2300 * rnd(); if (onLine(x, y) < 175 || Math.hypot(x - CITY.Brussels[0] + 30, y - CITY.Brussels[1] + 190) < 330 || Math.hypot(x - CITY.Aachen[0] + 60, y - CITY.Aachen[1] + 170) < 330 || LAND_.some((q) => Math.abs(x - q[1][0]) < 620 && Math.abs(y - q[1][1]) < 190) || !d3.geoContains(LF, proj.invert([x, y]))) continue; woods.push([x, y, 0.75 + 0.6 * rnd()]); }
woods.sort((a, b) => a[1] - b[1]).forEach(([x, y, s], i) => { const g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") scale(" + f2(s) + ")" }, W); if (i % 3 === 2) V4.draw(g, [{ d: "M-150,0 C-90,-52 -40,-70 0,-68 C52,-66 100,-40 150,0 Z", fill: "#C3C59A", flat: true }, { d: "M-60,0 C-20,-34 30,-44 64,-42 C96,-38 124,-18 150,0 Z", fill: "#ADB883", flat: true }]); else [[-34, 0, 26], [0, -8, 34], [38, 2, 24]].forEach(([a, b, r], k) => { S("path", { d: "M" + a + "," + (b + 26) + " v-20", stroke: "#7A5530", "stroke-width": 6 }, g); S("ellipse", { cx: a, cy: b - 18, rx: r * 0.72, ry: r * 1.15, fill: ["#8CA067", "#7E9460", "#9DB07A"][k] }, g); }); });
// the two towns at the gap, as cut-outs of the same pictures the next scene uses
const AW = 970, AH = AW * 1210 / 2150, townAt = (name, c, fx, base) => { const g = S("g", null, W), id = "mp-" + name, cp = S("clipPath", { id }, st.ctx.defs), x0 = c[0] - fx * AW, y0 = c[1] - base * AH, el = S("ellipse", { cx: x0 + fx * AW, cy: y0 + 0.60 * AH, rx: 165, ry: 0.27 * AH }, cp); const im = S("g", { "clip-path": "url(#" + id + ")" }, g); S("image", { href: "assets/v4/" + name + ".webp", x: x0, y: y0, width: AW, height: AH, preserveAspectRatio: "none" }, im); return { g, x0, y0, clip: el, cx: c[0], cy: c[1] }; };
const tB = townAt("brussels", [CITY.Brussels[0] - 30, CITY.Brussels[1] - 18], 0.372, 0.86), tA = townAt("aachen", [CITY.Aachen[0] - 60, CITY.Aachen[1] - 18], 0.36, 0.90);
// the wires
const line = (a, b, n, k) => { const xs = []; for (let i = 0; i <= n; i++) xs.push(mix(a[0], b[0], i / n)); return V4.poleLine(W, { xs, y: (x) => a[1] + (x - a[0]) / (b[0] - a[0]) * (b[1] - a[1]), h: 104, sag: 9 }); };
const w1 = line([CITY.Paris[0] + 26, CITY.Paris[1] - 20], [CITY.Brussels[0] - 40, CITY.Brussels[1] + 46], 10), w2 = line([CITY.Aachen[0] + 84, CITY.Aachen[1] + 62], [CITY.Berlin[0] - 30, CITY.Berlin[1] + 4], 20);
const f1 = V4.flow(W, w1.P, { color: "#F08A3C", r: 7, gap: 62, halo: 0.42 }), f2w = V4.flow(W, w2.P, { color: "#F08A3C", r: 7, gap: 62, halo: 0.42 });
// the two loose ends
const e1 = w1.P.at(1), e2 = w2.P.at(0), dang = (x, y, k, d) => S("path", { d: "M" + f2(x) + "," + f2(y) + (d || " q" + 26 * k + ",10 " + 30 * k + ",44 q" + 3 * k + ",26 " + 20 * k + ",30"), fill: "none", stroke: C.copper, "stroke-width": 4, "stroke-linecap": "round" }, W);
const d1 = dang(e1[0], e1[1], 1), d2 = dang(e2[0], e2[1], -1, " q-16,7 -32,0 q-15,6 -21,38 q-6,27 -29,33"), fizz = [V4.glow(W, "copper", 46), V4.glow(W, "copper", 46)];
const gapA = [CITY.Brussels[0] + 42, CITY.Brussels[1] + 34], gapB = [CITY.Aachen[0] - 42, CITY.Aachen[1] + 32], gap = V4.path([gapA, gapB]);
const gl = S("path", { d: gap.d, fill: "none", stroke: C.red, "stroke-width": 30, opacity: 0.16, "stroke-linecap": "round" }, W), gd = S("path", { d: gap.d, fill: "none", stroke: C.red, "stroke-width": 9, "stroke-dasharray": "26 20", "stroke-linecap": "butt" }, W);
const tick = [gapA, gapB].map((p) => S("path", { d: "M" + f2(p[0]) + "," + f2(p[1] - 30) + " v60", stroke: C.red, "stroke-width": 9, "stroke-linecap": "round" }, W));
const mile = V4.tag(W, "75 miles", { size: 84, color: C.red });
const dots = Object.keys(CITY).map((k) => S("circle", { cx: CITY[k][0], cy: CITY[k][1] + (k === "Brussels" ? 34 : k === "Aachen" ? 32 : 0), r: 15, fill: C.red, stroke: "#FFF9EA", "stroke-width": 6 }, W));
const names = LAND_.map(([s, p, a]) => { const g = S("g", null, W), e = S("text", { "text-anchor": "middle", fill: "#8A7748", "font-family": "Newsreader", "font-weight": 600, "font-size": 172, "letter-spacing": 44, transform: "translate(" + f2(p[0]) + "," + f2(p[1] + 58) + ")" }, g); e.textContent = s.toUpperCase(); return [g, a]; });
const labs = { Paris: [7.3, 46, 26, "start"], Brussels: [8.2, -30, 122, "middle"], Aachen: [10.5, 60, 104, "middle"], Berlin: [11.3, 20, 76, "middle"] }, lab = Object.keys(labs).map((k) => V4.txt(W, k, { size: 60, a: labs[k][3], halo: "#EFE6CC", hw: 12 }));

const inA = tA.g.firstChild, pA = inA.firstChild, skyA = S("rect", { x: tA.x0 - 4000, y: tA.y0 - 4000, width: 9000, height: 9000, fill: paper("#E7DEC8") }, inA); inA.insertBefore(skyA, pA);
[tA.x0, tA.x0 + 2 * AW].forEach((x) => { const im = S("image", { href: "assets/v4/aachen.webp", width: AW + 1, height: f2(AH), preserveAspectRatio: "none", transform: "translate(" + f2(x + 0.5) + "," + f2(tA.y0) + ") scale(-1,1)" }, inA); inA.insertBefore(im, pA); });
S("rect", { x: tA.x0 - 4000, y: f2(tA.y0 + AH - 2), width: 9000, height: 5000, fill: paper(C.soil[1]) }, inA);
W.appendChild(tA.g); const rimA = S("ellipse", { cx: tA.clip.getAttribute("cx"), cy: tA.clip.getAttribute("cy"), fill: "none", stroke: "#F4EFE2", "stroke-width": 11, filter: Kit.filter(st.svg, "lift") }, W);
const CX = tA.x0 + 485, CY = tA.y0 + 702 / (2208 / AW), SF = 2208 / AW, cam = V4.cam([[W, 1]], [0, 0]);
const mid = [mix(gapA[0], gapB[0], 0.5), mix(gapA[1], gapB[1], 0.5)];
const view = (t) => ({ x: track(t, [[3.4, 560], [6.2, 600], [11.5, 740], [14.6, mid[0], E.io3], [18.4, mid[0] + 40, E.lin], [19.36, CX, E.io3]]), y: track(t, [[3.4, 110], [6.2, 60], [11.5, -78], [14.6, mid[1] - 90, E.io3], [18.4, mid[1] - 96, E.lin], [19.36, CY, E.io3]]), s: track(t, [[3.4, 0.35], [6.2, 0.4, E.out3], [11.5, 0.435, E.lin], [14.6, 1.5, E.io3], [18.4, 1.6, E.lin], [19.36, SF, E.io3]]) });
if (A) { // paragraph 6: "The stock prices he needed were in Brussels, about seventy-five miles away."
  const slip = S("g", null, W), slipIn = S("g", null, slip); V4.draw(slipIn, [{ d: "M-250,-190 H250 V190 H-250 Z", fill: "#FBF5E4" }]); V4.txt(slipIn, "Stock prices", { y: -112, size: 66 }); // the same sheet that is tied to the bird later
  { const L = ["M-214,-82 H214"]; for (let r = 0; r < 5; r++) { const y = -38 + r * 44; L.push("M-206," + y + " q12,-14 24,0 t24,0 t24,0 t24,0 t24,0" + (r % 2 ? " t24,0" : "")); L.push("M96," + y + " h" + [92, 74, 88, 66, 82][r]); } S("path", { d: L.join(" "), fill: "none", stroke: "#5B4F3A", "stroke-width": 6, "stroke-linecap": "round" }, slipIn); }
  const PRICES = 10.62, BRU = 11.62, FAR = 12.5, MILES = 12.86, ring = V4.rings(W, C.red, 3); W.appendChild(mile.g);
  [w1.gp, w1.gw, w2.gp, w2.gw, f1.g, f2w.g, d1, d2, fizz[0].g, fizz[1].g, rimA, skyA].forEach((g) => V4.op(g, 0)); names.forEach(([g]) => V4.op(g, 0));
  Array.from(inA.childNodes).forEach((n) => { if (n !== pA && n !== skyA) V4.op(n, 0); });
  sc.on((t) => {
    const v = cam({ x: mid[0] - 62 + 8 * (t - T0), y: mid[1] - 92, s: 1.4 + 0.02 * (t - T0) }), k = 1 / v.s, g = seg(t, FAR, FAR + 0.75, E.io2), m = land(t, MILES);
    gd.setAttribute("d", gap.part(0, gap.L * g) || "M0,0"); gl.setAttribute("d", gap.part(0, gap.L * g) || "M0,0"); V4.op(gd, g > 0 ? 1 : 0); V4.op(gl, g > 0 ? 0.16 : 0); tick.forEach((p, i) => V4.op(p, seg(t, i ? FAR + 0.65 : FAR, i ? FAR + 0.8 : FAR + 0.15)));
    mile.at(mid[0], mid[1] + 92, { s: m.s * 0.68, o: m.o }); const s = land(t, PRICES, 0.45); V4.xf(slip, CITY.Brussels[0] - 262, CITY.Brussels[1] - 62, { s: s.s * 0.44, r: -4, o: s.o }); ring(t, BRU, CITY.Brussels[0], CITY.Brussels[1] + 34, 120);
    Object.keys(labs).forEach((q, i) => { const L = labs[q], on = i === 1 || i === 2; lab[i].at(CITY[q][0] + L[1] * k * 0.6, CITY[q][1] + 34 + L[2] * k * 0.78, { s: k * 1.05, o: on ? 1 : 0 }); V4.xf(dots[i], 0, 0, { o: on ? 1 : 0 }); });
  });
  sc.done(); return;
}
sc.on((t) => {
  const v = cam(view(t)), k = 1 / v.s;
  w1.poles.forEach((_, i) => w1.rise(i, (t - 5.45 - i * 0.25) / 0.4)); w1.wire.draw(0, w1.P.L * seg(t, 5.75, 8.35, E.lin));
  w2.poles.forEach((_, i) => w2.rise(i, (t - 9.7 - i * 0.082) / 0.4)); w2.wire.draw(0, w2.P.L * seg(t, 10.1, 11.55, E.lin));
  f1.paint(t * 330, 0, w1.P.L * seg(t, 5.9, 8.4, E.lin)); f2w.paint(-t * 330, 0, w2.P.L * seg(t, 10.3, 11.6, E.lin));
  const ld = seg(t, 12.4, 13.2) * (1 - seg(t, 18.3, 18.55)); [d1, d2].forEach((p) => V4.op(p, ld)); fizz.forEach((g, i) => { const e = i ? e2 : e1, q = (t * 5.3 + i * 0.5) % 1; g.at(e[0] + (i ? -82 : 50), e[1] + (i ? 74 : 82), ld * (0.35 + 0.65 * Math.max(0, Math.sin(q * Math.PI))) * (1 - seg(t, 18.5, 19)), 0.7 + 0.5 * q); });
  const g = seg(t, 14.62, 15.2, E.out3), pulse = 0.5 + 0.5 * Math.sin((t - 14.7) * 5.2), off = 1 - seg(t, 18.55, 18.95);
  gd.setAttribute("d", gap.part(0, gap.L * g) || "M0,0"); V4.op(gd, g * off); gl.setAttribute("d", gap.part(0, gap.L * g) || "M0,0"); V4.op(gl, g * off * (0.12 + 0.2 * pulse)); tick.forEach((p, i) => V4.op(p, seg(t, i ? 15.1 : 14.6, i ? 15.25 : 14.75) * off));
  const m = land(t, 16.52); mile.at(mid[0], mid[1] + 92 , { s: m.s * 0.68, o: m.o * off });
  Object.keys(labs).forEach((q, i) => { const L = labs[q], a = land(t, L[0]), out = i === 1 || i === 2 ? off : 1; const da = i ? a : land(t, 5.4); lab[i].at(CITY[q][0] + L[1] * k * 0.6, CITY[q][1] + (i === 1 || i === 2 ? 34 + L[2] * k * 0.78 : L[2] * k), { s: a.s * k * (i === 1 || i === 2 ? 1.05 : 1), o: a.o * out }); V4.xf(dots[i], 0, 0, { o: da.o * out }); });
  names.forEach(([g, a]) => V4.op(g, 0.62 * seg(t, a, a + 0.45) * (1 - seg(t, 11.9, 12.7))));
  // the towns stand up when they are named, and Aachen unfolds at the end
  [[tB, 8.15], [tA, 10.45]].forEach(([T, t0]) => { const u = E.back(clamp((t - t0) / 0.45, 0, 1)); T.g.setAttribute("transform", "translate(" + f2(T.cx) + "," + f2(T.cy) + ") scale(1," + f2(Math.max(0.01, u)) + ") translate(" + f2(-T.cx) + "," + f2(-T.cy) + ")"); V4.op(T.g, u > 0.02 ? 1 : 0); });
  const o = seg(t, 18.45, 19.36, E.in2), gone = 1 - seg(t, 18.35, 18.6); V4.op(skyA, seg(t, 18.38, 18.55)); rimA.setAttribute("rx", f2(165 + 1500 * o)); rimA.setAttribute("ry", f2(0.27 * AH + 1100 * o)); V4.op(rimA, seg(t, 18.38, 18.55)); [w1.gp, w1.gw, w2.gp, w2.gw, f1.g, f2w.g].forEach((g) => V4.op(g, gone)); tA.clip.setAttribute("rx", f2(165 + 1500 * o)); tA.clip.setAttribute("ry", f2(0.27 * AH + 1100 * o)); V4.op(tB.g, tB.g.__off === 1 ? 0 : 1);
}, 3.2, LEN + 1);
sc.done();
