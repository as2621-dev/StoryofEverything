// c3 "gum" (paragraphs 18-19, chapter 0-26.2): the chapter card; a bare wire that needs a coat; the map flies to Southeast Asia
// and opens into the forest; sap, gum, hot water, cold, the sea; and then the trees come down.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const LEN = 26.25, sc = V4.scene("gum", LEN, { date: "" }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
PANELS.card(sc, { n: 3, name: "The Cable", chapter: 0.8, at: 2.13, out: 4.4 });

// ================================================================ the bare wire (4.0-7.0): current leaks until a coat would hold it
const WA = sc.world(3.9, 7.05), wat = V4.deep(WA, { x0: -80, x1: 2000, y: -60, to: 1180, colors: [C.sea[2], C.sea[3], C.sea[4], C.sea[5]] });
const coat = S("g", null, WA); S("rect", { x: -80, y: 380, width: 2080, height: 360, fill: "#F4EFE2", opacity: 0.16 }, coat); S("path", { d: "M-80,380 H2000 M-80,740 H2000", fill: "none", stroke: "#F4EFE2", "stroke-width": 9, "stroke-dasharray": "46 26" }, coat);
const cc = S("clipPath", { id: "gu-coat" }, st.ctx.defs), ccR = S("rect", { x: -80, y: 200, width: 1, height: 720 }, cc); coat.setAttribute("clip-path", "url(#gu-coat)");
const bare = CableCutaway(st, { parent: WA, x: 1000, y: 560, scale: 1.55 }); ["iron", "hemp", "gum"].forEach((n) => { bare.layers[n].p.dx = -4200; }); bare.paint();
const bf = V4.flow(WA, V4.path([[-60, 560], [1980, 560]]), { color: "#FFD9A6", r: 11, gap: 96, halo: 0.4 });
const lr = Kit.rng("gu-leak"), leaks = []; for (let i = 0; i < 120; i++) leaks.push({ x: 1960 * lr(), ph: lr(), v: 0.42 + 0.3 * lr(), dx: (lr() - 0.3) * 150, dir: i % 2 ? 1 : -1, far: 190 + 260 * lr(), r: 7 + 6 * lr(), c: S("circle", { fill: "#FFB46E" }, WA), h: S("circle", { fill: "#FFB46E" }, WA) });
sc.on((t) => {
  wat.paint(t); bf.paint(t * 420); ccR.setAttribute("width", f2(2080 * seg(t, 5.62, 6.2, E.io2) + 1));
  leaks.forEach((q) => { const u = (t * q.v + q.ph) % 1, on = seg(t, 5.62, 6.2, E.io2) * 2080 - 80 > q.x ? 1 : 0, d = mix(60, on ? 142 : q.far, E.out2(u)), y = 560 + q.dir * d, o = Math.sin(Math.PI * u) * 0.95; [q.c, q.h].forEach((c, i) => { c.setAttribute("cx", f2(q.x + q.dx * u * (on ? 0.6 : 1))); c.setAttribute("cy", f2(y)); c.setAttribute("r", f2(q.r * (1 - 0.4 * u) * (i ? 2.7 : 1))); V4.op(c, o * (i ? 0.25 : 1)); }); });
}, 3.9, 7.05);

