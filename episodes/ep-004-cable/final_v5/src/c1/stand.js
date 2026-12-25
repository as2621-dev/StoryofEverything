// c1 "stand": shown in two spans, "standA" (paragraph 8) and "standB" (the end of paragraph 9), with the map of the wires between them: what a pigeon cannot do, told by changing the world behind one bird;
// then the wire closes the gap, the birds are out of work, and a spark runs under their feet.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 45.4, LEN = 23.55, sc = V4.scene("stand", LEN, { t0: T0, date: "1850", active: 0 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
if (PART === "standA") V4.wipe(sc); sc.date(57.2, "1851"); sc.theme(50.64, "navy", 0.2); sc.theme(51.98, "cream", 0.2);
// ================================================================ one bird, a changing world (45.4-57.5)
const ST = sc.world(T0, 57.75), base = rect(ST, 0, 0, 1920, 1080, "#E7DEC8"), sky = S("g", null, ST), W = S("g", null, ST);
const nightR = rect(sky, 0, 0, 1920, 1080, C.night), starG = S("g", null, sky), tw = V4.stars(starG, "st-stars", 170);
const sun = S("circle", { r: 150, fill: paper("#F1DCA2"), opacity: 0.95 }, sky), moon = S("g", null, sky); S("circle", { r: 96, fill: paper("#EFE7CF") }, moon); [[-30, -24, 17], [26, 20, 23], [-14, 38, 12]].forEach(([x, y, r]) => S("circle", { cx: x, cy: y, r, fill: "#D8CDAE" }, moon));
const clG = S("g", null, sky), blow = V4.clouds(clG, [[1, 330, 260, 560, -9], [2, 1620, 330, 520, -8], [3, 1080, 170, 430, -6]]);
// the sea that no pigeon can cross
const seaG = S("g", null, W), HX0 = -5200, HX1 = 9400, seaP = V4.sea(seaG, { x0: HX0, x1: HX1, y: 0, rows: 5, step: 78, wl: 190, amp: 13, to: 2700, colors: [C.sea[0], C.sea[1], C.sea[2], C.sea[3], C.sea[4]] });
const roof = S("g", null, W); V4.strip(roof, "loft", { x: 210, y: 179, tiles: [-1, 0] });
const post = S("g", null, W); V4.draw(post, [{ d: "M-58,0 H58 V900 H-58 Z", fill: "#7A5C3E" }, { d: "M-66,-2 H66 V46 H-66 Z", fill: "#8E6D4A" }, { d: "M-22,50 V900 M20,50 V900", stroke: "#5E452D", sw: 5, flat: true }, { d: "M-60,112 C-30,128 30,128 60,112 M-60,134 C-30,150 30,150 60,134 M-60,156 C-30,172 30,172 60,156", stroke: "#D8C396", sw: 13, flat: true }]);
const seaF = V4.sea(S("g", null, W), { x0: HX0, x1: HX1, y: 0, rows: 5, step: 150, wl: 230, amp: 14, to: 2700, colors: [C.sea[1], C.sea[2], "#688A9B", C.sea[3], C.sea[4]] });
// the signpost with two boards; the one that points back falls off
const sign = S("g", null, W); V4.draw(sign, [{ d: "M-12,0 V-470 H12 V0 Z", fill: "#7A5530" }]);
const bHome = S("g", null, sign), bAway = S("g", null, sign);
V4.draw(bHome, [{ d: "M-120,-52 H150 L206,0 L150,52 H-120 Z", fill: "#C89B63" }, { d: "M-106,-39 H145 L187,0 L145,39 H-106 Z", stroke: "#8A6238", sw: 3, flat: true }]); V4.txt(bHome, "Home", { x: 22, y: 20, size: 60, fill: C.red });
V4.draw(bAway, [{ d: "M120,-46 H-140 L-192,0 L-140,46 H120 Z", fill: "#BC9159" }, { d: "M107,-34 H-135 L-174,0 L-135,34 H107 Z", stroke: "#8A6238", sw: 3, flat: true }]); V4.txt(bAway, "Away", { x: -20, y: 18, size: 54 });
// the bird
const BH = 600, BW = BH * 970 / 973, birdG = S("g", null, W), bIm = V4.pic(birdG, "pigeon-stand", { h: BH, ax: 0.6, ay: 0.955 }), at = (fx, fy) => [(fx - 0.6) * BW, (fy - 0.955) * BH];
const eye = at(0.846, 0.068), lid = S("g", null, birdG); S("circle", { cx: eye[0], cy: eye[1], r: 19.5, fill: "#54687C" }, lid); S("path", { d: "M" + (eye[0] - 16) + "," + (eye[1] + 2) + " q16,12 32,0", fill: "none", stroke: "#2B3947", "stroke-width": 4, "stroke-linecap": "round" }, lid);
const nt = at(0.585, 0.878), ringD = "M" + f2(nt[0] - 66) + "," + f2(nt[1] + 6) + " c-6,-46 40,-66 82,-60 c50,8 72,40 58,72 c-14,34 -70,46 -112,32 c-32,-10 -40,-34 -28,-62", ringP = S("path", { d: ringD, fill: "none", stroke: C.red, "stroke-width": 8, "stroke-linecap": "round", pathLength: 100, "stroke-dasharray": "100 200" }, birdG);
const small = V4.tag(W, "A small note", { size: 40, color: C.red }), dayT = V4.tag(ST, "Only by day", { size: 62, color: C.red });
// a newspaper it could never lift
const news = S("g", null, W); { V4.draw(news, [{ d: "M-190,-250 H190 V250 H-190 Z", fill: "#F7F1E1" }]); V4.txt(news, "NEWS", { y: -162, size: 104, ls: 0.04 }); const L = ["M-164,-128 H164", "M-164,-120 H164"]; for (let c = 0; c < 2; c++) for (let r = 0; r < 14; r++) L.push("M" + (c ? 12 : -164) + "," + (-86 + r * 24) + " h" + (r % 5 === 4 ? 92 : 150)); S("path", { d: L.join(" "), fill: "none", stroke: "#6A5F4A", "stroke-width": 5, "stroke-linecap": "round", opacity: 0.62 }, news); }
const dusk = S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "#0E1A26" }, ST); ST.appendChild(dayT.g);
const hop = V4.path(V4.curve([[1000, 250], [1700, -120], [2600, -210], [3500, -70], [4150, 190]], 24)), hopP = S("path", { d: "M0,0", fill: "none", stroke: C.red, "stroke-width": 22, "stroke-linecap": "round", "stroke-dasharray": "0.1 66" }, W), xM = S("path", { d: "M-70,-70 L70,70 M70,-70 L-70,70", fill: "none", stroke: C.red, "stroke-width": 30, "stroke-linecap": "round" }, W);
const cam = V4.cam([[W, 1]]);
sc.on((t) => {
  const zoom = seg(t, 47.95, 49.0, E.io3) * (1 - seg(t, 49.85, 50.55, E.io2)), sea = seg(t, 53.75, 54.8, E.io3), far = seg(t, 54.75, 56.3, E.io3);
  cam({ x: 960 + 40 * zoom + 1560 * far + 6 * Math.sin(t * 0.4), y: 540 + 226 * zoom - 60 * far, s: 1 + 0.02 * seg(t, 45.5, 47.9) + 0.85 * zoom - 0.62 * far }); blow(t);
  const nt0 = win(t, 50.45, 52.3, 0.65, 0.45); nightR.setAttribute("opacity", f2(nt0)); V4.op(starG, nt0); tw(t); V4.op(dusk, 0.3 * nt0); V4.op(clG, 1 - nt0);
  const day = seg(t, 50.25, 51.1, E.in2), up = seg(t, 51.75, 52.6, E.out3); sun.setAttribute("cx", 1510); sun.setAttribute("cy", f2(t < 51.7 ? 280 + 900 * day : 1180 - 900 * up)); V4.xf(moon, 430, t < 51.7 ? 1180 - 890 * seg(t, 50.7, 51.4, E.out3) : 290 + 900 * seg(t, 51.8, 52.4, E.in2));
  // roof down, sea and harbour post up
  roof.setAttribute("transform", "translate(0," + f2(1050 * sea) + ")"); V4.op(roof, sea < 1 ? 1 : 0); const wy = 1000 + 820 * (1 - sea); V4.op(seaG, sea > 0 ? 1 : 0); seaG.setAttribute("transform", "translate(0," + f2(wy - 190) + ")"); seaP.paint(t); seaF.rows[0].parentNode.setAttribute("transform", "translate(0," + f2(wy) + ")"); V4.op(seaF.rows[0].parentNode, sea > 0 ? 1 : 0); seaF.paint(t + 2); V4.xf(post, 960, 806 + 900 * (1 - seg(t, 53.42, 54.0, E.out3)), { o: t > 53.42 ? 1 : 0 }); // the post is under its feet before the roof goes
  // the bird: it breathes, nods at each point, sleeps at night
  const sleep = seg(t, 50.85, 51.15) * (1 - seg(t, 51.95, 52.2)), blink = [46.6, 49.75, 53.6, 56.6].some((b) => t > b && t < b + 0.13) ? 1 : 0, j = land(t, 45.5, 0.45), sq = 1 + 0.006 * Math.sin(t * 2.4) - 0.03 * sleep;
  V4.xf(birdG, 960, 806, { sy: sq, sx: 2 - sq, r: 0.8 * Math.sin(t * 0.9) + 2.4 * sleep, s: 1 }); V4.op(lid, Math.max(blink, sleep));
  const rg = seg(t, 48.62, 49.25, E.io2); ringP.setAttribute("stroke-dasharray", f2(100 * rg) + " 200"); V4.op(ringP, rg * (1 - seg(t, 50.35, 50.6))); const sm = land(t, 48.98, 0.35); small.at(960 + nt[0] - 230, 806 + nt[1] + 6, { s: sm.s, o: sm.o * (1 - seg(t, 50.35, 50.6)) });
  const dl = land(t, 51.0, 0.35); dayT.at(1482, 262, { s: dl.s, o: dl.o * (1 - seg(t, 51.75, 51.95)) });
  const na = land(t, 47.62, 0.4), nd = clamp(t - 48.42, 0, 2); V4.xf(news, 470 - 60 * nd, 500 + 2100 * nd * nd, { s: na.s * 1.12, r: -6 - 70 * nd, o: na.o * (nd < 1 ? 1 : 0) });
  const sg = land(t, 52.0, 0.4), fall = clamp(t - 52.95, 0, 2), sway = Math.sin(clamp(t - 52.6, 0, 0.35) * 30) * 3 * win(t, 52.6, 52.95, 0.1, 0.05); V4.xf(sign, 612, 812 + 1050 * sea, { s: sg.s, o: sg.o * (sea < 1 ? 1 : 0) }); V4.xf(bHome, 0, -400); V4.xf(bAway, -70 * fall, -270 + 1500 * fall * fall, { r: sway - 95 * fall, o: fall < 1 ? 1 : 0 });
  const hu = seg(t, 55.05, 56.1, E.out2); hopP.setAttribute("d", hop.part(0, hop.L * hu) || "M0,0"); V4.op(hopP, hu > 0.01 ? 1 : 0); const e = hop.at(1), xx = land(t, 56.08, 0.35); V4.xf(xM, e[0], e[1], { s: xx.s, o: xx.o });
}, T0, 57.75);
// ================================================================ the wire closes the gap (57.3-68.93)
const WI = sc.world(57.2, 69.2), base2 = rect(WI, 0, 0, 1920, 1080, "#E7DEC8"), sky2 = S("g", null, WI), cl2 = S("g", null, WI), W2 = S("g", null, WI);
S("circle", { cx: 1500, cy: 260, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky2); const blow2 = V4.clouds(cl2, [[1, 260, 230, 580, -8], [2, 1050, 150, 520, -7], [3, 1900, 300, 520, -9], [4, 2300, 190, 400, -6]]);
V4.strip(W2, "fields", { w: 2800, x: -430, y: -424, tiles: [-1, 0, 1] }); rect(W2, -3400, 1066, 9000, 900, C.soil[1]);
const XS = []; for (let i = 0; i < 12; i++) XS.push(-1080 + i * 370); const pl = V4.poleLine(W2, { xs: XS, y: 952, h: 470, sag: 46 }), wR = V4.wire(pl.gw, pl.P, [["#3A2B1C", 6.1], [C.copper, 3.3]]), MIDX = 955, Lm = pl.lenAt(MIDX), fl = V4.flow(W2, pl.P, { color: C.copperLight, r: 5, gap: 74, halo: 0.35 }), join = V4.rings(W2, C.copper, 3), jg = V4.glow(W2, "copper", 95), run = V4.glow(W2, "copper", 88), run2 = V4.wire(W2, pl.P, [[C.copperLight, 20, 0.35], ["#FFF1D6", 7]]);
// three birds with nothing to do; the picture's note is masked off and the leg redrawn
const m = S("mask", { id: "st-nonote", maskUnits: "userSpaceOnUse", x: -300, y: -300, width: 600, height: 600 }, st.ctx.defs), SH = 178, SW = SH * 970 / 973, q = (fx, fy) => f2((fx - 0.62) * SW) + "," + f2((fy - 0.955) * SH);
S("rect", { x: -300, y: -300, width: 600, height: 600, fill: "#FFF" }, m); S("path", { d: "M" + q(0.5, 0.872) + " L" + q(0.65, 0.828) + " L" + q(0.672, 0.878) + " L" + q(0.52, 0.93) + " Z", fill: "#000" }, m);
const sit = [[764, 60.95, 0], [936, 61.75, 1], [1168, 62.35, 0]].map(([x, t0, k], i) => { const fly = V4.bird(W2, { w: 190 }), g = S("g", null, W2), inn = S("g", null, g), a = S("g", { mask: "url(#st-nonote)" }, inn); V4.pic(a, "pigeon-stand", { h: SH, ax: 0.62, ay: 0.955 }); S("path", { d: "M" + q(0.567, 0.835) + " L" + q(0.6, 0.93), stroke: "#CF5F4E", "stroke-width": SW * 0.024, "stroke-linecap": "round" }, inn); const lid = S("g", null, inn), ex = 0.226 * SW, ey = -0.887 * SH; S("circle", { cx: ex, cy: ey, r: 5.9, fill: "#54687C" }, lid); S("path", { d: "M" + f2(ex - 4.8) + "," + f2(ey + 0.6) + " q4.8,3.6 9.6,0", fill: "none", stroke: "#2B3947", "stroke-width": 1.3, "stroke-linecap": "round" }, lid); return { x, t0, k, i, fly, g, inn, lid }; });
const WINK = [[62.75, 66.55], [63.55, 67.35], [63.95, 66.95]];
const wireY = (x) => { const d = pl.lenAt(x); return pl.P.atL(d)[1]; };
const cam2 = V4.cam([[sky2, 0.03], [cl2, 0.4], [W2, 1]]);
const V2 = (t) => ({ x: track(t, [[57.3, 955], [60.6, 955], [63.2, 962, E.io3], [69, 966, E.lin]]), y: track(t, [[57.3, 545], [60.6, 545], [63.2, 520, E.io3], [69, 518, E.lin]]), s: track(t, [[57.3, 0.74], [60.5, 0.86, E.out2], [61.2, 0.9, E.io2], [63.3, 1.75, E.io3], [69, 1.86, E.lin]]) });
const RUN0 = 64.42, RUN1 = 65.72;
sc.on((t) => {
  cam2(V2(t)); blow2(t);
  XS.forEach((x, i) => { const k = i < 6 ? i : 11 - i; pl.rise(i, (t - 57.55 - k * 0.36) / 0.45); });
  const u = seg(t, 57.7, 60.05, E.lin); pl.wire.draw(0, Lm * u); wR.draw(pl.P.L - (pl.P.L - Lm) * u, pl.P.L);
  const tipL = pl.P.atL(Lm * u); jg.at(tipL[0], tipL[1], win(t, 59.75, 60.9, 0.3, 0.6), 0.8 + 0.7 * seg(t, 60.02, 60.2)); join(t, 60.05, MIDX, wireY(MIDX), 150);
  fl.paint(t * 380, 0, pl.P.L, seg(t, 60.1, 60.5) * (1 - 0.65 * seg(t, 63.4, 64.0)));
  const rx = mix(-300, 2300, (t - RUN0) / (RUN1 - RUN0)), on = t > RUN0 - 0.4 && t < RUN1 + 0.4, d = on ? pl.lenAt(rx) : 0, pt = on ? pl.P.atL(d) : [0, 0]; run.at(pt[0], pt[1], on ? 1 : 0, 1 + 0.12 * Math.sin(t * 31)); run2.draw(d - 230, d); run2.o(on ? 1 : 0);
  sit.forEach((b) => {
    const y = wireY(b.x), a = (t - b.t0) / 0.75, th = RUN0 + (b.x + 300) / 2600 * (RUN1 - RUN0);
    if (t < b.t0 - 0.05 || t > b.t0 + 0.75) V4.op(b.fly.g, 0); else { const v = clamp(a, 0, 1); b.fly.paint({ x: b.x - 520 * Math.pow(1 - v, 1.6) + 6, y: y - 78 - 420 * Math.pow(1 - v, 1.3), p: t * 5.4 + b.i * 0.3, r: -8 - 14 * v, note: false, o: win(a, -0.02, 1.02, 0.08, 0.06) }); }
    const h = clamp((t - th) / 0.42, 0, 1), jump = 30 * 4 * h * (1 - h), on2 = t > b.t0 + 0.71, set = Math.exp(-Math.max(0, t - b.t0 - 0.75) * 5) * Math.sin(Math.max(0, t - b.t0 - 0.75) * 22);
    const tn = b.k ? seg(t, 65.8, 66.02, E.lin) : 0; V4.op(b.lid, WINK[b.i].some((w) => t > w && t < w + 0.13) ? 1 : 0); // the middle bird turns to look where the spark went
    V4.xf(b.g, b.x, y - jump - 60 * tn * (1 - tn) + 3, { o: on2 ? 1 : 0, sx: b.k ? -1 + 2 * tn : 1, r: 3 * set + 5 * Math.sin(h * Math.PI) }); b.inn.setAttribute("transform", "scale(1," + f2((1 + 0.008 * Math.sin(t * 2.2 + b.i * 2)) * 100) / 100 + ")");
  });
}, 57.2, 69.2);
sc.done();
