// c1 "trip": shown in two spans, "tripA" (Reuter in Aachen) and "tripB" (from the pigeon house on), with the map between them. Reuter, his 45 birds in the loft at Aachen, and one day's round trip:
// by train to Brussels in a basket, a note on the leg, and home through the air. Everything happens in one long side view.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 17.4, LEN = 28.8, sc = V4.scene("trip", LEN, { t0: T0, date: "1850", active: 0 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
const TW = sc.world(T0, 46.3), sky = S("g", null, TW), clG = S("g", null, TW), W = S("g", null, TW);
S("circle", { cx: 520, cy: 270, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky);
const blow = V4.clouds(clG, [[1, 1500, 250, 640, -9], [2, 2300, 150, 560, -8], [3, 2950, 330, 520, -7], [4, 3500, 200, 420, -8], [1, 4000, 300, 600, -9], [2, 4500, 180, 580, -7], [3, 5000, 320, 540, -9], [1, 700, 200, 620, -8], [4, 200, 330, 400, -7]]);
// ground plan, left to right: Brussels, hill, fields, hill, Aachen with the loft in front of it
const RAIL = 958, AX = 5900, LX = 7400, LW = 927, LH = LW * 1210 / 2150, LY = 850 - LH;
rect(W, -2600, 1064, 14000, 1700, C.soil[1]); rect(W, -2600, 1330, 14000, 1400, C.soil[2]);
const cB = S("clipPath", { id: "tr-b" }, st.ctx.defs); S("path", { d: "M-3000,1500 V-400 H2950 L2990,480 C3070,490 3150,520 3205,564 V1500 Z" }, cB);
const cA = S("clipPath", { id: "tr-a" }, st.ctx.defs); S("path", { d: "M" + AX + ",1500 V704 C" + (AX + 26) + ",652 " + (AX + 92) + ",604 " + (AX + 176) + ",540 L" + (AX + 300) + ",420 V-400 H" + (AX + 7000) + " V1500 Z" }, cA);
V4.strip(S("g", { "clip-path": "url(#tr-b)" }, W), "brussels", { x: 1100, y: -162, tiles: [-1, 0, 1] });
V4.strip(W, "fields", { x: 3105, y: -162, tiles: [0, 1] });
V4.strip(S("g", { "clip-path": "url(#tr-a)" }, W), "aachen", { x: AX, y: -162, tiles: [0, 1] });
// one colour of earth under everything, from the street down
rect(W, -3000, 893, 6308, 190, C.soil[1]); rect(W, AX, 997, 7000, 90, C.soil[1]); rect(W, 3700, 1013, 1150, 70, C.soil[1]);
const MIR = { transform: "translate(8546,0) scale(-1,1)" }; [W, S("g", MIR, W)].forEach((G) => V4.tunnel(G, 3738, 948));
const smokeG = S("g", null, W), cT = S("clipPath", { id: "tr-t" }, st.ctx.defs), trainG = S("g", { "clip-path": "url(#tr-t)" }, W); S("rect", { x: 2300, y: 500, width: 2590, height: 700 }, cT); // nothing of it is seen before it leaves the tunnel
const train = V4.pic(trainG, "train", { w: 1120, ax: 0, ay: 0.93 });
// the open wagon with the basket, last in the train
const wag = S("g", null, trainG);
V4.draw(wag, [{ d: "M-46,-27 C-38,-8 -8,-8 4,-27", stroke: "#3A332A", sw: 3.2 }, { d: "M-22,-44 H-16.5 V-39 H2 V-31 H-16.5 V-26 H-22 Z", fill: "#3A332A" }, { d: "M0,-44 H356 V-22 H0 Z", fill: "#5B4632" }, { d: "M0,-44 H356", stroke: "#7C6146", sw: 5, flat: true }, { circle: [66, -24.5, 25], fill: "#2F2A23" }, { circle: [290, -24.5, 25], fill: "#2F2A23" }, { circle: [66, -24.5, 11], fill: "#A08E6E", flat: true }, { circle: [290, -24.5, 11], fill: "#A08E6E", flat: true }]);
const bask = V4.pic(wag, "basket", { w: 330, ax: 0.5, ay: 1 }); bask.at(178, -42);
const hillPcs = () => [{ d: "M2380,1110 C2560,800 2800,660 3090,646 C3360,634 3560,650 3696,742 L3716,1110Z", fill: "#BBC49C", flat: true }, { d: "M2520,1110 C2700,900 2920,770 3190,768 C3450,766 3600,800 3690,868 L3690,1110Z", fill: "#A2B27B", flat: true }, { d: "M2560,1110 C2760,985 3010,900 3260,905 C3470,908 3620,930 3690,960 L3690,1110Z", fill: "#8CA067", flat: true }];
const portal = [{ d: "M3650,742 H3738 V1004 H3650 Z", fill: "#B7AB94" }, { d: "M3638,722 H3750 V750 H3638 Z", fill: "#CFC5AE" }, { d: "M3650,790 H3738 M3650,834 H3738 M3650,878 H3738 M3650,922 H3738 M3650,966 H3738 M3694,750 V790 M3672,790 V834 M3716,790 V834 M3694,834 V878 M3672,878 V922 M3716,878 V922 M3694,922 V966", stroke: "#978A72", sw: 2.5, flat: true }];
const BU = [[2640, 960, 62, "#6F8655"], [2760, 905, 48, "#7E9460"], [2980, 812, 56, "#7E9460"], [3110, 800, 40, "#6F8655"], [3420, 800, 52, "#6F8655"], [3540, 842, 44, "#7E9460"], [2880, 1010, 70, "#61774A"], [3420, 990, 66, "#61774A"], [3560, 1010, 58, "#6F8655"]];
[W, S("g", MIR, W)].forEach((G) => { V4.draw(G, hillPcs()); BU.forEach(([x, y, r, c]) => V4.draw(G, [{ d: "M" + (x - r) + "," + y + " a" + r * 0.6 + "," + r * 0.6 + " 0 0 1 " + r * 0.7 + "," + (-r * 0.7) + " a" + r * 0.7 + "," + r * 0.7 + " 0 0 1 " + r * 1.1 + "," + r * 0.1 + " a" + r * 0.5 + "," + r * 0.5 + " 0 0 1 " + r * 0.4 + "," + r * 0.6 + "Z", fill: c }])); V4.draw(G, portal); V4.draw(G, [{ d: "M2360,1004 H3742 V1120 H2360 Z", fill: C.soil[1], flat: true }]); });
// the house with the loft, in front of the town
const backB = S("g", null, W), house = S("g", { transform: "translate(" + LX + "," + f2(LY) + ")" }, W);
V4.draw(house, [{ d: "M26," + f2(LH - 24) + " H" + (LW - 26) + " V" + f2(LH + 172) + " H26 Z", fill: "#D8C6A2" }, { d: "M26," + f2(LH + 128) + " H" + (LW - 26) + " V" + f2(LH + 172) + " H26 Z", fill: "#A89474", flat: true }]);
[120, 330, 540, 750].forEach((x) => V4.draw(house, [{ d: "M" + (x - 34) + "," + f2(LH + 18) + " h68 v92 h-68 Z", fill: "#EFE6CE" }, { d: "M" + (x - 26) + "," + f2(LH + 26) + " h52 v76 h-52 Z", fill: "#4B5C6B", flat: true }, { d: "M" + x + "," + f2(LH + 26) + " v76 M" + (x - 26) + "," + f2(LH + 60) + " h52", stroke: "#EFE6CE", sw: 5, flat: true }]));
S("image", { href: "assets/v4/loft.webp", x: 0, y: 0, width: LW, height: f2(LH), preserveAspectRatio: "none" }, house);
const homeG = V4.glow(W, "warm", 330), frontB = S("g", null, W);
const hole = (i) => [LX + LW * (0.585 + 0.072 * (i % 4)), LY + LH * (i < 4 ? 0.45 : 0.592)];
const flock = []; const fr = Kit.rng("c1-flock");
for (let i = 0; i < 45; i++) { const far = i % 3 === 0, d = fr() * 2 - 1; flock.push({ b: V4.bird(far ? backB : frontB, { w: 150 }), h: hole((i * 5) % 8), t0: 23.95 + 2.15 * Math.pow(i / 44, 0.85), dir: i % 2 ? 1 : -1, vx: 190 + 190 * fr(), vy: 170 + 150 * fr(), s: far ? 0.45 + 0.2 * fr() : 0.75 + 0.55 * fr(), ph: fr(), wob: d }); }
// labels and the one-way trail
const arc = V4.path(V4.curve([[2010, 560], [2500, -420], [3700, -1010], [5000, -1090], [6350, -900], [7420, -210], [7900, 330], [8076, 566]], 26));
const trail = S("path", { d: "M0,0", fill: "none", stroke: C.red, "stroke-width": 24, "stroke-linecap": "round", "stroke-dasharray": "0.1 74" }, W);
const tagB = V4.tag(W, "Brussels", { size: 62 }), tagA = V4.tag(W, "Aachen", { size: 62 }), tagH = V4.tag(W, "Home", { size: 66, color: C.red, point: "down" }), oneW = V4.txt(top, "Only one way", { size: 84, x: 0, y: 0 }), ring = V4.rings(W, C.red, 3);
const inHole = V4.pic(W, "pigeon-stand", { h: 52, ax: 0.6, ay: 0.955 }), hero = V4.bird(W, { w: 300 }); // home, with the note still on its leg
// Reuter: he sold news, and wanted to be first
const wash = rect(top, 0, 0, 1920, 1080, "#EFE6CE"); V4.op(wash, 0);
const news = S("g", null, top); { V4.draw(news, [{ d: "M-190,-250 H190 V250 H-190 Z", fill: "#F7F1E1" }]); V4.txt(news, "NEWS", { y: -162, size: 104, ls: 0.04 }); const L = []; [-128, -120].forEach((y) => L.push("M-164," + y + " H164")); for (let c = 0; c < 2; c++) for (let r = 0; r < 14; r++) L.push("M" + (c ? 12 : -164) + "," + (-86 + r * 24) + " h" + (r % 5 === 4 ? 92 : 150)); S("path", { d: L.join(" "), fill: "none", stroke: "#6A5F4A", "stroke-width": 5, "stroke-linecap": "round", opacity: 0.62 }, news); }
const ros = S("g", null, top); V4.draw(ros, [{ d: "M-34,40 L-58,150 L-30,132 L-8,156 L4,50 Z", fill: "#A93622" }, { d: "M34,40 L58,150 L30,132 L8,156 L-4,50 Z", fill: "#C03F27" }]); { let d = ""; for (let i = 0; i <= 48; i++) { const a = i / 48 * Math.PI * 2, r = i % 2 ? 84 : 74; d += (i ? "L" : "M") + f2(r * Math.cos(a)) + "," + f2(r * Math.sin(a)); } V4.draw(ros, [{ d: d + "Z", fill: "#C03F27" }, { circle: [0, 0, 58], fill: "#F7F1E1" }]); } V4.txt(ros, "1st", { y: 20, size: 60, fill: C.red });
const por = Kit.portrait(st, { src: "assets/portraits/reuter.jpg", name: "Julius Reuter", role: "Sold news", x: 1300, y: 440, w: 430, seed: 5 }); por.plate.querySelector(".kit-plate-name").style.fontSize = "46px"; por.plate.querySelector(".kit-plate-role").style.fontSize = "21px"; st.el.insertBefore(por.el, st.el.querySelector(".kit-vignette")); por.in(tl, sc.T(18.95)); por.out(tl, sc.T(22.75));
const cnt = V4.tag(top, "45 pigeons", { size: 96, w: 610 });
// ---------------------------------------------------------------- close on the hands
const HA = sc.world(38.05, 42.5), hW = S("g", null, HA);
rect(hW, -200, -200, 2320, 1480, "#DDE2D6"); S("circle", { cx: 1060, cy: 480, r: 470, fill: paper("#F1E3BB"), opacity: 0.75 }, hW);
const HX = -37, HY = 205, HWd = 1994, /* both sleeves run out of the frame */ HHt = HWd * 1014 / 2150, handPart = (id, pts) => { const cp = S("clipPath", { id }, st.ctx.defs); S("path", { d: V4.toD(pts.map(([x, y]) => [HX + x * HWd / 2150, HY + y * HHt / 1014])) + " Z" }, cp); const g = S("g", null, hW); S("image", { href: "assets/v4/pigeon-hands.webp", x: HX, y: HY, width: HWd, height: f2(HHt), "clip-path": "url(#" + id + ")" }, g); return g; };
// the cut runs around the right hand (picture pixels): beak, claws and note stay with the bird; only the thread is cut
const cutH = [[1320, -60], [1320, 300], [1240, 440], [1212, 540], [1212, 585], [1246, 592], [1270, 606], [1272, 655], [1275, 668], [1335, 672], [1345, 700], [1350, 1100]];
const hR = handPart("tr-hr", cutH.concat([[2300, 1100], [2300, -60]])), hL = handPart("tr-hl", cutH.map(([x, y]) => [x + 2, y - 2]).concat([[-100, 1100], [-100, -60]])), piv = [HX + 0.575 * HWd, HY + 0.6 * HHt];
const slip = S("g", null, hW), slipIn = S("g", null, slip); V4.draw(slipIn, [{ d: "M-250,-190 H250 V190 H-250 Z", fill: "#FBF5E4" }]); V4.txt(slipIn, "Stock prices", { y: -112, size: 66 });
{ const L = ["M-214,-82 H214"]; for (let r = 0; r < 5; r++) { const y = -38 + r * 44; L.push("M-206," + y + " q12,-14 24,0 t24,0 t24,0 t24,0 t24,0" + (r % 2 ? " t24,0" : "")); L.push("M96," + y + " h" + [92, 74, 88, 66, 82][r]); } S("path", { d: L.join(" "), fill: "none", stroke: "#5B4F3A", "stroke-width": 6, "stroke-linecap": "round" }, slipIn); }
const thread = S("path", { d: "M0,0", fill: "none", stroke: "#8A6238", "stroke-width": 5, "stroke-dasharray": "2 14", "stroke-linecap": "round" }, hW); hW.insertBefore(thread, hR); // behind the hand that holds the string

const cam = V4.cam([[sky, 0.02, 0.04], [clG, 0.36, 0.5, 0.5], [W, 1]]);
const nose = (t) => 4806 - 860 * (t - 35.35), wagX = (t) => nose(t) + 1082;
const ubk = (t) => { const b = clamp((t - 42.12) / 2.3, 0, 1); return b * b * (3 - 2 * b); };
const V = (t) => t > 41.9 && t < 43.7 ? (() => { const b = arc.at(ubk(t)), w = seg(t, 42.45, 43.7, E.io2); return { x: mix(b[0] + 170, 4982, w), y: mix(b[1] + 60, 40, w), s: Math.exp(mix(Math.log(1.02), Math.log(0.262), w)) }; })() : ({
  x: track(t, [[17.4, 6948], [19.95, 7004, E.lin], [22.7, 7030, E.lin], [23.95, 7825, E.io3], [27.7, 7805, E.lin], [29.5, 4990, E.io3], [31.9, 4982, E.lin], [33.4, 7880, E.io3], [34.5, 7872, E.lin], [35.5, 4560, E.io3], [36.5, 4600], [37.35, wagX(37.35) + 178, E.io2], [38.5, wagX(38.5) + 178, E.lin], [38.52, 2050], [42.05, 2050], [43.7, 4982, E.lin], [44.62, 7880, E.io2], [46.2, 7874, E.lin]]), // ahead of the zoom, so the bird stays in the picture
  y: track(t, [[19.4, 540], [22.7, 530], [23.95, 545, E.io3], [27.7, 535, E.lin], [29.5, 40, E.io3], [31.9, 40], [33.4, 572, E.io3], [34.5, 572], [35.5, 850, E.io3], [36.5, 856], [37.35, 862], [38.5, 867], [38.52, 560], [42.05, 560], [43.7, 40, E.lin], [44.95, 572, E.io3], [46.2, 570, E.lin]]),
  s: track(t, [[19.4, 1], [22.7, 1.03, E.lin], [23.95, 1.95, E.io3], [27.7, 1.86, E.lin], [29.5, 0.262, E.io3], [31.9, 0.267, E.lin], [33.4, 1.5, E.io3], [34.5, 1.55, E.lin], [35.5, 1.5, E.io3], [36.5, 1.5], [37.35, 2.35, E.io2], [38.5, 2.53, E.lin], [38.52, 1.05], [42.05, 1.05], [43.7, 0.262, E.lin], [44.95, 1.5, E.io3], [46.2, 1.56, E.lin]])
});
const puffs = []; for (let i = 0; i < 95; i++) puffs.push(S("circle", { fill: paper(i % 3 ? "#F2EDDF" : "#E4DCC8") }, smokeG));
const beat = V4.beats([[28, 3.2], [31.4, 3], [42, 5], [43.2, 3.6], [44.6, 3]]);
sc.on((t) => {
  const v = cam(V(t)), k = 1 / v.s; blow(t);
  // Reuter
  V4.op(wash, 0.5 * win(t, 19.0, 23.1, 0.5, 0.5));
  const n = land(t, 20.36), nx = seg(t, 22.7, 23.25, E.in2), q = land(t, 22.0, 0.35); V4.xf(news, 690 - 1300 * nx, 500, { s: n.s, r: -5 - 16 * nx, o: n.o }); V4.xf(ros, 872 - 1300 * nx, 640 - 60 * nx, { s: q.s * 1.12, r: 8, o: q.o });
  // the birds come out, forty-five of them
  const c = land(t, 24.36), N = Math.round(clamp(1 + 44 * seg(t, 24.3, 25.7, E.out2), 1, 45)); cnt.text.set(N + " pigeons"); cnt.at(560, 250, { s: c.s, o: c.o * (1 - seg(t, 27.4, 27.75)) });
  flock.forEach((f) => { const a = t - f.t0; if (a <= 0 || t > 28.6) { V4.op(f.b.g, 0); return; } const g = E.out2(clamp(a / 0.5, 0, 1)), x = f.h[0] + f.dir * f.vx * (a + 0.32 * a * a), y = f.h[1] - f.vy * a - 26 * a * a + 14 * Math.sin(a * 3 + f.ph * 6); f.b.paint({ x, y, s: f.s * (0.14 + 0.86 * g), p: a * 3.7 + f.ph, r: -14 + 8 * f.wob, flip: f.dir < 0, o: Math.min(1, a / 0.05), note: false }); });
  // one way: from Brussels to the loft
  const out = E.io2(clamp((t - 28.75) / 2.05, 0, 1)), back = clamp((t - 42.12) / 2.3, 0, 1), ub = back * back * (3 - 2 * back), wide = win(t, 28.6, 32.6, 0.4, 0.5), wide2 = win(t, 43.0, 44.9, 0.4, 0.4);
  const u = t < 38 ? out : ub, on = t > 28.7 && t < 31.6 ? 1 : t > 42.08 && t < 44.75 ? 1 : 0;
  if (on) { const a = arc.at(Math.max(0.001, u)), b2 = arc.at(Math.min(1, u + 0.012)), gone = 1 - (t < 38 ? seg(t, 30.72, 30.95) : seg(t, 44.35, 44.6)), scr = t < 38 ? 250 : mix(420, 250, seg(t, 42.7, 43.6)); hero.paint({ x: a[0], y: a[1], s: scr * k / 300 * (0.25 + 0.75 * gone), r: clamp(a[2] * 0.55, -26, 30), p: beat(t), o: gone > 0.02 ? 1 : 0, note: t > 38 }); } else V4.op(hero.g, 0);
  const d = on || wide > 0 || wide2 > 0 ? arc.part(0, arc.L * Math.max(0, u - 0.03)) : ""; trail.setAttribute("d", d || "M0,0"); const tro = t < 38 ? wide : win(t, 42.3, 44.4, 0.3, 0.3); trail.setAttribute("opacity", d ? f2(tro) : 0);
  const lb = win(t, 28.95, 32.3, 0.3, 0.3), l2 = win(t, 35.55, 36.5, 0.3, 0.3), l3 = win(t, 42.8, 43.95, 0.25, 0.25); tagB.at(2230, 1215, { s: k, o: Math.max(lb, l3) }); tagA.at(6760, 1215, { s: k, o: Math.max(lb, l3) });
  const o1 = land(t, 29.86); oneW.at(960, 132, { s: o1.s, o: o1.o * (1 - seg(t, 31.9, 32.2)) });
  const h1 = land(t, 30.76), h2 = land(t, 44.34), hs = t < 38 ? h1 : h2; tagH.at(LX + LW * 0.695, LY + 0.13 * LH - 72 * k, { s: hs.s * mix(k, 1 / 1.55, 0.35), o: hs.o * (t < 38 ? 1 - seg(t, 34.4, 34.7) : 1) });
  ring(t, t < 38 ? 30.8 : 44.42, hole(2)[0], hole(2)[1], 130 * k); inHole.at(hole(2)[0] + 2, hole(2)[1] + 25, { o: t > 44.5 ? 1 : 0, s: land(t, 44.5, 0.3).s }); homeG.at(LX + LW * 0.695, LY + LH * 0.42, 0.55 * Math.max(win(t, 30.75, 34.4, 0.3, 0.5), seg(t, 44.35, 44.8)) * (0.85 + 0.15 * Math.sin(t * 3)), 0.9 + 0.4 * (k - 0.6) / 3);
  // the train, with the basket on the last wagon
  const X = nose(t), run = t > 34.6 && t < 38.4; V4.op(trainG, run ? 1 : 0); if (run) { train.at(X, RAIL + 0.8 * Math.sin(t * 21)); V4.xf(wag, X + 1082, RAIL + 0.9 * Math.sin(t * 23 + 1)); }
  puffs.forEach((p, i) => { const tb = 34.7 + i * 0.036, a = t - tb; if (!run || a <= 0 || a > 1.7 || nose(tb) > 4540 || nose(tb) < 3860) { V4.op(p, 0); return; } p.setAttribute("cx", f2(nose(tb) + 112 + 30 * a)); p.setAttribute("cy", f2(RAIL - 172 - 110 * Math.pow(a, 0.75))); p.setAttribute("r", f2(FX.puffR(a / 1.7, 9, 31))); V4.op(p, 1); });
}, T0, 46.3);
sc.on((t) => {
  const z = 1 + 0.05 * seg(t, 38.1, 42.3, E.lin); hW.setAttribute("transform", "translate(960,560) scale(" + f2(z * 1000) / 1000 + ") translate(-960,-560)");
  const tug = win(t, 38.9, 40.0, 0.3, 0.3) * 2.0 * Math.sin((t - 38.9) * 9), away = seg(t, 41.55, 42.2, E.in2); hR.setAttribute("transform", "translate(" + f2(520 * away) + "," + f2(3 * Math.sin(t * 1.7) + 60 * away) + ") rotate(" + f2(tug) + " " + f2(piv[0]) + " " + f2(piv[1]) + ")"); hL.setAttribute("transform", "translate(0," + f2(3 * Math.sin(t * 1.7) - 26 * seg(t, 41.7, 42.3, E.in2)) + ")");
  const s = land(t, 40.0, 0.4), sx = 1512, sy = 356; V4.xf(slip, sx, sy, { s: s.s * 0.78, r: 3, o: s.o * (1 - seg(t, 41.75, 42.05)) }); thread.setAttribute("d", "M" + f2(HX + 0.565 * HWd) + "," + f2(HY + 0.65 * HHt) + " L" + (sx - 132) + "," + (sy + 152)); V4.op(thread, seg(t, 39.8, 40.05) * (1 - seg(t, 41.6, 41.8)));
}, 38.05, 42.5);
V4.slide(sc, TW, HA, 38.06, 0.42, "x", 1);
V4.slide(sc, HA, TW, 42.0, 0.4, "x", -1);
sc.done();