// ================================================================ the map flies to Southeast Asia (6.6-10.1)
const WB = sc.world(6.55, 10.15), mW = S("g", null, WB), proj = d3.geoMercator().center([60, 25]).scale(2750).translate([0, 0]).clipExtent([[-5400, -3800], [5400, 3800]]), gp = d3.geoPath(proj), P = (ll) => proj(ll);
S("rect", { x: -6000, y: -4200, width: 12000, height: 8400, fill: paper("#8FAFBB") }, mW); const l50 = gp(V4.landOf("50m"));
for (let i = 3; i > 0; i--) S("path", { d: l50, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * 26, "stroke-linejoin": "round" }, mW);
S("path", { d: l50, fill: "#1B2A33", opacity: 0.25, transform: "translate(6,9)" }, mW); S("path", { d: l50, fill: paper("#E3D8B6"), stroke: "#FFFDF4", "stroke-width": 3.5, "stroke-linejoin": "round" }, mW);
const TR = [[101.2, 5.2], [102.6, 3.9], [103.4, 2.2], [99.4, 2.0], [101.0, 0.0], [103.2, -2.2], [110.2, 1.4], [111.8, 0.3], [113.6, 1.6], [115.2, 0.4], [112.6, -1.6], [115.0, 3.6], [116.6, 4.6], [114.6, -1.0]].map((l) => P(l)).sort((a, b) => a[1] - b[1]).map((p) => V4.pic(mW, "forest-tree", { h: 118, ay: 0.98 }).at(p[0], p[1])), trP = TR.map((q) => /translate\(([-\d.]+),([-\d.]+)\)/.exec(q.g.getAttribute("transform")).slice(1).map(Number));
const PIN = P([102.6, 3.4]), sea1 = V4.txt(mW, "Southeast Asia", { size: 74, halo: "#EFE6CC", hw: 13 }), rg = V4.rings(mW, C.red, 3), LB = P([111.2, 10.4]);
const VB = (t) => ({ x: spline(t, [[6.5, -2560], [7.0, -2380], [7.7, -300], [8.45, 2060], [9.0, 2300], [9.6, 2290], [10.2, PIN[0] + 60]]), y: spline(t, [[6.5, -1470], [7.0, -1340], [7.7, -260], [8.45, 900], [9.0, 1010], [9.6, 1010], [10.2, PIN[1]]]), s: Math.exp(spline(t, [[6.5, -0.05], [7.0, -0.2], [7.7, -0.78], [8.45, -0.1], [9.0, 0.06], [9.6, 0.12], [10.2, 0.62]])) });
const camB = V4.cam([[mW, 1]], [0, 0]);
sc.on((t) => { const v = camB(VB(t)); TR.forEach((q, i) => { const l = land(t, 8.2 + i * 0.055, 0.36); q.at(trP[i][0], trP[i][1], { s: l.s, o: l.o }); }); const l = land(t, 8.78, 0.4); sea1.at(LB[0], LB[1], { s: l.s / v.s * 1.06, o: l.o }); rg(t, 9.2, PIN[0], PIN[1] - 40, 150 / v.s); }, 6.55, 10.15);

