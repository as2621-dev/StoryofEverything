// c5 "voice" (old times 0-12.2): chapter card; two rooms with the sea between them and electricity in the cable: dots, dashes, voices.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const LEN = 12.6, sc = V4.scene("voice", LEN, { date: "" }), st = sc.st, tl = sc.tl, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
PANELS.card(sc, { n: 4, name: "The Glass", chapter: 0.8, at: 2.62, out: 4.75 });
sc.date(6.4, "1858"); sc.date(10.5, "1956");

const A = sc.world(4.1, LEN + 0.1), sky = S("g", null, A), clG = S("g", null, A), W = S("g", null, A), GY = 940, TB = 700;
S("circle", { cx: 1130, cy: 250, r: 150, fill: paper("#F1DCA2"), opacity: 0.9 }, sky); const clo = V4.clouds(clG, [[1, 420, 40, 520, 7], [2, 1010, 210, 480, 9], [3, 1220, -60, 440, 6]]);
// ---------------- the sea between them
const B = [[270, 946], [345, 962], [410, 1010], [470, 1120], [540, 1330], [630, 1540], [735, 1650], [850, 1684], [960, 1690], [1070, 1684], [1185, 1650], [1290, 1540], [1380, 1330], [1450, 1120], [1510, 1010], [1575, 962], [1650, 946]], bc = V4.curve(B, 12);
const ship = V4.pic(W, "steamer", { w: 330, ay: 0.94 }), deep = V4.deep(W, { x0: 300, x1: 1620, y: 1080, to: 1800, at: [0, 130, 280, 420, 520], colors: ["#557789", "#3E5B70", "#2C455A", "#20374B", "#18293B"] }), sea = V4.sea(W, { x0: 320, x1: 1600, y: 1030, rows: 2, step: 34, wl: 110, amp: 9, to: 1130 });
const under = (dy, dx) => "M-3200," + (952 + dy) + " H" + (270 - dx) + " " + V4.toD(bc.map(([x, y]) => [x + (x < 960 ? -dx : dx) * clamp((1690 - y) / 700, 0, 1), y + dy])).replace(/^M/, "L") + " H5200 V3400 H-3200 Z";
V4.draw(W, [{ d: under(0, 0), fill: "#C6B489" }, { d: under(26, 26), fill: C.soil[0], flat: true }, { d: under(90, 80), fill: C.soil[1], flat: true }, { d: under(240, 190), fill: C.soil[2], flat: true }]);
// ---------------- the two rooms
const room = (x0, x1, wall, stripe, wx, tx0, tx1) => {
  const g = S("g", null, W), rx0 = x0 - 90, rx1 = x1 + 90, ax = (x0 + x1) / 2, ay = -210; let tiles = ""; for (let r = 1; r < 6; r++) { const y = 130 - r * 58, k = (130 - y) / 340; tiles += " M" + f2(mix(rx0, ax, k) + 14) + "," + y + " H" + f2(mix(rx1, ax, k) - 14); }
  V4.draw(g, [{ d: "M" + rx0 + ",136 L" + ax + "," + ay + " L" + rx1 + ",136 Z", fill: "#B2553D" }, { d: tiles, stroke: "#974330", sw: 7, flat: true }, { d: "M" + (x0 - 38) + ",130 H" + (x1 + 38) + " V" + (GY + 14) + " H" + (x0 - 38) + " Z", fill: "#F0E7D2" }, { d: "M" + x0 + ",168 H" + x1 + " V900 H" + x0 + " Z", fill: wall }]);
  let d = ""; for (let x = x0 + 44; x < x1; x += 88) d += " M" + x + ",170 V690"; S("path", { d, stroke: stripe, "stroke-width": 26, fill: "none", opacity: 0.55 }, g);
  V4.draw(g, [{ d: "M" + x0 + ",690 H" + x1 + " V900 H" + x0 + " Z", fill: "#A98A5E", flat: true }, { d: "M" + x0 + ",690 H" + x1, stroke: "#8C6F47", sw: 14, flat: true, cap: "butt" }, { d: "M" + x0 + ",898 H" + x1 + " V" + (GY - 6) + " H" + x0 + " Z", fill: "#7A5B3A", flat: true },
    { d: "M" + (wx - 118) + ",236 h236 v290 h-236 Z", fill: "#F4EEDD" }, { d: "M" + (wx - 98) + ",256 h196 v250 h-196 Z", fill: "#BFD3D6", flat: true }, { d: "M" + (wx - 98) + ",420 C" + (wx - 40) + ",380 " + (wx + 40) + ",400 " + (wx + 98) + ",372 V506 H" + (wx - 98) + " Z", fill: "#A9B587", flat: true }, { d: "M" + wx + ",256 v250 M" + (wx - 98) + ",381 h196", stroke: "#F4EEDD", sw: 12, flat: true, cap: "butt" },
    { d: "M" + tx0 + "," + TB + " H" + tx1 + " V" + (TB + 34) + " H" + tx0 + " Z", fill: "#7C5734" }, { d: "M" + (tx0 + 46) + "," + (TB + 34) + " h40 v164 h-40 Z M" + (tx1 - 86) + "," + (TB + 34) + " h40 v164 h-40 Z", fill: "#664626" }, { d: "M" + (tx0 + 8) + "," + (TB + 8) + " H" + (tx1 - 8), stroke: "#9A7148", sw: 5, flat: true }]);
};
room(-880, 220, "#DDCDA6", "#D0BD90", -30, -800, -90); room(1700, 2800, "#C9D0C4", "#BAC3B5", 1950, 2010, 2720);
// ---------------- the cable from table to table; its layers are strokes on one line, so they share one axis
const KX = -440, MX = 2290, K1 = [KX + 92, TB - 46], bed = bc.filter((p) => p[0] >= 345 && p[0] <= 1575).map(([x, y]) => [x, y - 15]);
const P = V4.path(V4.curve([K1, [KX + 190, TB - 14], [-110, TB - 12], [-70, TB + 30], [-60, 860], [10, 985], [180, 1010]], 14).concat(bed.filter((p) => p[1] > 1000), V4.curve([[1740, 1010], [1910, 985], [1976, 860], [1986, TB + 30], [2030, TB - 12], [2150, TB - 12], [MX - 60, TB - 30]], 14)));
const cabG = S("g", null, W), lay = [["#3B4349", 46], ["#8B9196", 40], [C.hemp, 33], [C.gum, 27], [C.gumDark, 12.6]].map(([c, w]) => S("path", { d: P.d, fill: "none", stroke: c, "stroke-width": w, "stroke-linejoin": "round", "stroke-linecap": "round" }, cabG));
cabG.insertBefore(S("path", { d: P.d, fill: "none", stroke: "#5E656B", "stroke-width": 40, "stroke-dasharray": "2.4 5.2" }, cabG), lay[2]);
const cu = V4.wire(cabG, P, [[C.copper, 11.4], ["#F0A25E", 3, 0.75]]), el = V4.flow(cabG, P, { color: "#FFE3B4", r: 7, gap: 74, halo: 0.45 });
const mor = [8.7, 8.88, 9.06].map((a) => [a, 0.06]).concat([9.36, 9.68, 10.0].map((a) => [a, 0.21])), mp = mor.map(() => V4.wire(cabG, P, [["#E08A45", 62, 0.35], ["#FFC98A", 34, 0.6], ["#FFF6E2", 19]]));
const wv = [["#E08A45", 34, 0.3], ["#FFF0D6", 12, 1]].map(([c, w, o]) => S("path", { fill: "none", stroke: c, "stroke-width": w, opacity: o, "stroke-linejoin": "round", "stroke-linecap": "round" }, cabG));
// ---------------- the machines on the tables: first a switch and a magnet, then two telephones
const kG = S("g", null, W), key = GEAR.key(kG), rG = S("g", null, W); V4.draw(rG, [{ d: "M2560,300 h46 v400 h-46 Z", fill: GEAR.WOOD }, { d: "M2500,668 h150 v32 h-150 Z", fill: GEAR.WOOD2 }]); const mag = GEAR.magnet(rG, { h: 200, turns: 9 }); mag.g.setAttribute("transform", "translate(" + MX + "," + TB + ")"); const arm = GEAR.arm(rG, { len: 400, plate: 2583 - MX, up: 4.6 });
const p1 = V4.pic(W, "desk-phone", { w: 560, ay: 0.985 }), p2 = V4.pic(W, "desk-phone", { w: 560, ay: 0.985, flip: true }), rg = V4.rings(W, C.copper, 3);
const hop = (g, t, a) => { const u = clamp((t - a) / 0.34, 0, 1); g.setAttribute("transform", (g === kG ? "translate(" + KX + "," + f2(TB - 260 * E.in2(u)) + ")" : "translate(0," + f2(-260 * E.in2(u)) + ")")); V4.op(g, 1 - seg(u, 0.55, 1)); };
const cam = V4.cam([[sky, 0.12, 0.2], [clG, 0.6], [W, 1]]);
sc.on((t) => {
  cam({ x: track(t, [[4.1, 880], [6.2, 960, E.out2]]), y: track(t, [[4.1, 800], [6.2, 826, E.out2]]), s: Math.exp(track(t, [[4.1, Math.log(0.56)], [6.2, Math.log(0.507), E.out2], [LEN, Math.log(0.519), E.lin]])) });
  clo(t); sea.paint(t); deep.paint(t); ship.at(560 + 34 * t, 1040 + 3 * Math.sin(t * 1.3), { r: 0.8 * Math.sin(t * 1.1), o: 1 - seg(t, 10.12, 10.42) });
  // electricity: a steady run of dots, then Morse, then a voice
  el.paint(t * 640, 0, P.L * seg(t, 5.2, 7.5, E.io2), 1 - seg(t, 8.35, 8.62));
  const SP = 1750; let kd = 0, ar = 0; mor.forEach(([a, d], i) => { const x1 = (t - a) * SP, x0 = (t - a - d) * SP; mp[i].draw(clamp(x0, 0, P.L), clamp(x1, 0, P.L)); mp[i].o(x1 <= 0 || x0 >= P.L ? 0 : 1); if (t >= a - 0.03 && t < a + d + 0.02) kd = 1; });
  key.set(Math.max(kd, 0)); arm.at(2583, 372, 0.12); mag.wind(1).hot(0, t);
  hop(kG, t, 10.12); hop(rG, t, 10.12); const l1 = land(t, 10.32, 0.36), l2 = land(t, 10.44, 0.36); p1.at(KX, TB + 4, l1); p2.at(2370, TB + 4, l2);
  const f = (t - 10.62) * 3300; let d = ""; if (f > 0 && t < 13.6) { for (let s = Math.max(0, f - 2600); s <= Math.min(P.L, f); s += 9) { const q = P.atL(s), r = q[2] * Math.PI / 180, e = Math.min(1, (f - s) / 260) * Math.min(1, s / 120) * Math.min(1, (P.L - s) / 120), am = e * (16 + 14 * Math.sin(s / 190 - t * 3) + 8 * Math.sin(s / 71)) * Math.sin(s / 15.5 - t * 26); d += (d ? "L" : "M") + f2(q[0] - Math.sin(r) * am) + "," + f2(q[1] + Math.cos(r) * am); } } wv.forEach((p) => { p.setAttribute("d", d || "M-9999,0"); }); V4.op(wv[0], 0.3); V4.op(wv[1], 1);
  rg(t, 10.62, KX, TB - 200, 300);
}, 4.1, LEN + 0.1);
sc.done();
