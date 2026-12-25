// c2 "relay" (paragraphs 16-17, chapter 63.5-107.8): the current fades along the poles; a relay hut opened up; hut after hut;
// then the sea, where a bare wire leaks, and the ten days by steamer.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 63.5, LEN = 44.35, sc = V4.scene("relay", LEN, { t0: T0, date: "", active: 1 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc);
// ================================================================ the long line: x 0 - 14000, huts, then the coast
const RL = sc.world(T0, 97.75), base = rect(RL, 0, 0, 1920, 1080, "#E7DEC8"), sky = S("g", null, RL), clG = S("g", null, RL), W = S("g", null, RL);
S("circle", { cx: 1510, cy: 250, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky);
const cls = []; for (let i = 0; i < 16; i++) cls.push([1 + i % 4, 200 + i * 470, 170 + 60 * ((i * 7) % 4), [600, 560, 520, 400][i % 4], -7]); const blow = V4.clouds(clG, cls);
const DX = 9900, SEA = 916, FLOOR = 1335, GY = 946; // the coast is the one from the opening, moved along the line
rect(W, -3000, 1068, 16000, 1700, C.soil[1]);
const cF = S("clipPath", { id: "rl-f" }, st.ctx.defs); S("path", { d: "M-6000,-900 H" + (DX + 1500) + " C" + (DX + 1900) + ",520 " + (DX + 2250) + ",650 " + (DX + 2480) + ",860 L" + (DX + 2690) + ",946 L" + (DX + 2760) + ",1080 H-6000 Z" }, cF);
const cW = S("clipPath", { id: "rl-w" }, st.ctx.defs); S("rect", { x: DX + 2850, y: 0, width: 5000, height: 3000 }, cW);
const water = V4.sea(S("g", { "clip-path": "url(#rl-w)" }, W), { x0: DX + 2760, x1: DX + 6600, y: SEA, rows: 5, step: 74, wl: 150, amp: 11, to: 2300, colors: [C.sea[0], C.sea[1], C.sea[2], C.sea[3], C.sea[4]] });
const bed = [[2430, 1012], [2520, 975], [2640, 946], [2760, 936], [2870, 938], [2990, 968], [3110, 1050], [3240, 1160], [3380, 1262], [3520, 1322]]; for (let x = 3640; x <= 6600; x += 120) bed.push([x, FLOOR + 14 * Math.sin(x / 260) + 8 * Math.sin(x / 111)]);
const bedC = V4.curve(bed.map((p) => [p[0] + DX, p[1]]), 8), under = (f) => V4.toD(bedC.map((p) => [p[0], p[1] + f(p[0] - DX)])) + " V2300 H" + (DX + 2430) + " Z";
V4.draw(W, [{ d: under(() => 0), fill: "#D3BC8C", flat: true }, { d: under((x) => 52 * seg(x, 2440, 2760)), fill: "#A98A62", flat: true }, { d: under((x) => 52 * seg(x, 2440, 2760) + 78 * seg(x, 2560, 3050)), fill: C.soil[1], flat: true }]);
const fG = S("g", { "clip-path": "url(#rl-f)" }, W); V4.strip(fG, "fields", { x: -2208, y: -162, tiles: [0, 1, 2, 3, 4, 5, 6] }); rect(fG, -3000, 1010, 16000, 100, C.soil[1]); // one soil colour under the fields and the coast
const co = S("g", { transform: "translate(" + DX + ",0)" }, W);
V4.draw(co, [{ d: "M1980,1000 C2120,850 2280,742 2440,764 C2580,784 2690,870 2768,946 L2730,1002 Z", fill: "#A9B884", flat: true }, { d: "M2160,1002 C2300,880 2440,850 2560,876 C2660,898 2710,930 2752,962 L2720,1004 Z", fill: "#8FA36B", flat: true }]);
[[2250, 902, 44, "#7E9460"], [2380, 838, 36, "#6F8655"], [2500, 912, 50, "#61774A"], [2610, 936, 38, "#6F8655"], [2330, 960, 52, "#61774A"]].forEach(([x, y, r, c]) => V4.draw(co, [{ d: "M" + (x - r) + "," + y + " a" + r * 0.6 + "," + r * 0.6 + " 0 0 1 " + r * 0.7 + "," + (-r * 0.7) + " a" + r * 0.7 + "," + r * 0.7 + " 0 0 1 " + r * 1.1 + "," + r * 0.1 + " a" + r * 0.5 + "," + r * 0.5 + " 0 0 1 " + r * 0.4 + "," + r * 0.6 + "Z", fill: c }]));
// huts and poles
const HUTS = [3500, 5700, 7900, 10100], hutG = S("g", null, W); HUTS.forEach((x) => { const h = V4.pic(hutG, "relay-hut", { w: 702, ax: 0.155, ay: 0.955 }); h.at(x, GY - 32); }); // behind the track, like the poles
const XS = []; for (let x = -340; x < 12100; x += 440) if (!HUTS.some((h) => x > h - 230 && x < h + 690)) XS.push(x); HUTS.forEach((h) => XS.push(h, h + 740)); XS.push(DX + 2600); XS.sort((a, b) => a - b); for (let i = XS.length - 1; i > 0; i--) if (XS[i] - XS[i - 1] < 200) XS.splice(HUTS.includes(XS[i]) || HUTS.includes(XS[i] - 740) ? i - 1 : i, 1); const pl = V4.poleLine(W, { xs: XS, y: GY, h: 530, sag: 40, tail: [DX + 2788, 930] });
HUTS.forEach((x) => XS.forEach((q, i) => { if (Math.abs(q - x) < 40) V4.op(pl.poles[i].g, 0); }));
const L0 = pl.lenAt(-120), hutL = HUTS.map((x) => pl.lenAt(x)), NS = 9, spans = []; // each stretch between huts: strong at its start, weak at its end; the last one reaches the sea still strong
[L0].concat(hutL).forEach((a, i, A) => { const b = i < A.length - 1 ? A[i + 1] : pl.P.L; for (let k = 0; k < NS; k++) { const q = k / (NS - 1), w = i === A.length - 1 ? 0.25 * q : q, r = mix(9.5, 2.2, Math.pow(w, 0.8)); spans.push({ a: mix(a, b, k / NS), b: mix(a, b, (k + 1) / NS), i, q, r, g: V4.flow(W, pl.P, { color: "#F58B3A", r: r * 2.5, gap: 150, halo: 0.42 * (1 - 0.8 * w) }), f: V4.flow(W, pl.P, { color: "#F9A25C", r, gap: 58, halo: 0.42 * (1 - 0.8 * w) }), al: 1 - 0.55 * w }); } });
const boost = HUTS.map(() => V4.glow(W, "copper", 210)), ring = V4.rings(W, C.copper, 3);
// the bare wire under water, and what leaks out of it
const sub = bedC.filter((p) => p[0] >= DX + 2788 && p[0] < DX + 6300).map((p) => [p[0], p[1] - 9]), sP = V4.path([[DX + 2788, 930]].concat(sub)), sW = V4.wire(W, sP, [["#33261A", 13], ["#8F5228", 8]]), LK = 1150, sF = []; for (let k = 0; k < 10; k++) sF.push(V4.flow(W, sP, { color: "#FFB46E", r: 9.5 * (1 - 0.085 * k), gap: 54, halo: 0.45 }));
const lr = Kit.rng("rl-leak"), leaks = []; for (let i = 0; i < 150; i++) { const q = Math.pow(lr(), 1.25); leaks.push({ d: 250 + LK * q, ph: lr(), v: 0.4 + 0.35 * lr(), dx: (lr() - 0.35) * 210, up: 80 + 230 * lr(), r: 5 + 5 * lr(), c: S("circle", { fill: "#FFB46E" }, W), h: S("circle", { fill: "#FFB46E", opacity: 0.25 }, W) }); }
const cam = V4.cam([[sky, 0.01, 0.04], [clG, 0.42, 0.5, 0.5], [W, 1]]);
const V = (t) => ({
  x: track(t, [[63.5, 640], [67.4, 2650, E.io2], [69.3, 3620, E.out2], [71.4, 3790, E.io2], [84.1, 3790], [84.12, 5000], [85.2, 5150, E.sine], [88.9, 8600, E.sine], [90.95, 12420, E.io3], [92.4, 12900, E.io2], [94.4, 13400, E.io3], [97.75, 13560, E.lin]]),
  y: track(t, [[63.5, 620], [67.4, 640], [69.3, 640], [71.4, 760, E.in2], [84.1, 760], [84.12, 110], [88.9, 110], [90.95, 660, E.io3], [92.4, 800, E.io2], [94.4, 1080, E.io3], [97.75, 1090, E.lin]]),
  s: track(t, [[63.5, 1.05], [67.4, 1.12, E.lin], [69.3, 1.05, E.io2], [71.4, 2.5, E.in3], [84.1, 2.5], [84.12, 0.335], [88.9, 0.345, E.lin], [90.95, 0.9, E.io3], [92.4, 1.0, E.io2], [94.4, 1.55, E.io3], [97.75, 1.62, E.lin]])
});
sc.on((t) => {
  const v = cam(V(t)), qd = 0.345 / Math.max(0.345, v.s), wd = t > 84 ? 1 - seg(t, 89.8, 90.25) : 0; blow(t); water.paint(t); // far away the dots are drawn larger; they keep their size on the screen as the camera comes in
  const chain = t > 84 ? clamp((t - 85.25) / 0.62, 0, 9) : 0; // the message reaches one hut after another
  spans.forEach((s) => { const lit = t < 84 ? (s.i === 0 ? 1 : 0) : clamp((chain - s.i) * NS - s.q * (NS - 1) + 1, 0, 1) * (t > 91.0 ? 1 : 1); s.f.paint(t * 430, s.a, s.b, lit * s.al * (1 - wd)); s.g.paint(t * 1500, s.a, s.b, lit * s.al * wd); s.g.g.children[0].setAttribute("stroke-width", f2(s.r * 12.5 * qd)); s.g.g.children[1].setAttribute("stroke-width", f2(s.r * 5 * qd)); });
  HUTS.forEach((x, i) => { const u = chain - i - 0.92; boost[i].at(x + 300, GY - 260, t > 84 && u > 0 ? Math.exp(-u * 1.1) * 0.95 * clamp(u / 0.1, 0, 1) : 0, 3.2); });
  sW.draw(0, sP.L); sF.forEach((f, k) => f.paint(t * 330, 40 + (LK + 300) * k / 10, 40 + (LK + 300) * (k + 1) / 10, Math.max(0, mix(1 - 0.06 * k, 1 - 0.135 * k, seg(t, 94.6, 96.0, E.lin))) * seg(t, 89.4, 90.2)));
  const lk = seg(t, 94.7, 96.0, E.lin); leaks.forEach((q) => { const u = (t * q.v + q.ph) % 1, p = sP.atL(q.d), o = lk * (p[1] > SEA + 90 ? 1 : 0) * (q.d < 250 + LK * seg(t, 94.6, 95.6, E.lin) ? 1 : 0) * Math.sin(Math.PI * Math.min(1, u * 1.02)) * 0.95, x = p[0] + q.dx * u + 10 * Math.sin(u * 9 + q.ph * 6), y = p[1] - Math.max(0, Math.min(q.up, p[1] - SEA - 50)) * E.out2(u); [q.c, q.h].forEach((c, i) => { c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); c.setAttribute("r", f2(q.r * (1 - 0.45 * u) * (i ? 2.6 : 1))); V4.op(c, o * (i ? 0.25 : 1)); }); });
}, T0, 97.75);
// ================================================================ inside the hut (71.0-84.6)
const RX = sc.world(71.0, 84.7), rW = S("g", null, RX); rect(rW, -200, -200, 2320, 1500, "#D9C8A2");
{ let d = ""; for (let y = 40; y < 800; y += 128) d += " M-200," + y + " H2120"; S("path", { d, stroke: "#C2AE84", "stroke-width": 7, fill: "none" }, rW); V4.draw(rW, [{ d: "M-200,800 H2120 V850 H-200 Z", fill: "#7C5734" }, { d: "M-200,850 H2120 V1300 H-200 Z", fill: "#664626" }, { d: "M-200,814 H2120", stroke: "#9A7148", sw: 6, flat: true }]); }
const TB = 800, MX = 640, PX = 330, AY = TB - 260 - 46, L = 690, SXc = PX + L - 24, BX = 1440;
V4.draw(rW, [{ d: "M" + (PX - 24) + ",150 h48 v650 h-48 Z", fill: GEAR.WOOD }, { d: "M" + (PX - 84) + ",764 h168 v36 h-168 Z", fill: GEAR.WOOD2 }, { d: "M" + (PX - 24) + ",150 h200 v32 h-200 Z", fill: GEAR.WOOD }, { d: "M" + (SXc - 32) + "," + (AY + 72) + " h64 v" + (TB - AY - 72) + " h-64 Z", fill: GEAR.WOOD }, { d: "M" + (SXc - 18) + "," + (AY + 46) + " h36 v28 h-36 Z", fill: GEAR.BRASS }]);
const inP = V4.path(V4.curve([[-60, 250], [90, 262], [160, 380], [176, 640], [230, TB - 14], [420, TB - 12], [MX - 72, TB - 56]], 14)), inW = V4.wire(rW, inP, [["#3A2B1C", 12], [C.copper, 7]]), inF = V4.flow(rW, inP, { color: "#FFB873", r: 6, gap: 62, halo: 0.4 }); // the line that comes in lies in front of the post's foot: it only passes by
const mag = GEAR.magnet(rW, { h: 260, turns: 11 }); mag.g.setAttribute("transform", "translate(" + MX + "," + TB + ")");
const bat = GEAR.battery(rW, { n: 5 }); bat.g.setAttribute("transform", "translate(" + BX + "," + TB + ") scale(-1,1)"); // its + end faces the switch, as in the first room
const bw = V4.path(V4.curve([[BX + bat.minus[0], TB - 196], [BX - 250, TB - 250], [BX - 306, TB - 160], [BX - 330, TB - 40], [SXc + 64, TB - 22], [SXc + 8, TB - 44], [SXc + 3, TB - 90], [SXc, AY + 110], [SXc, AY + 66]], 14)), up = [[SXc, AY + 40], [SXc, AY + 2], [PX, AY]], ow = V4.path(V4.curve([[PX, AY - 4], [PX - 4, AY - 150], [PX + 60, 128], [PX + 300, 112], [960, 142], [1290, 206], [1640, 222], [2000, 236]], 16)), outAll = V4.path(bw.pts.concat(up, ow.pts));
[bw, ow].forEach((p) => V4.wire(rW, p, [["#3A2B1C", 14], [C.copper, 9]])); const strong = V4.flow(rW, outAll, { color: "#FFB46E", r: 11, gap: 66, halo: 0.48 }), sh = V4.glow(rW, "copper", 120);
const spr = GEAR.spring(rW, 8, 22), arm = GEAR.arm(rW, { len: L, plate: MX - PX, dir: 1, tip: "contact", up: 4.6 }), cg = V4.glow(rW, "copper", 90);
const wall = S("g", null, RX); { rect(wall, -200, -400, 2320, 1720, "#A98A62"); let d = ""; for (let y = -340; y < 1300; y += 172) d += " M-200," + y + " H2120"; S("path", { d, stroke: "#7F6442", "stroke-width": 9, fill: "none" }, wall); V4.draw(wall, [{ d: "M-200,1296 H2120 V1330 H-200 Z", fill: "#7C5734" }]); }
const tR = V4.tag(RX.parentNode, "Relay", { size: 132 }); // the hut's name, pinned to its wall: it goes up with the wall
sc.on((t) => { const r = land(t, 70.3, 0.36); tR.at(960, 520 - 1340 * seg(t, 71.42, 72.1, E.io3), { s: r.s, o: t < 72.12 ? r.o : 0 }); }, T0, T0 + LEN);
const tM = V4.tag(rW, "Magnet", { size: 62 }), tS = V4.tag(rW, "Switch", { size: 62, point: "down" }), tB = V4.tag(rW, "Fresh battery", { size: 62 });
sc.on((t) => {
  const z = track(t, [[71.0, 1.06], [76, 1.0, E.out2], [84.7, 1.035, E.lin]]); rW.setAttribute("transform", "translate(960,560) scale(" + f2(z * 1000) / 1000 + ") translate(-960,-560)"); wall.setAttribute("transform", "translate(0," + f2(-1340 * seg(t, 71.42, 72.1, E.io3)) + ")"); V4.op(wall, t < 72.12 ? 1 : 0);
  const weak = seg(t, 75.9, 76.6) , hot = seg(t, 77.9, 78.7), d = E.out3(clamp((t - 79.92) / 0.12, 0, 1)); mag.wind(1); mag.hot(hot * 0.85, t, 0.8 * seg(t, 76.9, 77.3)); inF.paint(t * 210, 0, inP.L * seg(t, 75.9, 77.1, E.lin), weak);
  arm.at(PX, AY, d); const s0 = arm.pt(PX, AY, d, 130, -13); spr.at(PX + 130, 178, s0[0], s0[1]); cg.at(SXc, AY + 44, win(t, 80.0, 81.6, 0.05, 1.0), 1 + 0.2 * Math.sin(t * 30));
  const fr = outAll.L * seg(t, 81.5, 83.9, E.lin), p = outAll.atL(fr); strong.paint(t * 560, 0, fr, t > 81.5 ? 1 : 0); sh.at(p[0], p[1], win(t, 81.45, 83.95, 0.1, 0.1), 1);
  const a = land(t, 72.3), b = land(t, 73.5), c = land(t, 74.62); tM.at(MX + 4, TB + 96, { s: a.s, o: a.o }); tS.at(SXc, AY - 150, { s: b.s, o: b.o }); tB.at(BX, TB + 96, { s: c.s, o: c.o });
}, 71.0, 84.7);
sc.on((t) => { if (t >= 71.0 && t < 71.4) { const a = seg(t, 71.02, 71.34); V4.op(RX, a); } }, 71.0, 84.7);
// ================================================================ ten days by ship (97.3-107.8)
const AT = sc.world(97.3, 108.2), aW = S("g", null, AT), proj = d3.geoMercator().center([-39.5, 47.5]).scale(1200).translate([960, 560]).clipExtent([[-300, -300], [2220, 1380]]), gp = d3.geoPath(proj), P = (ll) => proj(ll);
rect(aW, -300, -300, 2520, 1680, "#8FAFBB"); const land50 = gp(V4.landOf("50m")); for (let i = 3; i > 0; i--) S("path", { d: land50, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * 20, "stroke-linejoin": "round" }, aW);
S("path", { d: land50, fill: "#1B2A33", opacity: 0.25, transform: "translate(5,8)" }, aW); S("path", { d: land50, fill: paper("#E3D8B6"), stroke: "#FFFDF4", "stroke-width": 3, "stroke-linejoin": "round" }, aW);
const rt = V4.path(V4.curve([[-73.9, 40.5], [-68, 41], [-58, 43.6], [-46, 46.8], [-34, 49.2], [-22, 50.4], [-12, 50.3], [-7.2, 50.7], [-5.6, 52], [-4.6, 53.2], [-3.5, 53.45]].map(P), 16)), trail = S("path", { d: "M0,0", fill: "none", stroke: C.red, "stroke-width": 11, "stroke-linecap": "round", "stroke-dasharray": "0.1 27" }, aW), wav = [0, 1, 2].map(() => S("path", { d: "M-34,0 q17,-13 34,0 t34,0", fill: "none", stroke: "#FFFFFF", "stroke-width": 5, "stroke-linecap": "round", opacity: 0.6 }, aW));
const wl = []; const wr = Kit.rng("rl-waves"); for (let i = 0; i < 60 && wl.length < 26; i++) { const x = 420 + 1180 * wr(), y = 120 + 860 * wr(); if (d3.geoContains(V4.landOf("110m"), proj.invert([x, y]))) continue; wl.push([S("path", { d: "M-30,0 q15,-11 30,0 t30,0", fill: "none", stroke: "#FFFFFF", "stroke-width": 4, "stroke-linecap": "round", opacity: 0.35 }, aW), x, y]); }
const eD = [], ends = [P([-73.9, 40.7]), P([-3.0, 53.4])], eL = [["New York", 0, 62, "middle"], ["Liverpool", 0, -62, "middle"]].map(([s, dx, dy, a], i) => { eD.push(S("circle", { cx: ends[i][0], cy: ends[i][1], r: 12, fill: C.red, stroke: "#FFF9EA", "stroke-width": 5 }, aW)); return V4.txt(aW, s, { x: ends[i][0] + dx, y: ends[i][1] + dy, size: 46, a, halo: "#EFE6CC", hw: 10 }); });
const ship = V4.pic(aW, "steamer", { w: 330, ay: 0.93 }), day = V4.tag(aW, "10 days", { size: 88, w: 400, color: C.red });
const gapP = V4.path(V4.curve([[-53.2, 47.7], [-42, 50.6], [-30, 52.4], [-19, 52.9], [-10.3, 51.9]].map(P), 16)), stub = [0, 1].map(() => S("path", { d: "M0,0", fill: "none", stroke: C.copper, "stroke-width": 9, "stroke-linecap": "round" }, aW)), gd = S("path", { d: "M0,0", fill: "none", stroke: C.red, "stroke-width": 9, "stroke-dasharray": "24 20" }, aW), qm = V4.txt(aW, "?", { size: 300, fill: C.red, halo: "#F4EFE2", hw: 22 }), sG = [0, 1].map(() => V4.glow(aW, "copper", 46));
sc.on((t) => {
  const z = track(t, [[97.4, 1.0], [102, 1.04, E.lin], [104.4, 1.22, E.io3], [108, 1.25, E.lin]]), cx = track(t, [[102, 960], [104.4, 1000, E.io3]]), cy = track(t, [[102, 540], [104.4, 420, E.io3]]); aW.setAttribute("transform", "translate(960,540) scale(" + f2(z * 1000) / 1000 + ") translate(" + f2(-cx) + "," + f2(-cy) + ")");
  const u = seg(t, 98.2, 101.75, E.lin), p = rt.at(u), off = 1 - seg(t, 102.35, 102.95), sz = mix(1, 0.3, seg(u, 0.5, 0.8)); ship.at(p[0] - 30 * sz, p[1] + 16 * sz + 4 * Math.sin(t * 2.4), { s: sz, r: 1.6 * Math.sin(t * 1.9) - 3, o: off * seg(t, 97.7, 98.1) }); trail.setAttribute("d", rt.part(0, rt.L * u - 60 * sz) || "M0,0"); trail.setAttribute("opacity", f2(off));
  const n = Math.max(1, Math.min(10, Math.ceil(u * 10))), d = land(t, 98.75); day.text.set(n + (n === 1 ? " day" : " days")); day.at(960, 880, { s: d.s * (1 + 0.05 * win(t, 101.45, 101.95, 0.12, 0.3)), o: d.o * off }); eL.forEach((l) => l.o(off)); eD.forEach((c) => V4.op(c, off));
  wl.forEach(([w, x, y], i) => w.setAttribute("transform", "translate(" + f2(x + 12 * Math.sin(t * 0.8 + i)) + "," + f2(y) + ")"));
  const a = seg(t, 102.75, 103.6, E.out2), L1 = gapP.L * 0.17 * a; stub[0].setAttribute("d", gapP.part(0, L1) || "M0,0"); stub[1].setAttribute("d", gapP.part(gapP.L - L1, gapP.L) || "M0,0"); stub.forEach((s) => V4.op(s, a > 0.01 ? 1 : 0)); [gapP.atL(L1), gapP.atL(gapP.L - L1)].forEach((q, i) => sG[i].at(q[0], q[1], a * (0.5 + 0.4 * Math.sin(t * 7 + i * 2)), 1));
  const b = seg(t, 103.7, 104.5, E.io2); gd.setAttribute("d", gapP.part(gapP.L * 0.19, gapP.L * mix(0.19, 0.81, b)) || "M0,0"); V4.op(gd, b > 0.01 ? 1 : 0); const q = land(t, 104.72, 0.5), m = gapP.at(0.5); qm.at(m[0], m[1] + 84, { s: q.s, o: q.o });
}, 97.3, 108.2);
V4.slide(sc, RX, RL, 84.15, 0.42, "x", 1); V4.slide(sc, RL, AT, 97.32, 0.42, "y", 1);
sc.done();
