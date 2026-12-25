// c3 "queen" (paragraph 23, chapter 80.0-97.8): the same ocean. The Queen on one side, the president on the other, 98 words between them.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 80.0, LEN = 17.8, sc = V4.scene("queen", LEN, { t0: T0, date: "July 1858", active: 2 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
st.fadeIn(tl, 0.02, 0.3); sc.date(80.62, "16 August 1858");
const Q = sc.world(T0, T0 + LEN + 0.1), hS = S("g", null, Q), hC = S("g", null, Q), hW = S("g", null, Q), O = S("g", null, Q); rect(hS, -600, -900, 3120, 3000, "#E9DEC2"); S("circle", { cx: 1330, cy: 250, r: 150, fill: paper("#F3D98F") }, hS);
const cl = V4.clouds(hC, [[1, -700, -10, 620, -9], [2, 100, -110, 560, -8], [3, 900, 20, 540, -7], [4, 1700, -60, 420, -8], [1, 2400, 30, 600, -9]]);
const A = ATL(st, hW), WW = 660, sw = V4.pic(A.slot, "warship", { w: WW, ay: 0.95, flip: true }), se = V4.pic(A.slot, "warship", { w: WW, ay: 0.95 }), ste = V4.pic(A.slot, "steamer", { w: 860, ay: 0.95, flip: true });
[["#1F2A33", 1], ["#8B9196", 0.68], ["#C3C9CC", 0.2]].forEach(([c, w]) => S("path", { d: A.cable.d, fill: "none", stroke: c, "stroke-width": 31 * w, "stroke-linecap": "round", "stroke-linejoin": "round" }, hW));
const puls = V4.flow(hW, A.cable, { color: "#FFB46E", r: 22, gap: 190, halo: 0.55 }), tI = V4.tag(hW, "Ireland", { size: 62 }), tN = V4.tag(hW, "Newfoundland", { size: 62 }), ping = V4.rings(hW, C.copper, 3);
const cam = V4.cam([[hS, 0.02, 0.04], [hC, 0.12, 0.4, 0.2], [hW, 1]]), VH = (t) => ({ x: 0, y: track(t, [[77.5, 1000], [80.5, 1006, E.lin], [98, 1014, E.lin]]), s: Math.exp(track(t, [[77.5, Math.log(0.302)], [80.5, Math.log(0.306), E.lin], [98, Math.log(0.313), E.lin]])) });
// ---------------------------------------------------------------- 98 words: 14 across, 7 down
const N = 98, r = Kit.rng("queen98"), GX = 960, GY = 640, sl = []; const gridG = S("g", null, O);
const slip = (p, w, c) => { const g = S("g", null, p); S("rect", { x: -29, y: -14, width: 58, height: 28, rx: 5, fill: paper("#F7F2E4"), stroke: "#2A3A46", "stroke-opacity": 0.35, "stroke-width": 1.5 }, g); const ln = S("rect", { x: f2(-w / 2), y: -3.5, width: f2(w), height: 7, rx: 3, fill: c || "#9FA7A6" }, g); g.__ln = ln; return g; };
for (let i = 0; i < N; i++) { const c = i % 14, q = Math.floor(i / 14), g = slip(gridG, 20 + 20 * r()); sl.push({ g, x: GX + (6.5 - c) * -66, y: GY + (q - 3) * 38, hot: 0 }); }
const cap = V4.tag(O, "98 words", { size: 58 });
const runs = []; for (let i = 0; i < 9; i++) runs.push(slip(hW, 34, C.copper)); // the slip that travels
const oneG = slip(O, 36, C.copper), oneL = V4.glow(O, "copper", 90); O.insertBefore(oneL.g, oneG);
// ---------------------------------------------------------------- the clock
const CK = S("g", null, O), wedge = S("path", { fill: C.copper, opacity: 0.55 }), hand = (w, l, c) => S("path", { d: "M" + -w + ",16 L" + -w * 0.6 + "," + -l + " L" + w * 0.6 + "," + -l + " L" + w + ",16 Z", fill: c }, CK);
S("circle", { r: 112, fill: paper("#6B4A2F"), filter: Kit.filter(st.svg, "lift") }, CK); S("circle", { r: 99, fill: paper("#F7F1E1") }, CK); CK.appendChild(wedge); for (let i = 0; i < 12; i++) S("rect", { x: -3.5, y: -92, width: 7, height: i % 3 ? 11 : 20, fill: "#3A332B", transform: "rotate(" + i * 30 + ")" }, CK); const hh = hand(7, 52, "#2B2722"), mh = hand(5, 80, "#2B2722"); S("circle", { r: 9, fill: C.red }, CK);
const t16 = V4.tag(O, "16 hours", { size: 88, color: C.red }), t10 = V4.tag(O, "10 minutes a word", { size: 70, color: C.red }), days = []; for (let i = 1; i <= 10; i++) days.push(V4.tag(O, i === 1 ? "1 day" : i + " days", { size: i === 10 ? 104 : 78, color: i === 10 ? C.red : C.ink }));
const trail = S("path", { fill: "none", stroke: "#FFFFFF", "stroke-width": 16, "stroke-dasharray": "4 52", "stroke-linecap": "round", opacity: 0.9 }, hW);
// ---------------------------------------------------------------- the letter that goes into the line
const let_ = S("g", null, O); S("rect", { x: -62, y: -80, width: 124, height: 160, fill: paper("#F8F3E6"), filter: Kit.filter(st.svg, "lift") }, let_); { const q = Kit.rng("let"); let d = ""; for (let i = 0; i < 8; i++) d += "M-44," + (-52 + i * 15) + "h" + f2(60 + 28 * q()); S("path", { d, stroke: "#8D8778", "stroke-width": 4, fill: "none" }, let_); S("circle", { cx: 30, cy: 60, r: 13, fill: C.red }, let_); }
const lG = V4.glow(hW, "copper", 330);
sc.on((t) => {
  const v = cam(VH(t)), k = 1 / v.s, scr = (p) => [960 + (p[0] - v.x) * v.s, 540 + (p[1] - v.y) * v.s]; cl(t); A.paint(t); const off = 1 - seg(t, 80.3, 80.75), bw = 4 * Math.sin(t * 1.9);
  sw.at(-1470 - 60 * (1 - off), A.SEA + 74 + bw, { r: 0.7 * Math.sin(t * 1.5), o: off }); se.at(1470 + 60 * (1 - off), A.SEA + 74 - bw, { r: -0.7 * Math.sin(t * 1.5), o: off }); tI.at(2480, -108, { s: k * 0.8, o: off }); tN.at(-2290, -108, { s: k * 0.8, o: off });
  puls.paint(-t * 900, 0, A.cable.L, mix(1, 0, seg(t, 81.2, 82.2)) + 0.9 * win(t, 87.9, 90.6, 0.3, 0.6));
  // the letter leaves the Queen, goes into the line, crosses, arrives at the president
  const e = scr(A.pI), w = scr(A.pN), u = seg(t, 82.85, 83.3, E.out3), f = seg(t, 83.35, 83.72, E.in2), lx = mix(mix(1690, 1500, u), e[0], f), ly = mix(mix(640, 560, u), e[1], f); V4.xf(let_, lx, ly, { s: mix(1.05, 0.12, f), r: mix(-4, 10, f), o: t < 82.85 ? 0 : (1 - seg(t, 83.68, 83.74)) * seg(t, 82.85, 83.0) });
  const m = seg(t, 83.7, 84.5, E.io2), P = A.cable.atL(A.cable.L * (1 - m)); lG.at(P[0], P[1], win(t, 83.7, 84.56, 0.05, 0.1), 1); ping(t, 84.5, A.pN[0], A.pN[1], 420);
  // 98 slips drop in, then light up one after another while the clock runs
  const done = 1 - seg(t, 93.35, 93.9, E.in2), lit = clamp((t - 88.05) / 2.15, 0, 1) * N, one = seg(t, 91.35, 91.8, E.io2); sl.forEach((q, i) => {
    const c = i % 14, rw = Math.floor(i / 14), a = land(t, 86.0 + rw * 0.09 + c * 0.028, 0.36), hot = clamp(lit - i, 0, 1); V4.xf(q.g, q.x, q.y + (1 - done) * 420 * (0.6 + 0.4 * ((i * 7) % 5) / 5), { s: a.s * (1 + 0.28 * Math.sin(Math.PI * clamp((lit - i) / 5, 0, 1))), o: a.o * done * mix(1, 0.42, one) }); q.g.__ln.setAttribute("fill", hot > 0.5 ? C.copper : "#9FA7A6"); });
  const cp = land(t, 86.3); cap.at(960, 458, { s: cp.s, o: cp.o * done });
  // the slips in the cable
  runs.forEach((g, i) => { const st0 = 88.05 + i * 0.24, q = clamp((t - st0) / 0.62, 0, 1), p = A.cable.atL(A.cable.L * (1 - q)); V4.xf(g, p[0], p[1] - 30, { s: k * 0.62, o: q > 0 && q < 1 ? 1 : 0 }); });
  const o1 = seg(t, 91.45, 92.85, E.io2), po = scr(A.cable.atL(A.cable.L * (1 - o1))), on1 = win(t, 91.35, 93.1, 0.15, 0.25); V4.xf(oneG, po[0], po[1] - 14, { s: 1.75, o: on1 }); oneL.at(po[0], po[1] - 14, on1 * 0.9, 1);
  // the clock: sixteen hours, then a ten-minute slice
  const ck = land(t, 87.75), h16 = 16 * clamp((t - 88.05) / 2.15, 0, 1), cx = mix(700, 610, seg(t, 91.1, 91.45, E.io2)); V4.xf(CK, cx, 262, { s: ck.s, o: ck.o * done }); const w10 = seg(t, 91.45, 92.85, E.io2) * 60, base = (h16 % 1) * 360; hh.setAttribute("transform", "rotate(" + f2(h16 * 30 + w10 / 12) + ")"); mh.setAttribute("transform", "rotate(" + f2(base + w10) + ")");
  { const a = w10 * Math.PI / 180; wedge.setAttribute("d", w10 > 0.5 ? "M0,0 L0,-92 A92,92 0 0 1 " + f2(92 * Math.sin(a)) + "," + f2(-92 * Math.cos(a)) + " Z" : "M0,0"); }
  const a = land(t, 88.55), b = land(t, 91.7); t16.at(1072, 262, { s: a.s, o: a.o * (1 - seg(t, 91.0, 91.3)) }); t10.at(1092, 262, { s: b.s, o: b.o * done });
  // by ship: ten days on the surface
  const g = clamp((t - 93.95) / 2.0, 0, 1), sx = mix(1330, -1330, g), day = Math.min(10, Math.max(1, Math.ceil(g * 10))); ste.at(sx, A.SEA + 78 + 5 * Math.sin(t * 2.1), { r: 0.8 * Math.sin(t * 1.7), o: seg(t, 93.7, 94.0) }); trail.setAttribute("d", "M" + f2(Math.max(sx + 430, sx)) + "," + (A.SEA + 40) + " H1660"); V4.op(trail, t > 93.95 && sx < 1230 ? 0.9 : 0);
  days.forEach((d, i) => { const l = i === 9 ? land(t, 95.88, 0.42) : { s: 1, o: 1 }; d.at(960, 214, { s: l.s, o: t > 94.2 && (i === 9 ? t >= 95.88 : day === i + 1 && t < 95.88) ? l.o : 0 }); });
}, T0, T0 + LEN + 0.1);
// ---------------------------------------------------------------- the two people, under their own shore
const card = (o) => { const p = Kit.portrait(st, o); p.plate.querySelector(".kit-plate-name").style.fontSize = "36px"; const q = p.plate.querySelector(".kit-plate-role"); if (q) q.style.fontSize = "19px"; st.el.insertBefore(p.el, st.el.querySelector(".kit-vignette")); return p; };
card({ src: "assets/portraits/victoria.jpg", name: "Queen Victoria", role: "Britain", x: 1714, y: 690, w: 286, seed: 4, fit: "xMidYMin slice" }).in(tl, sc.T(81.85));
card({ src: "assets/portraits/buchanan.jpg", name: "James Buchanan", role: "American president", x: 206, y: 690, w: 286, seed: 9, fit: "xMidYMin slice" }).in(tl, sc.T(84.05));
sc.done();
