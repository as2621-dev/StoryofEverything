// c0 "flight" (paragraphs 0-2, chapter 0.0-53.2): the whole journey in one flight. A pigeon over Brussels overtakes the
// train; one slow wingbeat against a message to Auckland; wires, sea cable and satellites come up under the same bird;
// then the camera falls from orbit to the sea floor, where the data really runs.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const LEN = 65.7, sc = V4.scene("flight", LEN, { date: "1850" }), top = sc.top, st = sc.st;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
const B2 = PART === "flight2"; // the film shows this scene twice: up to the message's arrival (that picture stays), then a new sheet from the wires on
const BY = 395; // the bird's height over the land worlds

// ================================================================ 1. Brussels, the fields and the train (0-15.8)
const L1 = sc.world(0, 15.9);
const sky1 = S("g", null, L1), cl1 = S("g", null, L1), W1 = S("g", null, L1);
S("circle", { cx: 1500, cy: 300, r: 165, fill: paper("#F1DCA2"), opacity: 0.9 }, sky1);
const blow1 = V4.clouds(cl1, [[1, 340, 210, 620, -8], [3, 1250, 330, 520, -6], [2, 1950, 190, 600, -9], [4, 2450, 380, 330, -5], [1, 2950, 240, 560, -8], [3, 3500, 330, 520, -7], [2, 4050, 200, 600, -9],
  [4, 700, -260, 420, -6], [1, 2300, -420, 760, -9], [2, 3050, -240, 640, -8], [3, 2700, -760, 780, -9], [1, 3300, -950, 820, -8], [4, 2100, -1050, 520, -7]]);
const clipB = S("clipPath", { id: "fl-brussels" }, st.ctx.defs); S("rect", { x: -3000, y: -400, width: 6250, height: 1900 }, clipB);
rect(W1, -2600, 1070, 11200, 900, C.soil[1]);
const bru = S("g", { "clip-path": "url(#fl-brussels)" }, W1);
V4.strip(bru, "brussels", { y: -162, tiles: [-1, 0, 1] });
V4.strip(W1, "fields", { x: 3250, y: -162, tiles: [0, 1] });
V4.tunnel(W1, 3738, 948); // the mouth the train came out of
const smokeG = S("g", null, W1), train = V4.pic(W1, "train", { w: 1120, ax: 1, ay: 0.93, flip: false });
train.im.setAttribute("transform", "translate(-1120,0) scale(-1,1)"); train.im.setAttribute("x", -1120 * 1);
// (the picture faces left; it is mirrored about its own middle so the engine leads to the right)
train.im.setAttribute("x", 0); train.im.setAttribute("transform", "scale(-1,1)");
const nose = (t) => 5220 + 115 * (t - 9), RAIL = 958;
const puffs = []; for (let i = 0; i < 60; i++) puffs.push(S("circle", { fill: paper(i % 3 ? "#F2EDDF" : "#E4DCC8") }, smokeG));
// the hill between the town and the fields; the railway comes out of a tunnel in its side
V4.draw(W1, [
  { d: "M2380,1110 C2560,800 2800,660 3090,646 C3360,634 3560,650 3696,742 L3716,1110Z", fill: "#BBC49C", flat: true },
  { d: "M2520,1110 C2700,900 2920,770 3190,768 C3450,766 3600,800 3690,868 L3690,1110Z", fill: "#A2B27B", flat: true },
  { d: "M2560,1110 C2760,985 3010,900 3260,905 C3470,908 3620,930 3690,960 L3690,1110Z", fill: "#8CA067", flat: true }
]);
const bush = (x, y, r, c) => V4.draw(W1, [{ d: "M" + (x - r) + "," + y + " a" + r * 0.6 + "," + r * 0.6 + " 0 0 1 " + r * 0.7 + "," + (-r * 0.7) + " a" + r * 0.7 + "," + r * 0.7 + " 0 0 1 " + r * 1.1 + "," + r * 0.1 + " a" + r * 0.5 + "," + r * 0.5 + " 0 0 1 " + r * 0.4 + "," + r * 0.6 + "Z", fill: c }]);
[[2640, 960, 62, "#6F8655"], [2760, 905, 48, "#7E9460"], [2980, 812, 56, "#7E9460"], [3110, 800, 40, "#6F8655"], [3420, 800, 52, "#6F8655"], [3540, 842, 44, "#7E9460"], [2880, 1010, 70, "#61774A"], [3420, 990, 66, "#61774A"], [3560, 1010, 58, "#6F8655"]].forEach((b) => bush(...b));
V4.draw(W1, [
  { d: "M3650,742 H3738 V1130 H3650 Z", fill: "#B7AB94" }, { d: "M3638,722 H3750 V750 H3638 Z", fill: "#CFC5AE" },
  { d: "M3650,790 H3738 M3650,834 H3738 M3650,878 H3738 M3650,922 H3738 M3650,966 H3738 M3650,1010 H3738 M3650,1054 H3738 M3672,966 V1010 M3716,966 V1010 M3694,1010 V1054 M3672,1054 V1100 M3716,1054 V1100 M3694,750 V790 M3672,790 V834 M3716,790 V834 M3694,834 V878 M3672,878 V922 M3716,878 V922 M3694,922 V966", stroke: "#978A72", sw: 2.5, flat: true }
]);
// a signpost on the hill
const sign = S("g", { transform: "translate(3300,905)" }, W1);
V4.draw(sign, [{ d: "M-11,0 V-370 H11 V0 Z", fill: "#7A5530" }, { d: "M-190,-372 H170 L232,-312 L170,-252 H-190 Z", fill: "#C89B63" }, { d: "M-176,-358 H164 L212,-312 L164,-266 H-176 Z", stroke: "#8A6238", sw: 3, flat: true }]);
V4.txt(sign, "Aachen", { x: -6, y: -312, size: 62 }); V4.txt(sign, "75 MILES", { x: -6, y: -276, size: 26, font: "mono", w: 600, ls: 0.12 });
const tBru = V4.tag(W1, "Brussels", { size: 66 }), t8 = V4.tag(W1, "8 hours", { size: 62, sub: "BY TRAIN", point: "down" });
const cam1 = V4.cam([[sky1, 0.05], [cl1, 0.35], [W1, 1]]);