// ================================================================ the tree, the sap, the gum (9.6-14.1)
const WC = sc.world(9.55, 14.6), skyC = S("g", null, WC), jC = S("g", null, WC), tC = S("g", null, WC); rect(skyC, -400, -400, 2720, 1900, "#D9E2D3");
V4.strip(jC, "jungle", { x: -520, y: -420, w: 2960 });
const HT = 1500, CX = 960, CY = 700, G = V4.pic(tC, "gum-tree", { h: HT, ax: 0.513, ay: 0.655 }); G.at(CX, CY);
const gx = (u, v) => [CX + (u - 0.513) * G.w, CY + (v - 0.655) * G.h];
const sapP = [[[0.394, 0.453], [0.407, 0.474], [0.427, 0.4935], [0.451, 0.511], [0.471, 0.5225], [0.4876, 0.536], [0.5027, 0.5535], [0.5127, 0.567], [0.5164, 0.5825], [0.516, 0.61], [0.516, 0.633]], [[0.635, 0.4664], [0.615, 0.4885], [0.595, 0.503], [0.5715, 0.5225], [0.5513, 0.536], [0.5346, 0.5477], [0.5228, 0.563], [0.517, 0.5825], [0.516, 0.61], [0.516, 0.633]], [[0.402, 0.395], [0.4205, 0.416], [0.4473, 0.4335], [0.471, 0.453], [0.4876, 0.468], [0.496, 0.486], [0.496, 0.507]], [[0.6185, 0.364], [0.5916, 0.383], [0.565, 0.406], [0.541, 0.424], [0.532, 0.439], [0.532, 0.459]]].map((l) => V4.path(V4.curve(l.map((q) => gx(q[0], q[1])), 10)));
const sapF = sapP.map((p, i) => V4.flow(tC, p, { color: "#FFFFFF", r: i < 2 ? 5 : 4, gap: 44, halo: 0 })); // the sap itself is in the picture; the light on it runs down
const cupC = gx(0.513, 0.653), cup = S("g", { transform: "translate(" + f2(cupC[0]) + "," + f2(cupC[1]) + ")" }, tC), cR = 0.056 * G.w;
S("ellipse", { rx: f2(cR), ry: f2(cR * 0.30), fill: paper("#FFFBEF") }, cup); const brown = S("ellipse", { rx: f2(cR), ry: f2(cR * 0.30), fill: paper("#8F5A2C") }, cup), brS = S("path", { d: "M" + f2(-cR * 0.6) + "," + f2(-cR * 0.06) + " q" + f2(cR * 0.5) + "," + f2(-cR * 0.14) + " " + f2(cR * 1.0) + ",0", fill: "none", stroke: "#C48A50", "stroke-width": 7, "stroke-linecap": "round" }, cup), rip = [0, 1].map(() => S("ellipse", { fill: "none", stroke: "#E4D5AE", "stroke-width": 3 }, cup));
const drops = [0, 1, 2].map(() => S("path", { d: "M0,-15 C8,-2 9,4 0,10 C-9,4 -8,-2 0,-15 Z", fill: "#FFFDF4" }, tC));
// a lump of gum, in paper
const lump = (p) => { const g = S("g", { filter: Kit.filter(st.svg, "lift") }, p); V4.draw(g, [{ d: "M-190,40 C-214,-28 -168,-92 -96,-104 C-44,-128 34,-122 92,-98 C164,-86 214,-30 196,38 C188,92 116,112 44,104 C-30,120 -164,110 -190,40 Z", fill: "#7E4C24" }, { d: "M-168,14 C-176,-34 -132,-76 -82,-82 C-28,-104 40,-98 84,-78 C136,-66 172,-28 164,8 C120,-22 60,-30 6,-22 C-58,-34 -124,-20 -168,14 Z", fill: "#9C6334", flat: true }, { d: "M-118,-46 C-84,-74 -34,-80 8,-78 M44,-72 C80,-66 108,-50 124,-34", stroke: "#CF9459", sw: 10, flat: true }, { d: "M-120,58 C-60,78 20,84 96,64", stroke: "#643A19", sw: 9, flat: true }]); return g; };
const oC = S("g", null, WC), lp = S("g", null, oC); lump(lp); const tG = V4.tag(oC, "Gutta-percha", { size: 84 });
const camC = V4.cam([[skyC, 0.05, 0.05], [jC, 0.5, 0.6], [tC, 1]]);
sc.on((t) => {
  camC({ x: track(t, [[9.5, 900], [14.4, 990, E.lin]]), y: track(t, [[9.5, 470], [10.3, 500, E.out2], [11.9, 640, E.io3], [14.4, 662, E.lin]]), s: track(t, [[9.5, 0.80], [10.3, 0.86, E.out2], [11.9, 1.62, E.io3], [14.4, 1.7, E.lin]]) });
  sapF.forEach((f, i) => f.paint(t * (i < 2 ? 150 : 70) + i * 20, 0, null, seg(t, 9.9, 10.3) * (1 - seg(t, 11.4, 11.9))));
  drops.forEach((d, i) => { const u = (t * 1.15 + i / 3) % 1, a = gx(0.516, 0.598), b = gx(0.516, 0.648); d.setAttribute("transform", "translate(" + f2(a[0]) + "," + f2(mix(a[1], b[1], u * u)) + ")"); V4.op(d, t < 11.7 && t > 10.0 ? clamp(u * 5, 0, 1) : 0); });
  rip.forEach((r, i) => { const u = (t * 1.15 + i / 2) % 1; r.setAttribute("rx", f2(cR * (0.15 + 0.7 * u))); r.setAttribute("ry", f2(cR * 0.3 * (0.15 + 0.7 * u))); V4.op(r, t < 11.6 ? 0.9 * (1 - u) : 0); });
  const dry = seg(t, 10.95, 12.0); V4.op(brown, dry); V4.op(brS, seg(t, 11.6, 12.0));
  const u = seg(t, 12.18, 12.72, E.out3), s0 = land(t, 12.18, 0.55); V4.xf(lp, mix(960, 1480, u), mix(560, 440, u) + 5 * Math.sin(t * 1.6), { s: mix(0.35, 1.18, s0.s), r: mix(-24, -5, u), o: s0.o }); const q = land(t, 12.45); tG.at(1480, 700, { s: q.s, o: q.o });
}, 9.5, 14.62);

