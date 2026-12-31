// p0: a yard by the river at Babylon, about 2,600 years ago: somebody takes a piece of wet clay that fits in one hand and presses the world into it
const sc = COLD.open(PART, {}), st = sc.st, T1 = W(0, "wet clay") - 0.55, FL = W(0, "one hand"), PR = W(0, "pressed"), Z = B + 1, G1 = sc.world(-1, T1 + 0.5), G2 = sc.world(T1, Z), pp = (c) => M.paper(G1, c), lf = M.lift(G1);
sc.date(A + 0.35, "ABOUT 2,600 YEARS AGO");
// ---- the yard
sc.theme(T1, "navy", 0.2);
const far0 = S("g", null, G1), far = S("g", null, far0), mid = S("g", null, G1), near = S("g", null, G1); GPS.sky(far, "dawn"); const sun = GPS.sun(far, 62), city = S("g", { transform: "translate(-300,0)" }, far), D = (g, d, c, f) => S("path", { d, fill: M.paper(g, c), filter: f === false ? null : M.lift(g) }, g);
{ // the city on the other bank: the stepped tower, the walls, the blue gate
  let y = 612; [[380, 74], [318, 58], [258, 50], [202, 44], [150, 40], [104, 38]].forEach(([w, h], i) => { D(city, `M${1180 - w / 2},${y} V${y - h} H${1180 + w / 2} V${y} Z`, ["#C79B62", "#BC8F57", "#C79B62", "#BC8F57", "#C79B62", "#3F7FA8"][i]); y -= h; });
  D(city, "M1150,612 V330 L1180,316 L1210,330 V612 Z", "#D9B27A"); let d = "", x; for (x = 9; x < 16; x++) d += `M1152,${330 + (x - 9) * 40} H1208 `; S("path", { d, stroke: "#A97C45", "stroke-width": 4, opacity: 0.7 }, city);
  const wall = (x0, x1, top, c) => { let s = `M${x0},690 V${top}`; for (let q = x0; q < x1 - 1; q += 44) s += ` H${q + 26} V${top + 18} H${q + 44} V${top}`; D(city, s + ` H${x1} V690 Z`, c); }; wall(420, 1010, 566, "#D3A76C"); wall(1330, 2330, 566, "#D3A76C"); [500, 640, 800, 960, 1370, 1530, 1690, 1850, 2010, 2170].forEach((x) => wall(x - 44, x + 44, 520, "#C2945A"));
  D(city, "M1052,690 V478 H1112 V516 H1248 V478 H1308 V690 Z", "#2F6FA3"); D(city, "M1130,690 V584 Q1180,532 1230,584 V690 Z", "#1D3448", false); [[1060, 500], [1256, 500]].forEach(([x, y0]) => { let s = ""; for (let q = 0; q < 5; q++) s += `M${x},${y0 + q * 36} h44 `; S("path", { d: s, stroke: "#F2C14E", "stroke-width": 7 }, city); });
}
D(far, "M-500,676 C-200,640 200,668 520,672 S1500,700 2420,664 V760 H-500 Z", "#B8B06A"); const river = V4.sea(mid, { x0: -200, x1: 2150, y: 716, rows: 4, step: 34, wl: 240, amp: 6, colors: ["#7FB2C4", "#6BA3B8", "#5B95AC", "#4F88A0"], to: 900 });
const boat = S("g", null, mid); V4.draw(boat, [{ d: "M-120,-20 Q0,44 120,-20 Q134,-52 146,-60 L132,-4 Q0,74 -132,-4 L-146,-60 Q-134,-52 -120,-20 Z", fill: "#A97B3F" }, { d: "M-96,-10 Q0,34 96,-10", stroke: "#7C5526", sw: 5, flat: true }]);
D(near, "M-500,846 C-100,806 420,822 900,846 S1700,842 2420,806 V1700 H-500 Z", "#D9B67C"); D(near, "M-500,936 C0,912 700,962 1200,938 S2000,934 2420,950 V1700 H-500 Z", "#CFA76A"); const P1 = V4.pic(near, "palm", { h: 760, ax: 0.5, ay: 1, shadow: true }), P2 = V4.pic(near, "palm", { h: 560, ax: 0.5, ay: 1, flip: true, shadow: true }), man = M.who(near, "scribe", { h: 430, w: 380, ax: 0.5, ay: 1, shadow: true });
const bask = S("g", null, near); V4.draw(bask, [{ d: "M-86,0 L-104,-92 H104 L86,0 Z", fill: "#B98A4B" }, { d: "M-100,-70 H100 M-96,-46 H96 M-91,-22 H91", stroke: "#8E6430", sw: 5, flat: true }, { d: "M-92,-92 Q-70,-140 -20,-128 Q20,-158 56,-124 Q92,-122 94,-92 Z", fill: "#B78356" }]);
// ---- the land between two rivers, no borders
const card = S("g", null, G1), cw = 500, ch = 470; S("rect", { x: -cw / 2 - 14, y: -ch / 2 - 14, width: cw + 28, height: ch + 28, rx: 8, fill: M.paper(card, "#FBF6EA"), filter: M.lift(card) }, card); const cid = M.uid(card); S("rect", { x: -cw / 2, y: -ch / 2, width: cw, height: ch, rx: 4 }, S("clipPath", { id: cid }, M.defs(card))); const cc = S("g", { "clip-path": `url(#${cid})` }, card), fm = M.flat(cc, { s: 1300, lon0: 44.5, half: 14, lat0: 22, lat1: 43, res: "50m", sea: "#9CC2CE", land: "#E7D3A4" }), my = -fm.P(44.5, 33.6)[1]; fm.at(0, my);
const riv = (a) => S("path", { d: V4.path(a.map((p) => fm.P(p[0], p[1]))).d, fill: "none", stroke: "#4F93B5", "stroke-width": 8, "stroke-linecap": "round" }, fm.top); riv([[38.7, 38.8], [38.2, 37.4], [38, 36.6], [38.6, 35.9], [40, 35.3], [41, 34.4], [42.8, 33.6], [43.9, 33], [44.4, 32.4], [45, 31.8], [46, 31.1], [47.3, 30.9], [48.5, 29.95]]); riv([[40.2, 37.9], [41.8, 37.2], [42.9, 36.6], [43.3, 36], [43.6, 34.9], [44.3, 33.6], [44.9, 32.8], [46, 32.4], [46.8, 31.8], [47.4, 31]]);
const pin = fm.P(44.42, 32.54), dot = S("circle", { cx: pin[0], cy: pin[1], r: 13, fill: C.red, stroke: "#FFF9EC", "stroke-width": 5 }, fm.top), lab = V4.tag(card, "IRAQ TODAY", { size: 40 }); lab.at(0, ch / 2 + 20, { s: 1, o: 1 });
// ---- close: the hand, the clay, the reed
M.table(G2, { color: "#6B4F37" }); const mat = S("g", null, G2); S("path", { d: "M180,150 H1740 L1790,1140 H130 Z", fill: M.paper(G2, "#C9AE74"), filter: M.lift(G2) }, mat); { let d = "", y; for (y = 190; y < 1140; y += 34) d += `M150,${y} H1772 `; S("path", { d, stroke: "#A98C50", "stroke-width": 5, opacity: 0.45 }, mat); }
const hand = M.who(G2, "hand-clay", { h: 1750, ax: 0.55, ay: 0.42 }), lump = S("path", { filter: M.lift(G2), fill: M.paper(G2, "#B98A5C") }, G2), tab = M.clay(S("g", null, G2), { text: true, seed: "small" }), rd = S("g", null, G2), rh = M.who(rd, "hand-reed", { h: 800, w: 730, ax: 0.004, ay: 0.003 });
const L0 = [[-250, -20], [-190, -120], [-60, -150], [70, -132], [190, -110], [248, -10], [214, 96], [80, 134], [-70, 140], [-204, 100]], L1 = [[-262, -110], [-160, -186], [0, -192], [160, -188], [264, -106], [270, 60], [240, 176], [80, 186], [-90, 186], [-250, 150]];
sc.on((t) => {
  const z = 1 + 0.1 * seg(t, A, T1 + 0.5, E.sine); [[far0, 0.4], [mid, 0.75], [near, 1.25]].forEach(([g, k]) => { const s = 1 + (z - 1) * k; g.setAttribute("transform", `translate(${f2(960 * (1 - s))},${f2(760 * (1 - s))}) scale(${s.toFixed(4)})`); });
  sun.at(330, 330 - 26 * (t - A) / 4, { t }); river.paint(t); boat.setAttribute("transform", `translate(${f2(1130 + 30 * (t - A))},${f2(752 + 5 * Math.sin(t * 1.3))}) rotate(${f2(1.6 * Math.sin(t * 1.1))}) scale(0.62)`);
  P1.at(196, 962, { r: 1.6 * Math.sin(t * 0.9) }); P2.at(1804, 930, { r: 1.9 * Math.sin(t * 1.05 + 1) }); man.at(620, 1010, { s: 1 }); bask.setAttribute("transform", "translate(1010,1016)");
  const u = seg(t, W(0, "now iraq") - 0.35, W(0, "now iraq") + 0.35, E.out3); xf(card, mix(2300, 1520, u), 420, { r: mix(9, 2.2, u), o: u > 0 ? 1 : 0 }); dot.setAttribute("r", f2(13 + 3 * Math.sin(t * 5)));
}, -1, T1 + 0.5);
function xf(g, x, y, q) { V4.xf(g, x, y, q); }
sc.on((t) => {
  const inn = seg(t, T1, T1 + 0.75, E.out3), fl = seg(t, FL - 0.75, FL + 0.25, E.io2), k = seg(t, PR - 0.45, PR + 0.15, E.io2), press = t > PR ? Math.max(0, Math.sin((t - PR) * 7.5)) * (t < B - 0.7 ? 1 : 0) : 0;
  hand.at(905, mix(1700, 575, inn)); const p = L0.map((a, i) => [mix(a[0], L1[i][0], fl) + (1 - fl) * 7 * Math.sin(t * 6 + i * 1.7), mix(a[1], L1[i][1], fl) + (1 - fl) * 7 * Math.cos(t * 5.2 + i)]); lump.setAttribute("d", M.soft(p)); lump.setAttribute("transform", `translate(900,${f2(mix(1420, 560, inn))})`); V4.op(lump, fl < 1 ? 1 : 0);
  tab.at(900, 560, { s: 0.435, o: fl >= 1 ? 1 : 0 }); if (fl >= 1) { tab.cunei(0).river(seg(t, PR + 0.1, PR + 0.9)).box(0).name(0).sea(seg(t, PR + 0.95, B - 0.2) * 0.74, t).towns(0); for (let i = 0; i < 5; i++) tab.tri(i, { line: 0 }); }
  const an = seg(t, PR + 0.95, B - 0.2) * 1.25 * 360 - 90, r2 = M.RIN * 0.435, tip = t < PR + 0.95 ? [900 - 9, mix(560 - 80, 560 + 74, seg(t, PR + 0.1, PR + 0.9))] : [900 + r2 * Math.cos(an * M.D2), 560 + r2 * Math.sin(an * M.D2)];
  V4.xf(rd, mix(1900, tip[0], k), mix(60, tip[1], k) - 26 * press * 0.35, { o: 1 }); rh.at(0, 0, {});
}, T1, Z);
sc.done();