// where the bird is, and where the camera looks
const slow = (t) => t < 13.9 ? t : t < 14.6 ? 13.9 + (t - 13.9) - (t - 13.9) * (t - 13.9) / 1.4 : 14.25; // the world's clock runs down
const xb = (t) => 480 * slow(t) - 200, yb = (t) => BY + 12 * Math.sin(t * 1.25) + 42 * seg(t, 9.5, 12);
const c1 = (t) => ({ x: xb(t) + spline(t, [[0, 90], [2.6, 220], [6, 290], [9, 430], [11, 330], [12.7, 70], [14.6, 90]]), y: spline(t, [[0, 452], [2.7, 540], [9, 545], [11.4, 520], [14, 520]]) - 1500 * seg(t, 13.95, 15.8, E.io3), s: spline(t, [[0, 1.62], [2.7, 1.0], [9.2, 1.0], [11.6, 1.09], [14, 1.12]]) });
sc.on((t) => {
  cam1(c1(t)); blow1(t);
  const N = nose(t); train.at(N, RAIL + 0.8 * Math.sin(t * 21));
  puffs.forEach((p, i) => { const tb = 4.2 + i * 0.2, a = t - tb; if (a <= 0 || a > 3.4) { V4.op(p, 0); return; } p.setAttribute("cx", f2(nose(tb) - 118 - 16 * a + 9 * Math.sin(i * 2.4 + a))); p.setAttribute("cy", f2(RAIL - 168 - 92 * Math.pow(a, 0.75))); p.setAttribute("r", f2(FX.puffR(a / 3.4, 9, 34))); V4.op(p, 1); });
  const b = land(t, 3.98); tBru.at(1990, 968, { s: b.s, o: b.o }); // on the ground under the street: in the sky the bird flew over it
  const h = land(t, 9.98); t8.at(N - 490, RAIL - 272, { s: h.s, o: h.o * (1 - seg(t, 13.9, 14.3)), r: -1.5 });
}, 0, 15.9);