// ================================================================ hot water: soft as clay (13.9-17.6)
const WD = sc.world(13.85, 17.75), dW = S("g", null, WD); rect(dW, -200, -200, 2320, 1500, "#E9D5A6"); const sun = S("circle", { cx: 960, cy: 620, r: 560, fill: paper("#F3E0B0") }, dW), sun2 = S("circle", { cx: 960, cy: 700, r: 330, fill: paper("#F8EBC6") }, dW);
const HW = 2040, HH = HW * 966 / 2150, HX = 960 - HW / 2, HY = 1112 - HH, himg = (p, id, d) => { const cp = S("clipPath", { id }, st.ctx.defs); S("path", { d }, cp); const g = S("g", null, p); S("image", { href: "assets/v4/hands-gum.webp", x: HX, y: f2(HY), width: HW, height: f2(HH), "clip-path": "url(#" + id + ")" }, g); return g; }, hx = (u) => f2(HX + u * HW), hy = (v) => f2(HY + v * HH);
const steam = [0, 1, 2, 3, 4].map(() => S("path", { fill: "none", stroke: "#FFFFFF", "stroke-width": 15, "stroke-linecap": "round" }, dW));
const hands = himg(dW, "gu-h", "M" + hx(-0.1) + "," + hy(-0.3) + " H" + hx(1.1) + " V" + hy(1.2) + " H" + hx(0.80) + " V" + hy(0.70) + " H" + hx(0.60) + " V" + hy(0.63) + " L" + hx(0.575) + "," + hy(0.585) + " L" + hx(0.53) + "," + hy(0.53) + " H" + hx(0.42) + " V" + hy(0.63) + " H" + hx(0.2) + " V" + hy(1.2) + " H" + hx(-0.1) + " Z");
const bowl = himg(dW, "gu-b", "M" + hx(0.30) + "," + hy(0.76) + " H" + hx(0.70) + " V" + hy(1.1) + " H" + hx(0.30) + " Z");
const tS = V4.tag(dW, "Soft as clay", { size: 76 }), tHot = V4.tag(dW, "Hot water", { size: 60, color: C.red });
sc.on((t) => {
  const z = track(t, [[13.85, 1.0], [17.7, 1.045, E.lin]]); dW.setAttribute("transform", "translate(960,600) scale(" + f2(z * 1000) / 1000 + ") translate(-960,-600)");
  const dy = track(t, [[14.1, -50], [14.72, 150, E.io2], [15.1, 150], [15.75, -30, E.io3]]), kn = seg(t, 15.6, 15.9) * Math.sin((t - 15.6) * 6.2);
  hands.setAttribute("transform", "translate(960," + f2(HY + 0.4 * HH + dy) + ") rotate(" + f2(1.4 * kn) + ") scale(" + f2((1 + 0.035 * kn) * 1000) / 1000 + "," + f2((1 - 0.05 * kn) * 1000) / 1000 + ") translate(-960," + f2(-(HY + 0.4 * HH)) + ")");
  steam.forEach((p, i) => { const u = (t * 0.55 + i / 5) % 1, x = 760 + i * 100 + 12 * Math.sin(i * 2.2), y = +hy(0.76) - 14 - u * 210, k = 20 + 10 * u; p.setAttribute("d", "M" + f2(x) + "," + f2(y) + " q" + f2(k) + ",-34 0,-68 t0,-68"); V4.op(p, 0.62 * Math.sin(Math.PI * u)); });
  sun.setAttribute("r", f2(560 + 14 * Math.sin(t * 1.4)));
  const a = land(t, 14.6), b = land(t, 15.9); tHot.at(960, 1010, { s: a.s, o: a.o }); tS.at(1430, 232, { s: b.s, o: b.o });
}, 13.85, 17.75);

