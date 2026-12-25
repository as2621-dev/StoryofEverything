// c2 "how" (paragraphs 12-14, old clock 3.9-46.05): two cut-away rooms with a long wire between them. The camera stays on the parts
// as they are named: battery, switch, wire; then the far end: coil, arm, paper strip, spring; then dots, dashes and letters.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const LEN = 46.05, sc = V4.scene("how", LEN, { date: "", active: 1 }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);

const HO = sc.world(3.2, 38.3), sky = S("g", null, HO), clG = S("g", null, HO), W = S("g", null, HO);
S("circle", { cx: 1480, cy: 250, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky); const blow = V4.clouds(clG, [[1, 1900, 60, 700, -9], [2, 2700, -60, 640, -8], [3, 3500, 90, 620, -7], [4, 4300, -20, 460, -8], [1, 5000, 60, 680, -9], [2, 5900, -90, 620, -7], [3, 900, -160, 560, -6], [4, 200, 0, 420, -6]]);
const GY = 940, TB = 700; // ground, table top
V4.strip(W, "fields", { x: -4390, y: -1197, w: 4195, tiles: [0, 1, 2, 3] }); rect(W, -4400, 1090, 17000, 1800, C.soil[1]);
// one room in section: roof, cut walls, wallpaper, floor, window, table
const room = (x0, x1, wall, stripe, wx, tx0, tx1) => {
  const g = S("g", null, W), w = x1 - x0;
  let tiles = ""; const rx0 = x0 - 110, rx1 = x1 + 110, apex = [(x0 + x1) / 2, -330]; for (let r = 1; r < 7; r++) { const y = 130 - r * 66, k = (130 - y) / 460; tiles += " M" + f2(mix(rx0, apex[0], k) + 14) + "," + y + " H" + f2(mix(rx1, apex[0], k) - 14); }
  V4.draw(g, [{ d: "M" + rx0 + ",136 L" + apex[0] + "," + apex[1] + " L" + rx1 + ",136 Z", fill: "#B2553D" }, { d: tiles, stroke: "#974330", sw: 7, flat: true }, { d: "M" + (x0 - 38) + ",130 H" + (x1 + 38) + " V" + (GY + 12) + " H" + (x0 - 38) + " Z", fill: "#F0E7D2" }, { d: "M" + x0 + ",168 H" + x1 + " V900 H" + x0 + " Z", fill: wall }]);
  let d = ""; for (let x = x0 + 44; x < x1; x += 88) d += " M" + x + ",170 V690"; S("path", { d, stroke: stripe, "stroke-width": 26, fill: "none", opacity: 0.55 }, g);
  V4.draw(g, [{ d: "M" + x0 + ",690 H" + x1 + " V900 H" + x0 + " Z", fill: "#A98A5E", flat: true }, { d: "M" + x0 + ",690 H" + x1, stroke: "#8C6F47", sw: 14, flat: true, cap: "butt" }, { d: "M" + x0 + ",898 H" + x1 + " V" + (GY - 6) + " H" + x0 + " Z", fill: "#7A5B3A", flat: true },
    { d: "M" + (wx - 118) + ",236 h236 v290 h-236 Z", fill: "#F4EEDD" }, { d: "M" + (wx - 98) + ",256 h196 v250 h-196 Z", fill: "#BFD3D6", flat: true }, { d: "M" + (wx - 98) + ",420 C" + (wx - 40) + ",380 " + (wx + 40) + ",400 " + (wx + 98) + ",372 V506 H" + (wx - 98) + " Z", fill: "#A9B587", flat: true }, { d: "M" + wx + ",256 v250 M" + (wx - 98) + ",381 h196", stroke: "#F4EEDD", sw: 12, flat: true, cap: "butt" },
    { d: "M" + tx0 + "," + TB + " H" + tx1 + " V" + (TB + 34) + " H" + tx0 + " Z", fill: "#7C5734" }, { d: "M" + (tx0 + 46) + "," + (TB + 34) + " h40 v164 h-40 Z M" + (tx1 - 86) + "," + (TB + 34) + " h40 v164 h-40 Z", fill: "#664626" }, { d: "M" + (tx0 + 8) + "," + (TB + 8) + " H" + (tx1 - 8), stroke: "#9A7148", sw: 5, flat: true }]);
  return g;
};
const RA = [-260, 1700], RB = [6460, 8420];
const XS = [2300, 3150, 4000, 4850, 5700], pl = V4.poleLine(W, { xs: XS, y: GY + 6, h: 900, sag: 74 }); pl.gw.setAttribute("display", "none");
room(RA[0], RA[1], "#DDCDA6", "#D0BD90", 1500, 130, 1310); room(RB[0], RB[1], "#C9D0C4", "#BAC3B5", 6640, 6700, 8290);
// sender: battery, key
const BX = 340, KX = 900, bat = GEAR.battery(W), kG = S("g", null, W), key = GEAR.key(kG);
// receiver: magnet, arm, reel, strip, spring
const MX = 7560, PX = 7880, AY = 404, SX = 7000, wireBack = S("g", null, W), rcv = S("g", null, W);
const PIVOT = S("g", null, rcv); V4.draw(PIVOT, [{ d: "M" + (PX - 26) + ",170 h52 v530 h-52 Z", fill: GEAR.WOOD }, { d: "M" + (PX - 176) + ",170 h202 v34 h-202 Z", fill: GEAR.WOOD }, { d: "M" + (PX - 90) + ",664 h180 v36 h-180 Z", fill: GEAR.WOOD2 }]);
V4.draw(rcv, [{ d: "M" + (SX - 44) + ",548 h128 v152 h-128 Z", fill: GEAR.WOOD }, { d: "M" + (SX + 236) + ",572 h108 v128 h-108 Z", fill: GEAR.WOOD2 }]);
const reel = S("g", null, rcv), RX = SX + 290, RY = 566; V4.draw(reel, [{ circle: [0, 0, 92], fill: "#EFE7D0" }, { circle: [0, 0, 74], stroke: "#CDBF9C", sw: 3, flat: true }, { circle: [0, 0, 56], stroke: "#CDBF9C", sw: 3, flat: true }, { circle: [0, 0, 34], fill: GEAR.WOOD }, { d: "M-24,0 H24 M0,-24 V24", stroke: "#B98B57", sw: 6, flat: true }]);
const roll = S("g", null, rcv); V4.draw(roll, [{ circle: [0, 0, 40], fill: GEAR.BRASS }, { d: "M-26,0 H26", stroke: "#E4BE73", sw: 6, flat: true }]); roll.setAttribute("transform", "translate(" + (SX + 20) + ",546)");
const strip = V4.path(V4.curve([[RX, RY - 56], [SX + 150, 492], [SX + 40, 506], [SX - 90, 508], [SX - 200, 522], [SX - 292, 590], [SX - 322, 700], [SX - 330, 820], [SX - 331, 906]], 16)), stS = S("path", { d: strip.d, fill: "none", stroke: "#000", "stroke-opacity": 0.16, "stroke-width": 64, transform: "translate(5,9)", "stroke-linejoin": "round" }, rcv), stP = S("path", { d: strip.d, fill: "none", stroke: "#FBF5E4", "stroke-width": 62, "stroke-linejoin": "round" }, rcv), stE = S("path", { d: strip.d, fill: "none", stroke: "#D9CCAC", "stroke-width": 2.5, "stroke-dasharray": "30 26", transform: "translate(0,-22)" }, rcv), mark = S("path", { d: "M0,0", fill: "none", stroke: C.ink, "stroke-width": 17, "stroke-linecap": "round" }, rcv); rcv.appendChild(reel); // the paper comes off the back of the roll and hangs down to the floor
const mag = GEAR.magnet(rcv, { h: 250, turns: 11 }); mag.g.setAttribute("transform", "translate(" + MX + "," + TB + ")");
const spr = GEAR.spring(rcv, 9, 24), arm = GEAR.arm(rcv, { len: PX - SX, plate: PX - MX, tip: "stylus", up: 4.4 }), eyes = [0, 1].map(() => S("circle", { r: 11, fill: "none", stroke: GEAR.BRASS, "stroke-width": 7 }, rcv)), sprG = V4.glow(rcv, "warm", 170);
// the wire, end to end; the dots use the same line
const K0 = [KX - 104, TB - 44], K1 = [KX + 92, TB - 46], wA = V4.path(V4.curve([[BX + bat.plus[0], TB + bat.plus[1]], [BX + 176, TB - 262], [BX + 268, TB - 196], [BX + 316, TB - 96], [KX - 210, TB - 52], K0], 14)), lever = [[KX - 100, TB - 104], [KX + 90, TB - 98], [KX + 90, TB - 60], K1];
const out = V4.curve([K1, [KX + 170, TB - 14], [1220, TB - 12], [1330, TB - 40], [1390, 560], [1560, 210], [1700, 190], [1950, 200], [XS[0] - pl.w * 0.385, pl.tops[0][1]]], 12), inn = V4.sag([XS[4] + pl.w * 0.385, pl.tops[4][1]], [RB[0] + 4, 200], 60).concat(V4.curve([[RB[0] + 4, 200], [6590, 214], [6700, 320], [6726, 560], [6776, TB - 14], [7050, TB - 12], [7360, TB - 12], [MX - mag.cw / 2 + 2, TB + mag.foot[1] + 4]], 12));
const lineP = V4.path(out.concat(pl.P.pts, inn)), all = V4.path(wA.pts.concat(lever, lineP.pts)), wAw = V4.wire(wireBack, wA, [["#3A2B1C", 13], [C.copper, 8]]), wLg = S("g", null, W); W.insertBefore(wLg, kG); const wLw = V4.wire(wLg, lineP, [["#3A2B1C", 13], [C.copper, 8]]);
const LK = wA.L + V4.path(lever).L, dotsG = S("g", null, W), dots = V4.flow(dotsG, all, { color: "#FFB46E", r: 8.5, gap: 62, halo: 0.42 }), headG = V4.glow(dotsG, "copper", 90);
W.insertBefore(dotsG, rcv); W.insertBefore(dotsG, mag.g.parentNode); // under the receiver's coil
const hand = GEAR.hand(W, 900);
// words
const hello = V4.tag(W, "Hello", { size: 92 }), tBat = V4.tag(W, "Battery", { size: 56 }), tKey = V4.tag(W, "Switch", { size: 56 });
const lab = (s, o) => V4.tag(W, s, Object.assign({ size: 50 }, o)), lIron = lab("Iron", {}), lMag = lab("Magnet", { color: C.red }), lSp = lab("Spring", {}), lArm = lab("Metal arm", {});
const q0 = V4.txt(W, "?", { size: 190, fill: C.red });
const cam = V4.cam([[sky, 0.02, 0.04], [clG, 0.5], [W, 1]]);
const V = (t) => ({
  x: track(t, [[3.2, 790], [7.2, 840], [9.9, 800, E.io2], [11.1, 4080, E.io3], [11.5, 4080], [12.3, 930, E.io3], [15.4, 938, E.lin], [18.55, 934, E.lin], [20.35, 7440, E.io3], [28.4, 7440, E.lin], [29.7, 7075, E.io3], [32.4, 7060, E.lin], [33.7, 7440, E.io3], [38.4, 7440]]),
  y: track(t, [[3.2, 470], [9.9, 500, E.io2], [11.1, -210, E.io3], [11.5, -210], [12.35, 502, E.io3], [15.4, 504, E.lin], [18.55, 502, E.lin], [19.45, 430, E.io2], [20.35, 436, E.io3], [28.4, 442, E.lin], [29.7, 500, E.io3], [32.4, 500], [33.7, 436, E.io3], [38.4, 442, E.lin]]),
  s: track(t, [[3.2, 0.9], [7.2, 1.0, E.out2], [9.9, 1.02, E.io2], [11.1, 0.212, E.io3], [11.5, 0.216, E.lin], [12.3, 1.26, E.io3], [15.4, 1.28, E.lin], [18.55, 1.26, E.lin], [19.45, 0.42, E.io2], [20.35, 1.1, E.io3], [28.4, 1.13, E.lin], [29.7, 1.85, E.io3], [32.4, 1.95, E.lin], [33.7, 1.1, E.io3], [38.4, 1.13, E.lin]])
});
const ON = 12.45, OFF = 15.95, ARR = 23.3, OFF2 = 34.25, SPD = 1500;
const press = (t) => Math.min(E.out3(clamp((t - ON + 0.06) / 0.09, 0, 1)), 1 - E.out3(clamp((t - OFF) / 0.13, 0, 1)));
const down = (t) => { const a = E.out3(clamp((t - 27.02) / 0.1, 0, 1)), r = t - 35.78, b = r <= 0 ? 0 : 1 - Math.exp(-r * 7) * Math.cos(r * 19); return a * (1 - Math.min(1.12, b)); };
sc.on((t) => {
  cam(V(t)); blow(t);
  // the question, then the three parts
  const h = land(t, 5.02), hx = seg(t, 7.35, 7.75, E.in2); hello.at(560, TB - 74 - 60 * hx, { s: h.s * (1 - 0.3 * hx), o: h.o * (1 - hx) }); const q = land(t, 6.35); q0.at(1130, 520, { s: q.s, o: q.o * (1 - seg(t, 7.2, 7.5)) });
  const b = land(t, 8.02), k = land(t, 9.02); V4.xf(bat.g, BX, TB - 60 * (1 - seg(t, 7.98, 8.3, E.out3)), { s: 1, o: b.o }); V4.xf(kG, KX, TB - 60 * (1 - seg(t, 8.98, 9.3, E.out3)), { o: k.o });
  tBat.at(BX, TB + 96, { s: land(t, 8.2).s, o: land(t, 8.2).o * (1 - seg(t, 18.3, 18.8)) }); tKey.at(KX, TB + 96, { s: land(t, 9.2).s, o: land(t, 9.2).o * (1 - seg(t, 18.3, 18.8)) });
  const w1 = seg(t, 5.5, 6.5, E.io2), w2 = seg(t, 10.15, 11.2, E.io2), LL = lineP.L; wLw.draw(t < 9.0 ? 300 : 0, t < 9.9 ? 300 + 760 * w1 : mix(1060, LL, w2)); wAw.o(seg(t, 9.25, 9.45)); wAw.draw(0, wA.L * seg(t, 9.25, 9.75, E.io2));
  // press, run, let go
  const u = press(t); key.set(u); const tip = key.tip(u), in0 = seg(t, 12.0, 12.42, E.out3), lift = seg(t, OFF + 0.02, OFF + 0.45, E.out3), away = seg(t, 17.0, 17.8, E.in2); hand.at(KX + tip[0] + 6 + 1700 * (1 - in0) + 40 * lift + 900 * away, TB + tip[1] - 4 - 230 * (1 - in0) - 74 * lift - 60 * away - 22 * win(t, 12.3, 12.46, 0.08, 0.06), { r: -13 + 5 * lift, o: t > 12.0 && t < 17.9 ? 1 : 0 }); // it comes in only when the camera is close: its sleeve never ends inside the picture
  const run = t < 19, front = run ? Math.min(all.L, SPD * Math.max(0, t - ON)) : 0, a1 = run ? 1 - seg(t, OFF, OFF + 0.5) : 0, stopT = Math.min(t, OFF + 0.12), a2 = win(t, ARR - 0.1, OFF2 + 0.3, 0.1, 0.35), f2r = Math.min(all.L, all.L - 1500 + 1500 * seg(t, ARR - 0.4, ARR + 0.9, E.lin));
  if (run) { dots.paint(stopT * 520, 0, front, t > ON ? a1 : 0); const p = all.atL(front); headG.at(p[0], p[1], t > ON && front < 4200 ? a1 : 0, 1); } else { dots.paint(Math.min(t, OFF2) * 420, all.L - 1700, f2r, a2); const p = all.atL(f2r); headG.at(p[0], p[1], win(t, ARR - 0.3, ARR + 1.0, 0.1, 0.2), 1); }
  // the far end
  mag.wind(seg(t, 20.35, 21.75, E.lin)); const hot = win(t, 24.3, 34.75, 1.4, 0.45); mag.hot(hot, t, win(t, ARR + 0.85, OFF2 + 0.3, 0.2, 0.3));
  const d = down(t); arm.at(PX, AY, d); const s0 = arm.pt(PX, AY, d, PX - 7740, -13); spr.at(7740, 206, s0[0], s0[1] - 8); [[7740, 205], [s0[0], s0[1] - 5]].forEach((p, i) => { eyes[i].setAttribute("cx", f2(p[0])); eyes[i].setAttribute("cy", f2(p[1])); }); sprG.at(7740, 300, 0.75 * win(t, 35.55, 37.2, 0.2, 0.5), 1);
  const mv = clamp(t - 28.62, 0, 99), sh = 130 * mv + 0, x0 = 275; reel.setAttribute("transform", "translate(" + RX + "," + RY + ") rotate(" + f2(-sh / 92 * 57.3) + ")"); stE.setAttribute("stroke-dashoffset", f2(-sh)); // marks leave the stylus and travel along the strip
  const born = 0, dead = 130 * (35.8 - 28.62), aL = x0 + Math.max(0, sh - dead), bL = x0 + sh; mark.setAttribute("d", t > 27.1 ? strip.part(aL, Math.max(aL + 0.8, Math.min(bL, strip.L - 30))) || "M0,0" : "M0,0"); V4.op(mark, t > 27.08 && aL < strip.L - 40 ? 1 : 0);
  const li = land(t, 21.5), lm = land(t, 25.82), swap = seg(t, 25.7, 25.85) * (1 - seg(t, 34.55, 34.8)); lIron.at(MX, TB + 96, { s: li.s, o: li.o * (1 - swap) * (1 - seg(t, 28.2, 28.6) * (1 - seg(t, 33.4, 33.8))) }); lMag.at(MX, TB + 96, { s: lm.s, o: lm.o * swap * (1 - seg(t, 28.3, 28.7) * (1 - seg(t, 33.4, 33.8))) });
  const la = land(t, 27.5); lArm.at(SX + 330, AY - 72, { s: la.s, o: la.o * (1 - seg(t, 28.4, 28.7)) }); const ls = land(t, 35.62); lSp.at(7740 - 170, 270, { s: ls.s, o: ls.o });
}, 3.2, 38.3);
// ================================================================ a dot, a dash, and letters (37.9-46.05)
const CL = sc.world(37.75, 46.4), L1 = S("g", null, CL); rect(L1, 0, 0, 1920, 1080, "#E7DEC8");
const KS = 1.28, kx = 470, ky = 560, k2G = S("g", null, L1); V4.draw(k2G, [{ d: "M-20,560 H1960 V598 H-20 Z", fill: "#7C5734" }, { d: "M-20,570 H1950", stroke: "#9A7148", sw: 5, flat: true }]);
const link = V4.path(V4.curve([[kx + 118, 524], [820, 546], [1100, 552], [1500, 548], [1980, 552]], 14)), lkW = V4.wire(L1, link, [["#3A2B1C", 13], [C.copper, 8]]), lkF = V4.flow(L1, link, { color: "#FFB46E", r: 8, gap: 56, halo: 0.42 }), key2 = GEAR.key(S("g", { transform: "translate(" + kx + "," + ky + ") scale(" + KS + ")" }, L1));
const SY = 872, SH = 168, stylX = 1210; V4.draw(L1, [{ d: "M-30," + (SY - SH / 2) + " H1950 V" + (SY + SH / 2) + " H-30 Z", fill: "#FBF5E4" }]); const eg = S("path", { d: "M-40," + (SY - SH / 2 + 20) + " H1960 M-40," + (SY + SH / 2 - 20) + " H1960", stroke: "#D9CCAC", "stroke-width": 5, "stroke-dasharray": "5 34", "stroke-linecap": "round", fill: "none" }, L1);
const mk = [0, 1].map(() => S("path", { stroke: C.ink, "stroke-width": 44, "stroke-linecap": "round", fill: "none" }, L1)), arm2 = GEAR.arm(L1, { len: 860, plate: 560, tip: "stylus", up: 5.5 }), hand2 = GEAR.hand(L1, 1040), tD = V4.txt(L1, "Dot", { size: 84, fill: C.red }), tA = V4.txt(L1, "Dash", { size: 84, fill: C.red });
const PR = [[38.98, 39.22], [40.92, 41.72]], VS = 215, held = (t) => Math.max(...PR.map((p) => Math.min(E.out3(clamp((t - p[0] + 0.05) / 0.07, 0, 1)), 1 - E.out3(clamp((t - p[1]) / 0.1, 0, 1)))));
const L2 = sc.world(42.35, 46.4, { parent: CL }); rect(L2, 0, 0, 1920, 1080, "#E7DEC8"); const cells = "ABDEGHKMNSTW".split("").map((ch, i) => { const g = S("g", null, L2), c = GEAR.code(ch, 26); V4.draw(g, [{ d: V4.rr(-196, -132, 392, 264, 12), fill: i % 2 ? "#F7F0DE" : "#F1E8D2" }]); V4.txt(g, ch, { y: 34, size: 138 }); S("path", { d: c.marks.map((m) => "M" + f2(m.x - c.W / 2 + 9) + ",88 h" + f2(Math.max(0.1, m.w - 18))).join(" "), stroke: C.red, "stroke-width": 20, "stroke-linecap": "round", fill: "none" }, g); return { g, x: 330 + (i % 4) * 420, y: 290 + Math.floor(i / 4) * 278, t0: 42.84 + i * 0.125 }; });
sc.on((t) => {
  const u = held(t), run = Math.min(t, 42.75); key2.set(u); const tip = key2.tip(u); hand2.at(kx + tip[0] * KS + 8, ky + tip[1] * KS - 4 - 60 * (1 - Math.max(u, seg(t, 38.6, 38.92) * 0.6)) - 40 * (1 - seg(t, 38.0, 38.6, E.out3)), { r: -13 + 3 * (1 - u) });
  lkF.paint(t * 620, 0, link.L, u); arm2.at(2070, SY - SH / 2 - 92, u); eg.setAttribute("stroke-dashoffset", f2(VS * run));
  PR.forEach((p, i) => { const a = p[0], b = Math.min(t, p[1]), x0 = stylX - VS * (run - a) + 20, x1 = stylX - VS * (run - b) + 20, w = Math.max(0.1, x1 - x0); mk[i].setAttribute("d", "M" + f2(x0) + "," + SY + " h" + f2(w)); V4.op(mk[i], t > a ? 1 : 0); const L = i ? tA : tD, l = land(t, i ? 41.74 : 39.42); L.at((x0 + x1) / 2, SY - SH / 2 - 34, { s: l.s, o: l.o }); });
  V4.op(L1, t < 42.82 ? 1 : 0);
  cells.forEach((c) => { const l = land(t, c.t0, 0.36); V4.xf(c.g, c.x, c.y, { s: l.s, o: l.o, r: 1.2 * Math.sin(c.x + c.y) }); });
}, 37.75, 46.4);
V4.slide(sc, HO, CL, 37.8, 0.45, "x", 1); V4.slide(sc, L1, L2, 42.35, 0.45, "x", 1);
sc.done();
