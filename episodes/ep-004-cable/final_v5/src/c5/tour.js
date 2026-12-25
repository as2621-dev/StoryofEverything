// c5 "tour" (new times 62.05-72): Kao walks from one glass factory to the next and tells people about it; then, in 1970, the first thread that clear:
// light goes in at one end of a full reel and comes out bright at the other.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 62.05, LEN = 9.95, sc = V4.scene("tour", LEN, { t0: T0, date: "1960s", active: 3 }), st = sc.st, uid = st.ctx.id;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc); sc.date(67.95, "1970"); sc.theme(67.84, "navy", 0.3);
// ================================================================ from factory to factory
const A = sc.world(T0, 68.35), sky = S("g", null, A), far = S("g", null, A), W = S("g", null, A), fr = S("g", null, A), GY = 902; rect(sky, -400, -300, 2800, 1700, "#EFE3C6"); S("circle", { cx: 1240, cy: 250, r: 128, fill: paper("#F3D08A") }, sky); const clo = V4.clouds(sky, [[1, 360, 190, 470, 7], [2, 1130, 330, 430, 8], [3, 1840, 150, 430, 6]]);
V4.strip(far, "fields", { x: -1500, y: GY - 0.86 * 2100 * 1210 / 2150 + 26, w: 2100, tiles: [-1, 0, 1, 2, 3, 4] });
V4.draw(W, [{ d: "M-4000," + GY + " H12000 V2000 H-4000 Z", fill: "#C9B98C" }, { d: "M-4000," + (GY + 34) + " H12000 V2000 H-4000 Z", fill: "#A98F63", flat: true }]);
const FX_ = [1130, 3050, 4970], tn = [null, [0.92, 0.12, 0.1, 0, 0.06, 0.1, 0.9, 0.12, 0, 0.05, 0.1, 0.1, 0.92, 0, 0.06, 0, 0, 0, 1, 0], [0.6, 0.2, 0.1, 0, 0, 0.12, 0.74, 0.1, 0, 0.03, 0.14, 0.16, 0.84, 0, 0.06, 0, 0, 0, 1, 0]], WD = [1560, 1500, 1580], sm = [];
FX_.forEach((x, i) => { const s = FX.smoke(W, { n: 11, rise: 250, drift: 150, r0: 14, r1: 62, speed: 0.24, wide: 18, seed: "to" + i, colors: ["#A7A69C", "#8F9391"] }), f = V4.pic(W, "glass-factory", { w: WD[i], ay: 0.985, flip: i === 1 }); f.at(x, GY + 6); if (tn[i]) f.im.setAttribute("filter", FX.tint(st, "to-t" + i + uid, tn[i])); const h = WD[i] * 882 / 1867; sm.push([s, x + (i === 1 ? -1 : 1) * 0.446 * WD[i], GY - h * 0.985]); S("ellipse", { cx: x - (i === 1 ? -1 : 1) * 0.0 * WD[i], cy: GY - 0.1 * h, rx: 10, ry: 4, fill: "none" }, W); });
// Kao, always near the middle of the frame, on the road in front
V4.draw(fr, [{ d: "M-100,985 H2020 V1200 H-100 Z", fill: "#8C7650" }, { d: "M-100,985 H2020 V996 H-100 Z", fill: "#B9A277", flat: true }]); const dash = S("path", { d: "M-600,1042 H2600", stroke: "#D8C9A4", "stroke-width": 13, "stroke-dasharray": "120 100", fill: "none" }, fr), sh = S("ellipse", { cy: 1016, rx: 150, ry: 13, fill: "#3B2C1C", opacity: 0.35 }, fr), man = V4.pic(fr, "walk-man", { h: 640, ay: 1 });
// what he tells: a lamp, a piece of glass, and light all the way through it
const B = S("g", null, fr); S("path", { d: "M-250,-176 a26,26 0 0 1 26,-26 H224 a26,26 0 0 1 26,26 V86 a26,26 0 0 1 -26,26 H-60 L-168,196 L-150,112 H-224 a26,26 0 0 1 -26,-26 Z", fill: paper("#FBF6EA"), filter: Kit.filter(st.svg, "lift") }, B); V4.draw(B, [{ d: V4.rr(-206, -96, 84, 100, 8), fill: "#7E8B92" }, { d: "M-124,-72 h18 v52 h-18 Z", fill: "#59646B" }, { d: "M-84,-82 H150 a9,36 0 0 1 0,72 H-84 a9,36 0 0 1 0,-72 Z", fill: "#7DB6B1" }]);
const inb = S("path", { stroke: "#EFFFFB", "stroke-width": 24, "stroke-linecap": "round", fill: "none" }, B), bh = V4.glow(B, "teal", 92), bw = V4.glow(B, "white", 40);
const cam = V4.cam([[far, 0.35, 1], [W, 1]]);
sc.on((t) => {
  const x = track(t, [[T0, 900], [63.86, 940, E.lin], [67.9, 4830, (u) => mix(E.io2(u), E.sine(u), 0.6)], [68.4, 4850, E.lin]]), v = cam({ x, y: 540, s: 1 }); clo(t); sm.forEach(([s, a, b]) => s.paint(t, a, b, 0.85)); dash.setAttribute("stroke-dashoffset", f2(x * 1.12 % 220));
  // two jumps for joy, then he walks
  const j = t > 62.96 && t < 63.76 ? Math.abs(Math.sin((t - 62.96) / 0.4 * Math.PI)) : 0, go = seg(t, 63.8, 64.1) * (1 - seg(t, 67.7, 68.0)), st_ = Math.abs(Math.sin((t - 63.8) * Math.PI * 2.7)), y = 1016 - 70 * j - 26 * st_ * go, mx = mix(560, 640, seg(t, 63.8, 65)); man.at(mx, y, { r: 2.6 * Math.sin((t - 63.8) * Math.PI * 2.7) * go }); sh.setAttribute("cx", f2(mx)); sh.setAttribute("rx", f2(150 - 40 * (j + 0.4 * st_ * go)));
  const l = land(t, 65.98), k = seg(t, 66.36, 66.86, E.lin); V4.xf(B, mx + 400, 430 + 5 * Math.sin(t * 3), { s: l.s, o: l.o }); inb.setAttribute("d", k > 0 ? "M-84,-46 H" + f2(mix(-84, 146, k)) : "M-999,0"); bh.at(mix(-84, 156, k), -46, k > 0 ? 0.95 : 0, 1 + 0.08 * Math.sin(t * 8)); bw.at(mix(-84, 156, k), -46, k > 0 ? 1 : 0, 1);
}, T0, 68.35);
// ================================================================ 1970: the first clear thread, on its reel
const N = sc.world(67.7, T0 + LEN + 0.1), G = S("g", null, N); V4.slide(sc, A, N, 67.8, 0.45, "x", 1);
rect(G, -200, -200, 2320, 1240, "#33505F"); { let d = ""; for (let x = -150; x < 2150; x += 150) d += "M" + x + ",-200 V920"; S("path", { d, stroke: "#3C5B6B", "stroke-width": 5 }, G); } V4.draw(G, [{ d: "M-200,918 H2120 V1400 H-200 Z", fill: "#6B4E35" }, { d: "M-200,902 H2120 V936 H-200 Z", fill: "#93704D" }, { d: "M-200,906 H2120", stroke: "#AE8A62", sw: 5, flat: true }]);
const RX = 700, RY = 560, RR = 250; V4.draw(G, [{ d: "M" + (RX - 190) + ",904 L" + (RX - 30) + "," + (RY - 10) + " H" + (RX + 30) + " L" + (RX + 190) + ",904 h-64 L" + RX + "," + (RY + 90) + " L" + (RX - 126) + ",904 Z", fill: "#59646B" }]);
const wh = S("g", { transform: "translate(" + RX + "," + RY + ")" }, G); V4.draw(wh, [{ circle: [0, 0, 312], fill: "#C27B3E" }, { circle: [0, 0, 286], fill: "#D99654" }]); S("circle", { r: RR, fill: "none", stroke: "#8FB4B2", "stroke-width": 62 }, wh); for (let i = 0; i < 9; i++) S("circle", { r: RR - 28 + i * 7, fill: "none", stroke: i % 2 ? "#DDEEEA" : "#5E8E8A", "stroke-width": 2 }, wh);
// the thread: its inner end takes the light from the lamp, it runs round and round the reel, and its free end reaches out to the right
const sp = []; for (let i = 0; i <= 400; i++) { const a = Math.PI * 0.5 + i / 400 * Math.PI * 2 * 4.25, r = RR - 26 + 52 * i / 400; sp.push([RX + r * Math.cos(a), RY + r * Math.sin(a)]); }
const e0 = sp[sp.length - 1], free = V4.curve([e0, [e0[0] + 60, e0[1] + 130], [e0[0] + 200, e0[1] + 190], [e0[0] + 400, e0[1] + 90], [1560, 420]], 18), TP = V4.path([[RX, 838], [RX, RY + RR - 26]].concat(sp.slice(1), free.slice(1))), L1 = V4.path([[RX, 838], [RX, RY + RR - 26]].concat(sp.slice(1))).L;
const fl_ = V4.path(free); V4.wire(G, fl_, [["#4F7E7C", 11], ["#DDEEEA", 6.5]]); const lamp = S("g", null, G); V4.draw(lamp, [{ d: V4.rr(RX - 86, 812, 172, 92, 12), fill: "#8794A0" }, { d: "M" + (RX - 58) + ",842 h70 M" + (RX - 58) + ",862 h70", stroke: "#4C575E", sw: 7, flat: true }, { circle: [RX + 54, 866, 10], fill: "#4FD6C2", flat: true }]);
const run = V4.wire(G, TP, [["#3FD0BA", 24, 0.3], ["#8FF0DE", 9, 0.95], ["#FFFFFF", 3.4]]), hd = V4.glow(G, "teal", 110), end = V4.glow(G, "teal", 330), ew = V4.glow(G, "white", 96), rg = V4.rings(G, "#8FF0DE", 3), ring = V4.glow(G, "teal", 520), UI = S("g", null, N), t1 = V4.tag(UI, "1970", { size: 120, color: "#0E6B60" }), t2 = V4.tag(UI, "The first clear thread", { size: 72 }), c2 = V4.cam([[G, 1]]);
sc.on((t) => {
  const u = seg(t, 67.7, T0 + LEN, E.lin); c2({ x: mix(940, 985, u), y: mix(552, 546, u), s: mix(1.02, 1.08, u) });
  const L = track(t, [[69.24, 0], [69.92, L1, E.sine], [70.16, TP.L, E.lin]]), q = TP.atL(L), on = t > 69.24; run.draw(0, L); run.o(on ? 1 : 0); hd.at(q[0], q[1], on && L < TP.L ? 1 : 0); const k = seg(t, 70.12, 70.34), p = 0.5 + 0.5 * Math.sin(t * 5); ring.at(RX, RY, 0.26 * seg(t, 69.3, 70.0), 1); end.at(1560, 420, k * (0.82 + 0.16 * p), 1); ew.at(1560, 420, k, 1); rg(t, 70.16, 1560, 420, 230);
  const a = land(t, 68.12), b = land(t, 69.36); t1.at(1236, 226, { s: a.s, o: a.o }); t2.at(1424, 770, { s: b.s, o: b.o });
}, 67.7, T0 + LEN + 0.1);
sc.done();