// ================================================================ it cools: hard again (17.3-19.8)
const WE = sc.world(17.3, 20.25), eW = S("g", null, WE); rect(eW, -200, -200, 2320, 1500, "#C6D5DA"); S("circle", { cx: 960, cy: 560, r: 520, fill: paper("#D6E2E4") }, eW); const fl = []; const er = Kit.rng("gu-snow"); for (let i = 0; i < 26; i++) fl.push([S("path", { d: "M0,-13 V13 M-11,-6.5 L11,6.5 M-11,6.5 L11,-6.5", stroke: "#FFFFFF", "stroke-width": 4, "stroke-linecap": "round", fill: "none" }, eW), er() * 1920, er() * 1080, 40 + 50 * er(), 0.6 + 0.8 * er()]);
V4.draw(eW, [{ d: "M-200,800 H2120 V872 H-200 Z", fill: "#8A6238" }, { d: "M-200,872 H2120 V1300 H-200 Z", fill: "#6E4C2B" }, { d: "M-200,814 H2120", stroke: "#B0834F", sw: 7, flat: true }]);
const barG = S("g", null, eW), bB = S("path", { fill: paper("#8A5528"), filter: Kit.filter(st.svg, "lift") }, barG), bT = S("path", { fill: "#B07B45", opacity: 0.8 }, barG), bD = S("path", { fill: "#5E3717", opacity: 0.35 }, barG);
const mal = S("g", null, eW); V4.draw(mal, [{ d: "M-17,-40 h34 v960 h-34 Z", fill: "#B58A57" }, { d: "M-138,-150 H138 V10 H-138 Z", fill: "#6A6F73" }, { d: "M-138,-150 H138 V-112 H-138 Z", fill: "#8F9599", flat: true }, { d: "M-138,-20 H138 V10 H-138 Z", fill: "#4E5357", flat: true }]);
const tock = [-1, 0, 1].map(() => S("path", { stroke: C.red, "stroke-width": 11, "stroke-linecap": "round", fill: "none" }, eW)), tH = V4.tag(eW, "Hard again", { size: 76 });
sc.on((t) => {
  const z = track(t, [[17.3, 1.0], [19.9, 1.04, E.lin]]); eW.setAttribute("transform", "translate(960,700) scale(" + f2(z * 1000) / 1000 + ") translate(-960,-700)");
  fl.forEach(([p, x, y, v, s]) => p.setAttribute("transform", "translate(" + f2(x + 14 * Math.sin(t + y)) + "," + f2((y + v * t) % 1120 - 20) + ") scale(" + f2(s) + ")"));
  const h = seg(t, 17.65, 18.45), soft = 1 - h, w = mix(430, 390, h), y0 = 800, H = mix(128, 172, h), r = mix(66, 14, h), wob = soft * 16, X = 960; // the soft slab stands up and squares off
  const e = (x, k) => f2(y0 - H + k + wob * Math.sin(x / 90 + 1) + soft * 26 * Math.pow((x) / w, 2));
  let d = "M" + (X - w) + "," + y0 + " V" + e(-w, r) + " Q" + (X - w) + "," + e(-w, 0) + " " + f2(X - w + r) + "," + e(-w + r, 0); for (let i = 1; i < 12; i++) { const x = mix(-w + r, w - r, i / 12); d += " L" + f2(X + x) + "," + e(x, 0); } d += " L" + f2(X + w - r) + "," + e(w - r, 0) + " Q" + (X + w) + "," + e(w, 0) + " " + (X + w) + "," + e(w, r) + " V" + y0 + " Z"; bB.setAttribute("d", d);
  bT.setAttribute("d", "M" + f2(X - w + 34) + "," + e(-w + 34, 24) + " Q" + X + "," + e(0, 14) + " " + f2(X + w - 34) + "," + e(w - 34, 24) + " L" + f2(X + w - 44) + "," + e(w - 44, 46) + " Q" + X + "," + e(0, 40) + " " + f2(X - w + 44) + "," + e(-w + 44, 46) + " Z"); bD.setAttribute("d", "M" + (X - w) + "," + (y0 - 34) + " H" + (X + w) + " V" + y0 + " H" + (X - w) + " Z");
  const hit = [18.84, 19.3], up = (a) => { const q = t - a; return q < 0 ? Math.pow(clamp(-q / 0.24, 0, 1), 2) : Math.pow(clamp(q / 0.24, 0, 1), 0.6); }, k = t < 18.35 ? 1.3 - 0.3 * seg(t, 18.1, 18.35) : Math.min(up(hit[0]), up(hit[1])) * (t > 19.3 ? 1.15 : 1);
  mal.setAttribute("transform", "translate(1712," + f2(800 - H - 138) + ") rotate(" + f2(30 * k) + ") translate(-480,0) rotate(-90)"); V4.op(mal, seg(t, 17.95, 18.15));
  tock.forEach((p, i) => { const q = t < 19.2 ? t - hit[0] : t - hit[1], u = clamp(q / 0.3, 0, 1), a = (-90 + (i - 1) * 34) * Math.PI / 180, r0 = 40 + 40 * E.out2(u), r1 = 90 + 60 * E.out2(u), x = 1180, y = 800 - 172 - 6; p.setAttribute("d", "M" + f2(x + r0 * Math.cos(a)) + "," + f2(y + r0 * Math.sin(a)) + " L" + f2(x + r1 * Math.cos(a)) + "," + f2(y + r1 * Math.sin(a))); V4.op(p, q > 0 && u < 1 ? 1 - u * u : 0); });
  const a = land(t, 18.86); tH.at(700, 470, { s: a.s, o: a.o });
}, 17.3, 20.25);