// ================================================================ 3. wires, then a cable, then up (22.4-31.6)
const L2 = sc.world(22.3, 31.7);
const sky2 = S("g", null, L2), cl2 = S("g", null, L2), W2 = S("g", null, L2);
S("circle", { cx: 1420, cy: 330, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky2);
const blow2 = V4.clouds(cl2, [[2, 200, 230, 600, -8], [1, 1300, 180, 640, -7], [3, 2300, 300, 560, -8], [4, 3100, 200, 380, -6], [1, 3700, 260, 620, -8], [1, 2500, -420, 820, 0], [3, 3500, -560, 760, 0], [2, 2900, -980, 900, 0], [4, 3700, -1150, 640, 0], [1, 2400, -1500, 900, 0], [2, 3400, -1750, 900, 0]]);
rect(W2, -3400, 1068, 7000, 1400, C.soil[1]);
const clipF = S("clipPath", { id: "fl-fields" }, st.ctx.defs); S("path", { d: "M-3400,-400 H1500 C1900,520 2250,650 2480,860 L2690,946 L2760,1080 H-3400 Z" }, clipF);
const SEA = 948, FLOOR = 1335;
const clipW = S("clipPath", { id: "fl-water" }, st.ctx.defs); S("rect", { x: 2850, y: 0, width: 5000, height: 3000 }, clipW);
const waterG = S("g", { "clip-path": "url(#fl-water)" }, W2), water = V4.sea(waterG, { x0: 2760, x1: 7300, y: SEA, rows: 5, step: 74, wl: 150, amp: 11, to: 2300, colors: [C.sea[0], C.sea[1], C.sea[2], C.sea[3], C.sea[4]] });
// the land in section, its beach and the sea floor in front of the water
const floorY = (x) => x < 3500 ? mix(FLOOR - 0, FLOOR, 1) : FLOOR + 14 * Math.sin(x / 260) + 8 * Math.sin(x / 111);
const bedPts = [[2430, 1012], [2520, 975], [2640, 946], [2760, 936], [2870, 938], [2990, 968], [3110, 1050], [3240, 1160], [3380, 1262], [3520, 1322]]; for (let x = 3640; x <= 7300; x += 120) bedPts.push([x, floorY(x)]);
const bedC = V4.curve(bedPts, 8);
const under = (f) => V4.toD(bedC.map((p) => [p[0], p[1] + f(p[0])])) + " V2300 H2430 Z";
V4.draw(W2, [{ d: under(() => 0), fill: "#D3BC8C", flat: true }, { d: under((x) => 52 * seg(x, 2440, 2760)), fill: "#A98A62", flat: true }, { d: under((x) => 52 * seg(x, 2440, 2760) + 78 * seg(x, 2560, 3050)), fill: C.soil[1], flat: true }]);
const f2g = S("g", { "clip-path": "url(#fl-fields)" }, W2); V4.strip(f2g, "fields", { w: 3000, x: -560, y: 1080 - 3000 * 1210 / 2150 + 14, tiles: [-1, 0] });
V4.draw(W2, [{ d: "M-3400,1004 H2748 V1140 H-3400 Z", fill: C.soil[1], flat: true }]);
V4.draw(W2, [{ d: "M1980,1000 C2120,850 2280,742 2440,764 C2580,784 2690,870 2768,946 L2730,1002 Z", fill: "#A9B884", flat: true }, { d: "M2160,1002 C2300,880 2440,850 2560,876 C2660,898 2710,930 2752,962 L2720,1004 Z", fill: "#8FA36B", flat: true }]);
[[2250, 902, 44, "#7E9460"], [2380, 838, 36, "#6F8655"], [2500, 912, 50, "#61774A"], [2610, 936, 38, "#6F8655"], [2330, 960, 52, "#61774A"]].forEach(([x, y, r, c]) => V4.draw(W2, [{ d: "M" + (x - r) + "," + y + " a" + r * 0.6 + "," + r * 0.6 + " 0 0 1 " + r * 0.7 + "," + (-r * 0.7) + " a" + r * 0.7 + "," + r * 0.7 + " 0 0 1 " + r * 1.1 + "," + r * 0.1 + " a" + r * 0.5 + "," + r * 0.5 + " 0 0 1 " + r * 0.4 + "," + r * 0.6 + "Z", fill: c }]));
// poles and their wire, a cable house on the beach, and the cable
const XS = [190, 540, 890, 1240, 1590, 1940, 2290, 2620], pl = V4.poleLine(W2, { xs: XS, y: 946, h: 400, lead: [-600, 560], tail: [2790, 868] });
const hut = S("g", { transform: "translate(2800,942) scale(1.55)" }, W2); V4.draw(hut, SIG.station());
const spark2 = V4.flow(W2, pl.P, { color: C.copperLight, r: 5.5, gap: 58, halo: 0.35 }), sparkG = V4.glow(W2, "copper", 60);
const cabG = S("g", null, W2), cabPs = [["#2A2118", 17], ["#6B4B2F", 12], [C.copper, 4]].map(([c, w]) => S("path", { fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, cabG));
const ship = V4.pic(W2, "great-eastern", { w: 1050, ax: 0.5, ay: 0.955 }), clipW2 = S("clipPath", { id: "fl-water2" }, st.ctx.defs), waterG2 = S("g", { "clip-path": "url(#fl-water2)" }, W2), seaFront = V4.sea(waterG2, { x0: 2990, x1: 7300, y: SEA + 13, rows: 1, wl: 190, amp: 9, to: SEA + 40, colors: [C.sea[0]] });
seaFront.rows[0].setAttribute("opacity", 0.55); S("path", { d: V4.toD(bedC) + " V0 H2430 Z" }, clipW2);
const cabG2 = V4.glow(W2, "copper", 74);
const cam2 = V4.cam([[sky2, 0.05], [cl2, 0.45, 0.6, 0.75], [W2, 1]]), high = rect(L2, -20, -20, 1960, 1120, "#2F6078"); // the day turns to the blue of the planet as the bird climbs
const bedAt = (x) => { let i = 1; while (i < bedC.length - 1 && bedC[i][0] < x) i++; const a = bedC[i - 1], b = bedC[i]; return mix(a[1], b[1], (x - a[0]) / (b[0] - a[0])); };
const xb2 = (t) => 600 * (t - 22.9), xs = (t) => 3800 + 300 * (t - 26.4);
const c2 = (t) => ({ x: xb2(Math.min(t, 30.4)) + spline(t, [[22.4, 200], [25, 300], [27.2, 330], [28.6, 420], [30.2, 330]]), y: spline(t, [[22.4, 520], [26.4, 540], [28.3, 806], [29.35, 806]]) + track(t, [[22.3, B2 ? 0 : -1500], [23.7, 0, E.out3], [29.5, 0], [31.5, -4300, E.in2]]), s: spline(t, [[22.4, 1.12], [24.4, 1.0], [26.6, 1.0], [28.3, 0.7], [29.4, 0.7], [31, 0.9]]) });
sc.on((t) => {
  cam2(c2(t)); blow2(t); water.paint(t); seaFront.paint(t + 1.7); V4.op(high, seg(t, 30.12, 30.72));
  XS.forEach((x, i) => pl.rise(i, (t - 23.24 - i * 0.42) / 0.5));
  const reach = pl.P.L * seg(t, 23.5, 27.0, E.lin); pl.wire.draw(0, reach); spark2.paint(t * 640, 0, reach - 8);
  const tip = pl.P.atL(reach); sparkG.at(tip[0], tip[1], win(t, 23.5, 27.2, 0.2, 0.3), 1 + 0.15 * Math.sin(t * 23));
  // the cable: along the bed to where it touches down, then up in a curve to the ship's stern
  const X = xs(t), y = water.y(t); ship.at(X, y + 6 + 3 * Math.sin(t * 1.5), { r: 0.7 * Math.sin(t * 1.1), o: t > 26.04 ? 1 : 0 }); // it is still outside the frame then
  const td = X - 830, run = bedC.filter((p) => p[0] >= 2830 && p[0] < td).map((p) => [p[0], p[1] - 7]);
  if (t > 26.04 && run.length > 2) { const l = run[run.length - 1], pts = V4.curve([l, [td + 90, bedAt(td + 90) - 24], [X - 610, Math.min(SEA + 170, bedAt(X - 610) - 70)], [X - 512, SEA - 18]], 12), P = V4.path(run.concat(pts.slice(1))), vis = P.part(0, P.L); cabPs.forEach((p) => p.setAttribute("d", vis || "M-99,-99")); V4.op(cabG, 1); const u = (t * 0.62) % 1, q = P.at(E.lin(u)); cabG2.at(q[0], q[1], win(t, 27.9, 30.4, 0.3, 0.3) * win(u, 0, 1, 0.06, 0.06), 1); } else { V4.op(cabG, 0); cabG2.at(0, 0, 0); }
}, 22.3, 31.7);
// ================================================================ 2. one wingbeat (13.9-23.4)
const N2 = B2 ? sc.world(-3, -2) : sc.world(13.9, 23.5);
const nightR = rect(N2, 0, 0, 1920, 1080, C.night), starG = S("g", null, N2), twinkle = V4.stars(starG, "fl-stars", 190, [-60, -40, 1980, 1120]);
const gl = V4.globe(N2, { r: 420, x: 1340, y: 560, sea: "#2F6078", land: "#D8CBA2", lon: 10, lat: 25 });
const ROUTE = [[-0.1, 51.4], [-5.5, 48.6], [-10, 43], [-10.2, 37], [-5.6, 36], [4, 38], [11.5, 37.6], [22, 35], [31, 32.2], [32.6, 29.4], [38, 21], [43.2, 12.8], [52, 12.4], [63, 12], [78, 6.5], [92, 6.2], [99, 3.6], [104, 1.2], [106, -6], [111, -20], [114.5, -33], [121, -37], [141, -40.5], [150, -38], [152, -34.5], [164, -34.5], [174.8, -36.8]];
const gline = gl.line(ROUTE, [[C.tealLight, 22, 0.16], [C.teal, 9, 0.9], ["#CFFBF1", 4.5]]), ghead = V4.glow(gl.on, "teal", 62), gping = V4.rings(gl.on, C.tealLight, 3);
const cDot = [0, 1].map(() => S("circle", { r: 8, fill: "#FFF6E2", stroke: C.red, "stroke-width": 5 }, gl.on)), cLab = ["London", "Auckland"].map((s) => V4.txt(gl.on, s, { size: 40, fill: "#F6EFDD", halo: "#14222E", hw: 9 }));
const T0 = 14.7, T1 = 21.1, k18 = (t) => clamp((t - T0) / (T1 - T0), 0, 1) * 0.18, msg = (t) => clamp(k18(t) / 0.14, 0, 1); // the two run on one slowed clock: 0.14 s against 0.18 s
const race = S("g", null, N2), rows = [["MESSAGE, LONDON TO AUCKLAND", C.tealLight, 0.14], ["ONE WINGBEAT", "#9DB4C6", 0.18]].map(([s, c, v], i) => {
  const g = S("g", { transform: "translate(150," + (838 + i * 92) + ")" }, race);
  V4.txt(g, s, { x: 0, y: 0, a: "start", size: 25, font: "mono", w: 600, ls: 0.1, fill: "#E9E1CC" });
  S("rect", { x: 0, y: 18, width: 620, height: 16, rx: 8, fill: "#2B3D4C" }, g);
  return { bar: S("rect", { x: 0, y: 18, width: 0, height: 16, rx: 8, fill: c }, g), num: V4.txt(g, "0.00 s", { x: 648, y: 38, a: "start", size: 44, fill: "#F6EFDD" }), v };
});
sc.on((t) => {
  const a = win(t, 13.95, 23.4, 1.25, 0.95); nightR.setAttribute("opacity", f2(a)); V4.op(starG, a); twinkle(t); starG.setAttribute("transform", "translate(0," + f2(60 * seg(t, 13.9, 16.4, E.out3) - 40 * seg(t, 22, 23.4)) + ")");
  const u = msg(t), h = gline.at(u), gy = track(t, [[14.1, 1560], [16.0, 560, E.out3], [22.0, 560], [23.3, 1650, E.in3]]);
  gl.look(track(t, [[14.0, -14], [T0, 6], [19.6, 158, E.sine], [22.4, 163]]), track(t, [[T0, 30], [17.6, 8], [19.6, -18]]), 420, 1340, gy);
  gline.paint(0, u); const p = gl.xy(h); ghead.at(p[0], p[1], p[2] && t > T0 ? 1 - 0.75 * seg(t, 19.7, 20.4) : 0, 1 + 0.12 * Math.sin(t * 9));
  [[-0.1, 51.5], [174.8, -36.9]].forEach((ll, i) => { const q = gl.xy(ll), v = i ? land(t, 19.62) : { s: 1, o: seg(t, 14.6, 15.1) }; cDot[i].setAttribute("cx", f2(q[0])); cDot[i].setAttribute("cy", f2(q[1])); V4.op(cDot[i], q[2] ? v.o : 0); cLab[i].at(q[0] + (i ? -26 : 0), q[1] + (i ? 62 : -26), { o: q[2] ? v.o : 0 }); });
  const q = gl.xy([174.8, -36.9]); gping(t, 19.66, q[0], q[1], 170);
  V4.op(race, win(t, 15.0, 22.5, 0.5, 0.5));
  rows.forEach((r) => { const v = Math.min(k18(t), r.v); r.bar.setAttribute("width", f2(620 * v / 0.18)); r.num.set(v.toFixed(2) + " s"); });
}, 13.9, 23.5);

const night3 = sc.world(30.3, 40.4), nr3 = rect(night3, 0, 0, 1920, 1080, C.night), st3 = S("g", null, night3), tw3 = V4.stars(st3, "fl-space", 230, [-80, -700, 2000, 1500]);
sc.on((t) => { const a = win(t, 29.95, 40.35, 0.1, 0.5); nr3.setAttribute("opacity", f2(a)); V4.op(st3, a); tw3(t); st3.setAttribute("transform", "translate(0," + f2(-420 * (1 - seg(t, 30, 32.2, E.out3)) + 40 - 500 * seg(t, 39.4, 40.4, E.in2)) + ")"); }, 30.3, 40.4);

// ================================================================ 4. the sky full of satellites (30.6-40.4)
const SP = sc.world(30.3, 40.45), spW = S("g", null, SP), behind = S("g", null, spW);
// the climb: the day is a thin shell. Its edge sinks through the frame as a curve with space above it, and what was sky becomes the blue Earth
const spUp = (t) => 1030 * (1 - seg(t, 30.28, 32.25, E.out3)), upC = S("path", { "clip-rule": "evenodd" }, S("clipPath", { id: "fl-up" }, st.ctx.defs)); night3.setAttribute("clip-path", "url(#fl-up)");
const limb = V4.globe(spW, { r: 1650, x: 960, y: 2330, sea: "#2F6078", land: "#CDBF95", lon: -30, lat: -24, flat: true, shade: 0 }), limbIn = S("g", null, limb.g); Array.from(limb.g.childNodes).slice(1, -1).forEach((n) => limbIn.appendChild(n)); // everything but the ring of air around it
const sw = V4.swarm(spW, { n: 1500, r: 2.6, behind, color: "#F3F7F2", speed: 0.035 });
const beamG = S("g", null, spW), satG = S("g", null, spW);
const SATS = [[330, 300, 0.62, 31.72], [1230, 190, 0.78, 31.8], [1560, 400, 0.66, 31.9], [560, 130, 0.44, 31.98], [1000, 420, 0.42, 32.05], [1760, 200, 0.42, 32.1], [130, 470, 0.4, 32.16], [1390, 80, 0.36, 32.22], [90, 150, 0.4, 32.28], [820, 80, 0.32, 32.34], [1180, 500, 0.3, 32.4], [480, 520, 0.32, 32.46], [1840, 470, 0.32, 32.5]];
const sats = SATS.map(([x, y, s, t0], i) => { const p = V4.pic(satG, "starlink", { w: 235, ay: 0.7 }); return { p, x, y, s, t0, i, pos: (t) => [x + 13 * (t - 32) * (0.5 + s), y + 7 * Math.sin(t * 0.7 + i)] }; });
const hero = V4.pic(satG, "starlink", { w: 290, ax: 0.62, ay: 0.86 }), heroGl = V4.glow(satG, "white", 230), heroPos = (t) => [760 + 14 * (t - 32), 390 + 8 * Math.sin(t * 0.8)];
const CITY = [[-0.1, 51.5], [-9.1, 38.7], [2.3, 48.8], [-74, 40.7], [13.4, 52.5], [-21.9, 64.1], [-43, 60], [-52.7, 47.5], [18, 59.3], [-3.7, 40.4], [-63.6, 44.6], [24, 38], [-17, 28]];
const beams = CITY.map((ll, i) => { const g = S("g", null, beamG), a = S("path", { fill: "none", stroke: C.tealLight, "stroke-width": 12, "stroke-opacity": 0.16, "stroke-linecap": "round" }, g), b = S("path", { fill: "none", stroke: C.tealLight, "stroke-width": 4.5, "stroke-linecap": "round", "stroke-dasharray": "26 24" }, g), d = V4.glow(g, "teal", 34); return { ll, g, a, b, d, sat: i === 0 ? null : sats[i % sats.length], t0: 34.3 + i * 0.29 }; });
const spCam = (t) => { const z = 1 + 0.05 * seg(t, 31, 39) + 2.4 * seg(t, 39.45, 40.45, E.in2); return [z, 960, 1080 + 30 * seg(t, 31, 39)]; };
sc.on((t) => {
  const up = spUp(t), z = spCam(t)[0], cy = 540 + z * (1790 - 420 * seg(t, 39.45, 40.45, E.in2) - up), R = 1650 * z;
  upC.setAttribute("d", "M-20,-20 H1940 V1100 H-20 Z" + (t < 31.4 ? " M" + f2(960 - R) + "," + f2(cy) + " a" + f2(R) + "," + f2(R) + " 0 1 0 " + f2(2 * R) + ",0 a" + f2(R) + "," + f2(R) + " 0 1 0 " + f2(-2 * R) + ",0 Z" : "")); V4.op(limbIn, seg(t, 30.6, 30.9));
  spW.setAttribute("transform", "translate(960,540) scale(" + f2(z * 100) / 100 + ") translate(" + f2(-960) + "," + f2(-540 - 420 * seg(t, 39.45, 40.45, E.in2) - up) + ")");
  limb.look(-34 + (t - 30) * 0.9, -24, 1650, 960, 2330);
  sw.paint(t, seg(t, 31.6, 33.4), 960, 2330, 1650, 1.15, -0.5 + t * 0.012);
  const dim = 1 - 0.55 * seg(t, 39.0, 39.4);
  sats.forEach((s) => { const v = land(t, s.t0 - 0.1, 0.35), q = s.pos(t); s.p.at(q[0], q[1], { s: s.s * v.s, o: v.o * dim, r: -8 + 5 * Math.sin(t * 0.4 + s.i * 1.7) }); });
  const hp = heroPos(t); hero.at(hp[0], hp[1] + up / z, { sx: seg(t, 31.42, 31.74, E.out2), r: -6 + 3 * Math.sin(t * 0.5), o: (t > 31.42 ? 1 : 0) * dim }); heroGl.at(hp[0], hp[1] - 60 + up / z, 0.8 * win(t, 31.18, 32.1, 0.2, 0.6), 1);
  beams.forEach((b) => {
    const u = seg(t, b.t0, b.t0 + 0.75, E.out2), off = seg(t, 38.98 + (b.t0 - 34.3) * 0.12, 39.2 + (b.t0 - 34.3) * 0.12), al = (u > 0 ? 1 : 0) * (1 - off), a = limb.xy(b.ll);
    if (al <= 0 || !a[2]) { V4.op(b.g, 0); return; }
    const e = b.sat ? b.sat.pos(t) : hp, tx = e[0], ty = e[1] + (b.sat ? 72 * b.sat.s : 30), X = mix(a[0], tx, u), Y = mix(a[1], ty, u), d = "M" + f2(a[0]) + "," + f2(a[1]) + " L" + f2(X) + "," + f2(Y);
    b.a.setAttribute("d", d); b.b.setAttribute("d", d); b.b.setAttribute("stroke-dashoffset", f2(-t * 230)); b.d.at(a[0], a[1], 0.9, 1); V4.op(b.g, al);
  });
}, 30.3, 40.45);

// ================================================================ the bird itself, through all of it
const birdG = sc.world(0, 31.7), bird = V4.bird(birdG, { w: 390 }), t2 = V4.tag(birdG, "2 hours", { size: 62, sub: "BY PIGEON" });
const streaks = []; const rs = Kit.rng("fl-wind"); for (let i = 0; i < 9; i++) streaks.push([S("path", { stroke: "#FFFDF4", "stroke-width": 3 + rs() * 2, "stroke-linecap": "round", fill: "none" }, birdG), 110 + rs() * 400, rs(), 90 + rs() * 150, 0.55 + rs() * 0.5]);
const pn = (t) => t < 13.9 ? 4.4 * t + 0.246 : t < 14.6 ? 4.4 * 13.9 + 0.246 + 4.4 * (t - 13.9) - (4.4 - 1 / 6.5) * (t - 13.9) * (t - 13.9) / 1.4 : !B2 ? 63 + E.lin(Math.min(1, (t - 14.6) / 6.5)) : 66.277 + 4.4 * (t - 22.1);
const pose = (t) => { // on screen: x, y, scale
  if (t < 13.9) { const c = c1(t); return [960 + (xb(t) - c.x) * c.s, 540 + (yb(t) - c.y) * c.s, c.s, -2.5 + 2 * Math.sin(t * 0.8)]; }
  const a0 = (() => { const k = c1(13.9); return [960 + (xb(13.9) - k.x) * k.s, 540 + (yb(13.9) - k.y) * k.s, k.s, -2.5 + 2 * Math.sin(13.9 * 0.8)]; })(), n = [520, 492, 1.62, -7];
  if (t < 22.3) return mix(a0, n, seg(t, 13.9, 16.0, E.io2)).map((v, i) => i === 1 ? v + 5 * Math.sin((t - 13.9) * 0.9) * seg(t, 14.5, 16) : v);
  const land2 = spline(t, [[22.3, B2 ? [660, 395, 1.04, -3] : [n[0], n[1] + 5 * Math.sin(8.4 * 0.9), n[2], n[3]]], [23.9, [700, 395, 1.02, -3]], [26.5, [770, 385, 1.0, -1]], [28.2, [640, 235, 0.72, -2]], [29.4, [650, 235, 0.74, -8]], [30.5, [700, 400, 0.95, -26]]]);
  land2[1] += 9 * Math.sin((t - 22.3) * 1.25);
  return mix(land2, [heroPos(31.42)[0], heroPos(31.42)[1], 1.0, -34], seg(t, 29.5, 31.3, E.io2)).map((v, i) => i === 3 ? v + 28 * seg(t, 31.1, 31.42) : v);
};
sc.on((t) => {
  const q = pose(t), fl = clamp((t - 31.14) / 0.28, 0, 1);
  bird.paint({ x: q[0], y: q[1], s: q[2], r: q[3], p: t < 30.9 ? pn(t) : Math.min(pn(t), Math.ceil(pn(30.9))), o: fl >= 1 ? 0 : 1 });
  if (fl > 0) bird.g.setAttribute("transform", bird.g.getAttribute("transform") + " scale(" + f2(1 - fl) + ",1)");
  const h = land(t, 12.68); t2.at(q[0] + 400 * q[2], q[1] - 40, { s: h.s, o: h.o * (1 - seg(t, 14.15, 14.55)), r: 1.5 });
  const wv = t < 13.9 ? 1 : t < 23.4 ? 0 : t < 29.6 ? 1 : 0, wa = win(t, 0.4, 13.9, 1, 0.3) + win(t, 23.6, 29.8, 0.6, 0.3);
  streaks.forEach(([p, y, ph, L, v]) => { const u = ((t * v * 0.9 + ph) % 1), x = 2150 - u * 2500; p.setAttribute("d", "M" + f2(x) + "," + f2(y) + " h" + f2(L)); V4.op(p, 0.5 * wa * Math.sin(Math.PI * u)); });
}, 0, 31.7);

// ================================================================ 5. the fall: clouds, the surface, the dark, the sea floor (39.9-47.9)
const BA = sc.world(40.15, 48.6), baSky = S("g", null, BA), BW = S("g", null, BA);
rect(baSky, 0, 0, 1920, 1080, "#E7DEC8");
const SL = -2600, X0 = 2660;
const blow5 = V4.clouds(BW, [[1, -2050, -2980, 1500, 10], [3, 260, -3080, 1250, 12], [2, 1500, -2930, 1150, 9]].map((c) => [c[0], c[1] - 440, c[2], c[3], c[4]]));
const wt = V4.sea(BW, { x0: -5200, x1: 5200, y: SL, rows: 2, step: 90, wl: 170, amp: 14, to: 700, colors: [C.sea[0], C.sea[1]] });
const dp = V4.deep(BW, { x0: -5200, x1: 5200, y: SL + 190, to: 700, at: [0, 230, 520, 860, 1240, 1650, 2080], colors: [C.sea[2], C.sea[3], C.sea[4], C.sea[5], C.sea[6], C.sea[7], C.sea[8]] });
V4.strip(BW, "seafloor", { x: -1104, y: -822, tiles: [-2, -1, 0, 1, 2] }); rect(BW, -6000, 414, 12000, 1400, "#182837");
// the two coasts: the same kind of paper picture as everywhere, each with a real shore, and the ground under them in section
const LAW = 1880, LAH = LAW * 1210 / 2150, amX = -3860, amY = SL - 0.852 * LAH, euX = 3860 - LAW, euY = SL - 0.72 * LAH;
S("image", { href: "assets/v4/coast-newfoundland.webp", x: amX, y: f2(amY), width: LAW, height: f2(LAH), preserveAspectRatio: "none" }, BW); S("image", { href: "assets/v4/calais.webp", x: euX, y: f2(euY), width: LAW, height: f2(LAH), preserveAspectRatio: "none" }, BW);
const slopeR = [[4300, SL + 96], [3700, SL + 104], [3240, SL + 122], [2960, SL + 134], [2723, SL + 152], [2600, SL + 250], [2440, SL + 560], [2280, SL + 1060], [2110, SL + 1640], [1910, SL + 2220], [1660, SL + 2640], [1385, 268], [1290, 430], [1140, 580], [900, 662], [500, 690], [0, 690]];
const slopeL = [[-4300, SL + 4], [-2880, SL - 10], [-2760, SL - 36], [-2680, SL - 22], [-2600, SL + 34], [-2510, SL + 180], [-2390, SL + 520], [-2245, SL + 1040], [-2085, SL + 1630], [-1890, SL + 2220], [-1645, SL + 2640], [-1385, 268], [-1290, 430], [-1140, 580], [-900, 662], [-500, 690], [0, 690]];
[[slopeR, 1, "#E9D8B2"], [slopeL, -1, "#C6B489"]].forEach(([pts, m, sand]) => { // each coast in section: sand near the top, then two layers of earth
  const e = V4.curve(pts, 12), layer = (f) => V4.toD(e.map((p) => { const k = clamp((p[1] - SL) / 2600, 0, 1); return f(p, k); })) + " V2200 H" + 4300 * m + " Z", deepK = (k) => 1 - Math.min(1, k * 1.7);
  V4.draw(BW, [{ d: layer((p) => p), fill: sand, flat: true }, { d: layer((p, k) => [p[0] + 26 * m * deepK(k), p[1] + 50 * deepK(k)]), fill: C.soil[0], flat: true }, { d: layer((p, k) => [p[0] + m * mix(60, 130, k), p[1] + mix(120, 210, k)]), fill: C.soil[1], flat: true }, { d: layer((p, k) => [p[0] + m * mix(190, 420, k), p[1] + mix(420, 520, k)]), fill: C.soil[2], flat: true }]);
});
// the cable: from the red shed on one shore, down, along the bottom, and up to the white house by the lighthouse
const inA = (u, v) => [amX + u * LAW, amY + v * LAH], inE = (u, v) => [euX + u * LAW, euY + v * LAH];
const bedL = [inA(0.437, 0.70), inA(0.5, 0.728), inA(0.56, 0.772), inA(0.615, 0.826), [-2606, SL + 44], [-2502, SL + 186], [-2374, SL + 520], [-2230, SL + 1036], [-2070, SL + 1620], [-1876, SL + 2196], [-1640, SL + 2604], [-1400, 262]];
for (let x = -1200; x <= 1200; x += 150) bedL.push([x, 292 + 9 * Math.sin(x / 260) + 5 * Math.sin(x / 90)]);
[[1400, 262], [1656, SL + 2604], [1896, SL + 2196], [2094, SL + 1626], [2262, SL + 1050], [2420, SL + 552], [2582, SL + 236], [2716, SL + 128], inE(0.45, 0.80), inE(0.515, 0.742), inE(0.585, 0.664)].forEach((p) => bedL.push(p));
const CP = V4.path(V4.curve(bedL, 10)), cable5 = V4.wire(BW, CP, [["#0C151E", 38], ["#8B9196", 29], ["#C6CCCE", 9]]), lightA = V4.flow(BW, CP, { color: C.tealLight, r: 5, gap: 64, dash: 46, halo: 0.3 }), lightB = V4.flow(BW, CP, { color: "#EFFFFB", r: 3, gap: 420, dash: 90, halo: 0.45 });
const heads = [0, 1, 2, 3].map(() => V4.glow(BW, "teal", 100));
const bub = []; const rb = Kit.rng("fl-bub"); for (let i = 0; i < 26; i++) bub.push([S("circle", { fill: "none", stroke: "#CFE3E6", "stroke-width": 2.5 }, BW), -900 + rb() * 1900, rb(), 4 + rb() * 9]);
const fishG = S("g", null, BW), fish = [[-200, -260, 0.9, 60, "#6F8FA3"], [260, -380, 0.62, 48, "#5B7C92"], [-560, -90, 0.7, 54, "#7F9DB0"]].map(([x, y, s, v, c]) => { const g = S("g", null, fishG); V4.draw(g, [{ d: "M-46,0 C-24,-26 22,-26 50,0 C22,24 -24,24 -46,0Z", fill: c }, { d: "M-40,0 L-72,-20 L-64,0 L-72,20Z", fill: c, flat: true }, { circle: [30, -5, 3.4], fill: "#0F1B26", solid: true, flat: true }]); return { g, x, y, s, v }; });
const c5 = (t) => ({ x: track(t, [[40.1, -260], [42.7, -60, E.lin], [44.0, 0], [46.1, 0], [47.6, 30], [48.6, 90, E.lin]]), y: track(t, [[40.1, -4300], [41.55, -118, E.out3], [42.6, -118], [44.0, -1408, E.io3], [46.0, -1408], [47.45, 60, E.io3], [48.6, 230, E.in2]]), s: track(t, [[42.55, 1], [44.0, 0.25, E.io3], [46.0, 0.25], [47.45, 1.0, E.io3], [48.6, 2.1, E.in2]]) });
const cam5 = V4.cam([[BW, 1]]);
const big = V4.tag(BA, "More than 99%", { size: 118, color: C.red, sub: "OF THE DATA BETWEEN CONTINENTS", subColor: C.ink, pad: 46 });
const lands = ["America", "Europe"].map((s) => V4.txt(BA, s, { size: 50, fill: "#F6EFDD" }));
sc.on((t) => {
  const c = cam5(c5(t)), k = Math.pow(1 / c.s, 0.55); blow5(t); wt.paint(t); dp.paint(t);
  [[38], [29], [9]].forEach((w, i) => cable5.ps[i].setAttribute("stroke-width", f2(w[0] * k)));
  lightA.paint(t * 520, 0, CP.L, clamp((c.s - 0.45) * 3, 0, 1)); lightB.g.querySelectorAll("path").forEach((p, i) => p.setAttribute("stroke-width", f2((i ? 6 : 15) * k)));
  lightB.paint(t * 1900, 0, CP.L, 1);
  heads.forEach((h, i) => { const u = ((t * 0.42 + i * 0.25) % 1), q = CP.at(i % 2 ? 1 - u : u); h.at(q[0], q[1], c.s < 0.6 ? 0.95 : 0, 0.9 * k); });
  bub.forEach(([b, x, ph, r]) => { const u = (t * 0.16 + ph) % 1; b.setAttribute("cx", f2(x + 14 * Math.sin(t * 1.4 + ph * 20))); b.setAttribute("cy", f2(260 - u * 1500)); b.setAttribute("r", f2(r)); V4.op(b, c.s > 0.5 ? 0.5 * Math.sin(Math.PI * u) : 0); });
  fish.forEach((f) => V4.xf(f.g, f.x + f.v * (t - 41), f.y + 8 * Math.sin(t * 1.3 + f.x), { s: f.s, sy: 1 + 0.05 * Math.sin(t * 7) }));
  const b = land(t, 41.12, 0.45); big.at(960, track(t, [[42.7, 330], [44.0, 440], [46.0, 440], [47.3, 300]]), { s: b.s * track(t, [[42.7, 1], [44, 0.8], [46, 0.8], [47.3, 0.9]]), o: b.o * (1 - seg(t, 47.35, 47.7)) });
  lands.forEach((l, i) => l.at(i ? 1786 : 136, 376, { o: win(t, 43.95 + i * 0.2, 46.3, 0.3, 0.3) }));
}, 40.15, 48.6);
// clouds rush up past the camera and hide the change of worlds
const RU = sc.world(39.5, 41.1), rush = []; const rr3 = Kit.rng("fl-rush"); for (let i = 0; i < 20; i++) rush.push([V4.pic(RU, "cloud" + (1 + i % 4), { w: 700 + rr3() * 900 }), rr3() * 1920, 39.62 + i * 0.05, 0.42 + rr3() * 0.16]);
sc.on((t) => rush.forEach(([p, x, t0, d]) => { const u = (t - t0) / d; p.at(x, 1420 - 1900 * u, { o: u > 0 && u < 1 ? 1 : 0, sy: 1.25 }); }), 39.5, 41.1);

// ================================================================ 6. as thick as a garden hose (48.1-53.2)
const HO = sc.world(47.9, 53.5), hoW = S("g", null, HO);
rect(hoW, -100, -100, 2120, 1280, "#E7DEC8"); S("rect", { x: -100, y: -100, width: 2120, height: 1280, fill: V4.grad(hoW, "white"), opacity: 0.5 }, hoW);
const cab6 = CableCutaway(st, { parent: hoW, variant: "today", x: 560, y: 392, scale: 0.98, steps: { armour: 0, coat: 330, copper: 560, glass: 800 } });
const hose = S("g", null, hoW), HR = 147;
V4.draw(hose, [{ d: "M-2300,-147 H330 V147 H-2300 Z", fill: "#4F8A3A" }, { d: "M-2300,-96 H330 M-2300,86 H330", stroke: "#76AE57", sw: 16, flat: true, cap: "butt" }, { d: "M-2300,-28 H330", stroke: "#8FC46C", sw: 26, flat: true, cap: "butt", opacity: 0.7 }, { ellipse: [330, 0, 44, 147], fill: "#5E9C46", flat: true }, { ellipse: [330, 0, 31, 104], fill: "#1D2A22", flat: true }]);
const hoseT = V4.txt(hoW, "Garden hose", { size: 58 }), cabT = V4.txt(hoW, "Sea cable", { size: 58 });
const same = [392, 800].map((y) => S("path", { d: "M1406," + (y - 145) + " h36 m-18,0 V" + (y + 145) + " m-18,0 h36", stroke: C.red, "stroke-width": 6, "stroke-linecap": "round", fill: "none" }, hoW));
const tipG = V4.glow(hoW, "teal", 95), drops = [0, 1, 2, 3].map(() => S("path", { d: "M0,-15 C7,-4 10,2 10,8 A10,10 0 0 1 -10,8 C-10,2 -7,-4 0,-15Z", fill: "#7FB0C8", stroke: "#FFFFFF", "stroke-opacity": 0.6, "stroke-width": 2 }, hoW));
sc.on((t) => {
  const z = 1.0 + 0.045 * seg(t, 48.4, 53.4, E.lin); hoW.setAttribute("transform", "translate(960,540) scale(" + f2(z * 1000) / 1000 + ") translate(-960,-540)");
  const u = seg(t, 49.75, 50.35, E.out3); V4.xf(hose, mix(-1500, 560, u), 800);
  cabT.at(1620, 412, { o: seg(t, 48.75, 49.05) }); hoseT.at(1632, 820, { o: seg(t, 50.15, 50.45) });
  same.forEach((p) => V4.op(p, seg(t, 50.4, 50.6))); tipG.at(1344, 392, 0.55 + 0.3 * Math.sin(t * 8), 1);
  drops.forEach((d, i) => { const v = ((t - 50.4) * 1.1 + i / 4) % 1; V4.xf(d, 920 + 26 * v, 868 + 300 * v * v, { o: t > 50.5 ? win(v, 0, 1, 0.1, 0.1) : 0 }); });
}, 47.9, 53.5);
V4.slide(sc, BA, HO, 47.95, 0.62, "y", 1);
cab6.lights(sc.tl, 48.2, 1);

// ================================================================ 7. from a bird to that (52.75-57.2)
const CA = sc.world(52.7, 57.3), caW = S("g", null, CA);
rect(caW, -100, -100, 2120, 1280, "#E7DEC8");
const road7 = V4.path(V4.curve([[905, 560], [960, 500], [1015, 560]], 20)), dots7 = [0, 1, 2, 3, 4].map((i) => S("circle", { cx: 896 + i * 32, cy: 566 - 34 * Math.sin(Math.PI * i / 4), r: 8, fill: C.red }, caW));
const CW = 740, CH = 600, card7 = (cx) => { const g = S("g", null, caW), id = "fl-card" + cx; S("path", { d: V4.rr(-CW / 2 - 16, -CH / 2 - 16, CW + 32, CH + 32, 10), fill: paper(C.cream), filter: Kit.filter(st.svg, "lift") }, g); const cp = S("clipPath", { id }, st.ctx.defs); S("rect", { x: -CW / 2, y: -CH / 2, width: CW, height: CH }, cp); return { g, w: S("g", { "clip-path": "url(#" + id + ")" }, g) }; };
const slot7 = [[470, -1.2], [1450, 1.2]].map(([x, r]) => { const g = S("g", { transform: "translate(" + x + ",560) rotate(" + r + ")" }, caW); S("path", { d: V4.rr(-CW / 2 - 16, -CH / 2 - 16, CW + 32, CH + 32, 10), fill: "#CFC4A8", opacity: 0.55, stroke: "#8F815F", "stroke-width": 5, "stroke-dasharray": "24 18" }, g); return g; }); // two empty frames wait for their pictures
const kA = card7(1), kB = card7(2);
rect(kA.w, -400, -320, 800, 640, "#DDE2D6"); S("circle", { cx: 210, cy: -165, r: 74, fill: paper("#F1DCA2") }, kA.w);
const clA = V4.clouds(kA.w, [[1, -120, -190, 330, -26], [3, 420, -120, 280, -22], [2, 760, -200, 330, -26]]), fA = V4.strip(S("g", { transform: "scale(0.62)" }, kA.w), "fields", { y: -712, tiles: [-1, 0, 1] }), birdA = V4.bird(kA.w, { w: 330 });
rect(kB.w, -400, -320, 800, 640, C.sea[8]); const deepB = V4.deep(kB.w, { x0: -420, x1: 420, y: -320, to: 340, at: [0, 150, 330], colors: [C.sea[5], C.sea[6], C.sea[8]] });
const fB = V4.strip(S("g", { transform: "scale(0.7)" }, kB.w), "seafloor", { y: -770, tiles: [-1, 0, 1] }), PB = V4.path([-460, -300, -140, 20, 180, 340, 460].map((x, i) => [x, 170 + (i % 2 ? 7 : -5)])), cabB = V4.wire(kB.w, PB, [["#0C151E", 34], ["#8B9196", 26], ["#C6CCCE", 8]]), litB = V4.flow(kB.w, PB, { color: C.tealLight, r: 5, gap: 58, dash: 42, halo: 0.35 }), gB = V4.glow(kB.w, "teal", 230);
const tg7 = [[470, -1.2], [1450, 1.2]].map(([x, r]) => S("g", { transform: "translate(" + x + ",560) rotate(" + r + ")" }, caW)), lA = V4.tag(tg7[0], "1850", { size: 54 }), lB = V4.tag(tg7[1], "Today", { size: 54 });
sc.on((t) => {
  caW.setAttribute("transform", "translate(960,540) scale(" + f2((1 + 0.03 * seg(t, 53, 57.2, E.lin)) * 1000) / 1000 + ") translate(-960,-540)");
  const a = { s: 1, o: 1 }, b = land(t, 55.56, 0.45), na = land(t, 54.7), nb = land(t, 55.72); // the bird's picture comes in with the page: only "that" is an empty frame
  V4.xf(kA.g, 470, 560, { s: a.s, o: a.o, r: -1.2 }); V4.xf(kB.g, 1450, 560, { s: b.s, o: b.o, r: 1.2 });
  clA(t - 54); fA.g.setAttribute("transform", "translate(" + f2(-240 * (t - 54)) + ",0)"); birdA.paint({ x: -20, y: -30 + 7 * Math.sin(t * 2), r: -3, p: t * 4.4 });
  deepB.paint(t); fB.g.setAttribute("transform", "translate(" + f2(-46 * (t - 54)) + ",0)"); litB.paint(t * 420, 0, PB.L, 1); gB.at(-300 + ((t * 520) % 760), 170, 0.5, 1);
  lA.at(-CW / 2 + 90, CH / 2 + 6, { s: na.s, o: na.o }); lB.at(CW / 2 - 100, CH / 2 + 6, { s: nb.s, o: nb.o });
  dots7.forEach((d, i) => V4.op(d, seg(t, 53.7 + i * 0.34, 53.85 + i * 0.34)));
}, 52.7, 57.3);
V4.slide(sc, HO, CA, 52.78, 0.62, "x", 1);

// ================================================================ 8. eleven thousand of them (56.6-62.8)
const SW = sc.world(56.55, 62.9), swW = S("g", null, SW);
rect(swW, -100, -100, 2120, 1280, C.night); const tw8 = V4.stars(swW, "fl-swarm", 170, [-60, -60, 1980, 1140]), beh8 = S("g", null, swW);
const g8 = V4.globe(swW, { r: 380, x: 1290, y: 570, sea: "#2F6078", land: "#D8CBA2", lon: -20, lat: 24 }), sw8 = V4.swarm(swW, { n: 2600, r: 2.3, behind: beh8, color: "#F6F4E8", speed: 0.09, seed: "sw8" });
const n8 = V4.txt(swW, "11,000+", { x: 110, y: 560, a: "start", size: 172, fill: "#F6EFDD" }), n8b = V4.txt(swW, "STARLINK SATELLITES", { x: 118, y: 626, a: "start", size: 36, font: "mono", w: 600, ls: 0.12, fill: C.tealLight });
sc.on((t) => {
  tw8(t); const R = 380 * (1 + 0.07 * seg(t, 56.8, 62)); g8.look(-24 + (t - 56.5) * 4.5, 24, R, 1290, 570);
  sw8.paint(t, seg(t, 57.2, 59.3, E.lin), 1290, 570, R, 0.42, (t - 56.5) * 0.05);
  const u = seg(t, 57.75, 58.95, E.out3), v = Math.round(11000 * u / 50) * 50; n8.set(v >= 11000 ? "11,000+" : v >= 1000 ? Math.floor(v / 1000) + "," + ("00" + v % 1000).slice(-3) : String(v)); n8.o(win(t, 57.6, 61.05, 0.25, 0.3)); n8b.o(win(t, 59.2, 61.05, 0.3, 0.3));
}, 56.55, 62.9);
V4.slide(sc, CA, SW, 56.62, 0.6, "y", 1);

// ================================================================ 9. the sea comes up over it: why a wire down here? (60.9-65.7)
const QU = sc.world(60.9, LEN), quW = S("g", null, QU);
const sea9 = V4.sea(quW, { x0: -100, x1: 2020, y: 0, rows: 3, step: 90, wl: 170, amp: 14, to: 2400, colors: [C.sea[0], C.sea[1], C.sea[2]] }), dp9 = V4.deep(quW, { x0: -120, x1: 2040, y: 270, to: 2400, at: [0, 120, 260, 420, 600, 800], colors: [C.sea[3], C.sea[4], C.sea[5], C.sea[6], C.sea[7], C.sea[8]] });
const floor9 = S("g", null, quW); V4.strip(floor9, "seafloor", { x: -200, y: 1000, tiles: [-1, 0, 1] });
const P9 = V4.path(V4.curve([[-300, 2010], [100, 2028], [480, 2012], [860, 2030], [1240, 2014], [1640, 2030], [2300, 2012]], 12)), cab9 = V4.wire(floor9, P9, [["#0C151E", 46], ["#8B9196", 36], ["#C6CCCE", 11]]), lit9 = V4.flow(floor9, P9, { color: C.tealLight, r: 6.5, gap: 74, dash: 56, halo: 0.35 }), run9 = [0, 1].map(() => V4.glow(floor9, "teal", 170));
const q9 = V4.words(QU, [["Why", 61.08], ["do", 61.9], ["we", 62.1], ["still", 62.25], ["need", 62.45]], { x: 960, y: 330, size: 108, fill: "#F6EFDD" }), q9b = V4.words(QU, [["a", 62.65], ["wire", 62.78, C.tealLight], ["under", 63.65], ["the", 63.95], ["sea?", 64.08]], { x: 960, y: 462, size: 108, fill: "#F6EFDD" });
sc.on((t) => {
  const y = track(t, [[60.9, 1180], [62.75, -1090, E.io2]]); quW.setAttribute("transform", "translate(0," + f2(y) + ")"); sea9.paint(t); dp9.paint(t);
  floor9.setAttribute("transform", "translate(" + f2(-30 * (t - 61)) + ",0)"); lit9.paint(t * 560, 0, P9.L, 1); run9.forEach((g, i) => { const u = (t * 0.5 + i * 0.5) % 1, p = P9.at(u); g.at(p[0], p[1], 0.75, 1); });
  q9.paint(t); q9b.paint(t);
}, 60.9, LEN);

// ---------------------------------------------------------------- chrome
sc.date(14.3, "Today").date(B2 ? 22.2 : 22.9, "1851").date(27.35, "1866").date(30.5, "Today").date(52.95, "").date(56.85, "Today"); // the two pictures carry their own dates
sc.theme(14.35, "navy").theme(B2 ? 22.1 : 22.75, "cream").theme(30.31, "navy", 0.12).theme(43.1, "cream").theme(46.4, "navy", 0.3).theme(48.2, "cream", 0.3).theme(56.95, "navy", 0.25);
sc.done();