// ================================================================ sea water does not rot it (19.5-22.6): rope next to gum
const WF = sc.world(19.75, 22.65), fW = S("g", null, WF); rect(fW, -100, -100, 2120, 1300, "#D9E2D8"); const srf = V4.sea(fW, { x0: -60, x1: 1980, y: 96, rows: 1, wl: 150, amp: 11, to: 1200, colors: [C.sea[1]] }), dp = V4.deep(fW, { x0: -80, x1: 2000, y: 190, to: 1200, colors: [C.sea[2], "#6A8DA0", C.sea[3], C.sea[4]] });
V4.draw(fW, [{ d: "M-60,858 C200,828 420,846 700,834 C1000,820 1300,850 1560,832 C1760,820 1880,838 1990,830 V1200 H-60 Z", fill: "#B79F74" }, { d: "M-60,930 C260,902 560,934 900,914 C1260,894 1600,930 1990,904 V1200 H-60 Z", fill: "#9E8660", flat: true }]);
const weed = [[180, 850, 190], [250, 862, 140], [1720, 846, 210], [1790, 850, 150], [980, 842, 110]].map(([x, y, h], i) => ({ x, y, h, i, p: S("path", { fill: "none", stroke: i % 2 ? "#5F7F6A" : "#4F7060", "stroke-width": 15, "stroke-linecap": "round" }, fW) }));
const fish = [[1.0, 420, 62, "#C98B5A"], [0.8, 520, 46, "#D9B26A"], [1.15, 330, 40, "#8FA9B4"]].map(([v, y, s, c]) => { const g = S("g", null, fW); V4.draw(g, [{ d: "M-60,0 C-30,-34 34,-34 58,0 C34,34 -30,34 -60,0 Z", fill: c }, { d: "M50,0 L92,-28 L84,0 L92,28 Z", fill: c }, { circle: [-34, -7, 5], fill: "#242018", solid: true, flat: true }]); return { g, v, y, s: s / 60 }; });
// the rope: eight twisted pieces that fall apart; the gum bar: unchanged
const rope = []; for (let i = 0; i < 5; i++) { const g = S("g", null, fW), L = []; for (let k = 0; k < 5; k++) { const e = S("g", null, g); V4.draw(e, [{ d: "M-44,30 C-40,6 -8,-34 22,-36 C46,-36 48,-24 42,-14 C24,14 0,36 -24,38 C-40,39 -46,38 -44,30 Z", fill: k % 2 ? "#B08D5B" : "#A5824F", stroke: "#7D5F38", sw: 4 }, { d: "M-26,18 C-16,2 0,-16 20,-24", stroke: "#D6B985", sw: 6, flat: true }]); L.push({ e, k }); } rope.push({ g, i, L }); }
const bar2 = S("g", null, fW); V4.draw(bar2, [{ d: V4.rr(-290, -76, 580, 152, 14), fill: "#8A5528" }, { d: "M-262,-50 H262 L252,-26 H-252 Z", fill: "#B07B45", flat: true }, { d: "M-290,44 H290 V62 Q290,76 276,76 H-276 Q-290,76 -290,62 Z", fill: "#6B4120", flat: true }]);
const bub = []; const br = Kit.rng("gu-bub"); for (let i = 0; i < 22; i++) bub.push([S("circle", { fill: "none", stroke: "#EAF4F3", "stroke-width": 4 }, fW), 1050 + 460 * br(), 20.05 + 0.75 * br(), 8 + 12 * br(), 240 + 160 * br()]);
const tR = V4.tag(fW, "Rope", { size: 62 }), tB = V4.tag(fW, "Gum", { size: 62 }), okC = S("g", null, fW); V4.draw(okC, [{ circle: [0, 0, 62], fill: "#4E7A57" }, { d: "M-28,2 L-8,24 L30,-22", stroke: "#F4EFE2", sw: 15, flat: true }]);
sc.on((t) => {
  srf.paint(t); dp.paint(t); weed.forEach((w) => { const a = 26 * Math.sin(t * 1.3 + w.i); w.p.setAttribute("d", "M" + w.x + "," + w.y + " q" + f2(a) + "," + f2(-w.h * 0.3) + " " + f2(a * 0.4) + "," + f2(-w.h * 0.55) + " t" + f2(a) + "," + f2(-w.h * 0.45)); });
  fish.forEach((f, i) => V4.xf(f.g, 2150 - ((t - 19.2 + i * 1.1) * 330 * f.v) % 2500, f.y + 12 * Math.sin(t * 2 + i), { s: f.s * 1.25, r: 3 * Math.sin(t * 5 + i) }));
  const sk = seg(t, 19.85, 20.58, E.out2); V4.xf(bar2, 1310, mix(-140, 772, sk), { r: mix(-26, -3, sk) });
  rope.forEach((q) => { const u = seg(t, 20.72 + 0.09 * ((q.i * 3) % 5), 21.75 + 0.06 * ((q.i * 2) % 5), E.io2), side = q.i - 2; V4.xf(q.g, 600 + side * 130 + side * 26 * u, 806 + 5 * Math.sin(q.i * 2) + u * (6 + 12 * ((q.i * 7) % 3)), { r: u * [-13, 9, -6, 14, -10][q.i], o: 1 - 0.28 * u }); q.L.forEach(({ e, k }) => { const w = (k - 2) * 26, d = u * ((k * 7 + q.i * 3) % 5) / 4; V4.xf(e, w * (1 + 0.22 * u), u * (((k * 5 + q.i) % 4) * 9 - 12), { s: 1 - 0.34 * d, r: 26 * d * (k % 2 ? 1 : -1) }); }); });
  bub.forEach(([c, x, a, r, h]) => { const u = (t - a) / 1.3; c.setAttribute("cx", f2(x + 14 * Math.sin(t * 5 + a * 9))); c.setAttribute("cy", f2(720 - h * u * 1.6)); c.setAttribute("r", f2(r * (0.7 + 0.5 * clamp(u, 0, 1)))); V4.op(c, u > 0 && u < 1 ? 0.8 * Math.sin(Math.PI * u) : 0); });
  const a = land(t, 20.32), b = land(t, 20.6), k = land(t, 21.24, 0.45); tR.at(600, 930, { s: a.s, o: a.o }); tB.at(1310, 930, { s: b.s, o: b.o }); V4.xf(okC, 1600, 672, { s: k.s * 1.1, o: k.o });
}, 19.75, 22.65);

// ================================================================ the trees come down (22.2-26.25)
const WG = sc.world(22.15, LEN + 0.1), gS = S("g", null, WG), gJ = S("g", null, WG), gW = S("g", null, WG); rect(gS, -600, -600, 3120, 2300, "#D9E2D3"); V4.strip(gJ, "jungle", { x: -900, y: -470, w: 3300, tiles: [0, 1] });
const band = (y, c, s) => S("path", { d: "M-900," + y + " C-300," + (y - 26 + s) + " 300," + (y + 18) + " 900," + (y - 14) + " C1500," + (y - 40 + s) + " 2100," + (y + 16) + " 2900," + (y - 10) + " V1900 H-900 Z", fill: paper(c) }, gW);
const ROW = [{ y: 742, h: 470, x0: -560, dx: 176, n: 18, c: "#B3A06C" }, { y: 838, h: 700, x0: -470, dx: 292, n: 10, c: "#A28D5C" }, { y: 962, h: 980, x0: -330, dx: 452, n: 6, c: "#8F754C" }], T = [], rt = Kit.rng("gu-trees");
const stumpAt = (p, x, y, k) => { const g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") scale(" + f2(k) + ")" }, p); V4.draw(g, [{ d: "M-120,6 C-70,-8 -58,-40 -54,-104 L54,-104 C58,-40 72,-8 124,6 C60,22 -60,22 -120,6 Z", fill: "#A39183" }, { d: "M54,-104 C58,-40 72,-8 124,6 C96,13 60,18 24,19 C34,-30 30,-70 22,-104 Z", fill: "#877669", flat: true }, { ellipse: [0, -104, 54, 17], fill: "#E2C78F" }, { ellipse: [2, -104, 30, 9], fill: "#D2B277", flat: true }, { ellipse: [3, -104, 11, 3.5], fill: "#BE9A5F", flat: true }]); return g; };
ROW.forEach((R, ri) => { band(R.y - 26, R.c, ri * 9); const G1 = S("g", null, gW), G2 = S("g", null, gW); for (let i = 0; i < R.n; i++) { const x = R.x0 + i * R.dx + (rt() - 0.5) * R.dx * 0.4; if (ri === 2 && Math.abs(x - 960) < 330) continue; const y = R.y + 14 * rt(), h = R.h * (0.9 + 0.22 * rt()), pc = V4.pic(G2, "forest-tree", { h, ay: 0.985, flip: rt() < 0.5 }); T.push({ x, y, h, pc, st: stumpAt(G1, x, y, h / 1000), dir: rt() < 0.72 ? 1 : -1, t0: 24.0 + 0.95 * clamp((x + 560) / 3000, 0, 1) + 0.16 * rt() + (2 - ri) * 0.05 }); } });
band(1046, "#76593C", 0);
const cpS = S("clipPath", { id: "gu-st" }, st.ctx.defs); const SW = 690, SH = 292, sx0 = 960 - SW / 2, sy0 = 1150 - SH; S("path", { d: "M" + [[0, 0.80], [0.05, 0.71], [0.16, 0.55], [0.3, 0.36], [0.34, -0.1], [0.66, -0.1], [0.7, 0.36], [0.84, 0.55], [0.96, 0.7], [1, 0.8], [1, 1.02], [0, 1.02]].map((q) => f2(sx0 + q[0] * SW) + "," + f2(sy0 + q[1] * SH)).join(" L") + " Z" }, cpS);
const hs = S("g", null, gW); S("image", { href: "assets/v4/stump-grey.webp", x: sx0, y: f2(sy0), width: SW, height: f2(SH), preserveAspectRatio: "none", "clip-path": "url(#gu-st)" }, hs);
const hero = V4.pic(gW, "forest-tree", { h: 2050, ay: 0.985 }), notch = S("path", { fill: paper("#E2C78F") }, gW), axe = S("g", null, gW); V4.draw(axe, [{ d: "M-12,-26 L12,-26 L16,420 Q0,436 -16,420 Z", fill: "#A9804F" }, { d: "M-26,-34 L30,-34 L30,28 L-26,28 C-70,60 -118,66 -146,58 C-128,14 -128,-22 -146,-66 C-118,-72 -70,-66 -26,-34 Z", fill: "#8B9196" }, { d: "M-146,58 C-128,14 -128,-22 -146,-66 L-122,-62 C-108,-22 -108,14 -122,56 Z", fill: "#C9CFD1", flat: true }]);
const chips = []; const cr = Kit.rng("gu-chip"); for (let i = 0; i < 26; i++) chips.push([S("path", { d: "M-13,-5 L11,-8 L14,5 L-10,8 Z", fill: i % 2 ? "#E2C78F" : "#C9A86A" }, gW), i < 9 ? 22.72 : i < 17 ? 23.2 : 23.66, 260 + 420 * cr(), -(260 + 420 * cr()), 500 * (cr() - 0.5)]);
const cutC = S("clipPath", { id: "gu-cut", clipPathUnits: "objectBoundingBox" }, st.ctx.defs); S("rect", { x: -0.1, y: -0.1, width: 1.2, height: 0.985 }, cutC);
const fell = (pc, x, y, h, a, o, cut) => { if (cut) pc.im.setAttribute("clip-path", "url(#gu-cut)"); else pc.im.removeAttribute("clip-path"); pc.g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y - 0.1 * h) + ") rotate(" + f2(a) + ") translate(0," + f2(0.1 * h) + ")"); V4.op(pc.g, o); };
const camG = V4.cam([[gS, 0.03, 0.05], [gJ, 0.42, 0.5], [gW, 1]]), fall = (t, a) => { const u = clamp((t - a) / 0.62, 0, 1), b = clamp((t - a - 0.62) / 0.22, 0, 1); return 89 * u * u * u - 5 * Math.sin(Math.PI * b); };
sc.on((t) => {
  camG({ x: track(t, [[22.1, 1090], [23.75, 1060, E.lin], [25.0, 960, E.io3], [26.4, 960]]), y: track(t, [[22.1, 880], [23.75, 870, E.lin], [25.0, 640, E.io3], [26.4, 634, E.lin]]), s: track(t, [[22.1, 1.12], [23.75, 1.2, E.lin], [25.0, 0.80, E.io3], [26.4, 0.785, E.lin]]) });
  T.forEach((q) => { const a = fall(t, q.t0); fell(q.pc, q.x, q.y, q.h, a * q.dir, 1 - seg(t, q.t0 + 0.74, q.t0 + 1.0), t > q.t0 + 0.02); V4.op(q.st, t > q.t0 + 0.02 ? 1 : 0); });
  const a = fall(t, 23.84), hit = [22.72, 23.2, 23.66], n = hit.filter((h) => t >= h).length; fell(hero, 960, 1080, 2050, -a, 1 - seg(t, 24.62, 24.95), t > 23.86); V4.op(hs, t > 23.86 ? 1 : 0);
  notch.setAttribute("d", "M1019," + (878 - 11 * n) + " L" + (1016 - 30 * n) + ",890 L1025," + (902 + 11 * n) + " Z"); V4.op(notch, n && t < 23.86 ? 1 : 0);
  let sw = 1; hit.forEach((h) => { const q = t - h; if (q > -0.22 && q < 0.24) sw = q < 0 ? Math.pow(-q / 0.22, 1.6) : Math.pow(q / 0.24, 0.8); }); V4.op(axe, seg(t, 22.2, 22.4) * (1 - seg(t, 23.8, 23.95))); axe.setAttribute("transform", "translate(1262,1280) rotate(" + f2(-12 + 48 * sw) + ") translate(0,-430) scale(1.15)");
  chips.forEach(([p, h, vx, vy, w]) => { const q = t - h; if (q < 0 || q > 0.9) { V4.op(p, 0); return; } p.setAttribute("transform", "translate(" + f2(1024 + vx * q) + "," + f2(890 + vy * q + 1100 * q * q) + ") rotate(" + f2(w * q) + ")"); V4.op(p, 1 - seg(q, 0.6, 0.9)); });
}, 22.15, LEN + 0.1);

V4.slide(sc, WA, WB, 6.62, 0.4, "x", 1);
V4.iris(sc, WC, 9.6, 0.5, (t) => 960 + (PIN[0] - VB(t).x) * VB(t).s, (t) => 540 + (PIN[1] - 40 - VB(t).y) * VB(t).s);
V4.slide(sc, WC, WD, 14.1, 0.42, "x", 1); V4.slide(sc, WD, WE, 17.32, 0.38, "x", 1); V4.slide(sc, WE, WF, 19.8, 0.42, "y", 1); V4.slide(sc, WF, WG, 22.2, 0.4, "x", 1);
sc.done();
