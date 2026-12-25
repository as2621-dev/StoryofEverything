// c6 "plug" (paragraph 50, new times 46.75-52.5): the message arrives at the ground station, runs down the lead, and the plug goes into a glass cable. Ends there, calmly.
// The cable is the shared coaxial drawing.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 46.75, LEN = 5.75, sc = V4.scene("plug", LEN, { t0: T0, date: "", active: 4 }), st = sc.st, paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc);
const A = sc.world(T0, T0 + LEN + 0.1), W = S("g", null, A), GY = 660, PW = 2150, PH = 1210, CY = 872, K = 0.42;
rect(W, -900, -900, 4600, 1700, "#E2E6DC"); SPACE.sheets(st, W, [["#C6D9D8", 230, 0.7], ["#A9C8CF", -20, 2.1], ["#8DB4C1", -300, 3.4]], { x0: -900, x1: 3700, top: -1000 }); const clo = V4.clouds(W, [[2, 300, 60, 420, 6], [1, 1250, -60, 480, 7], [3, 2350, 120, 430, 6]]);
V4.draw(W, [{ d: "M1640,700 C1830,540 1990,428 2170,418 S2560,540 2780,700 Z", fill: "#C3CFA9" }, { d: "M1700,700 C1880,600 2010,520 2130,512 S2480,600 2700,700 Z", fill: "#A9BB8C" }]);
V4.hillEnd(V4.strip(W, "ground-station", { w: PW, x: 0, y: GY - 0.94 * PH, tiles: [-1, 0] }).g.lastChild, 1, { w: 0.17, g: 0.936, t: 0.62 });
[[2090, 585, 74, "#7E9460"], [2210, 600, 88, "#6F8655"], [2140, 632, 96, "#61774A"], [2040, 640, 62, "#6F8655"], [2270, 640, 60, "#7E9460"]].forEach(([x, y, r, c]) => V4.draw(W, [{ d: "M" + (x - r) + "," + y + " a" + r * 0.6 + "," + r * 0.6 + " 0 0 1 " + r * 0.7 + "," + -r * 0.7 + " a" + r * 0.7 + "," + r * 0.7 + " 0 0 1 " + r * 1.1 + "," + r * 0.1 + " a" + r * 0.5 + "," + r * 0.5 + " 0 0 1 " + r * 0.4 + "," + r * 0.6 + " Z", fill: c }]));
// the ground, cut open
[["#8A5E3E", 0, 0], [C.soil[1], 58, 1.2], [C.soil[2] || "#4E3626", 250, 2.4], ["#35261B", 430, 3.1]].forEach(([c, y, k]) => { let d = "M-900," + (GY + y); for (let x = -900; x <= 3700; x += 50) d += " L" + x + "," + f2(GY + y - 3 + (y ? 11 * Math.sin(x / 210 + k) + 5 * Math.sin(x / 63 + k) : 0)); S("path", { d: d + " V2000 H-900 Z", fill: paper(c) }, W); });
{ const r = Kit.rng("pl-st"); for (let i = 0; i < 90; i++) { const x = -800 + 6200 * r(), y = GY + 76 + 520 * r(), w = 10 + 20 * r(); if (Math.abs(y - CY) < 96) continue; S("ellipse", { cx: f2(x), cy: f2(y), rx: f2(w), ry: f2(w * 0.62), fill: ["#9B7B5B", "#B79A78", "#6E5440"][i % 3], opacity: 0.55, transform: "rotate(" + f2(r() * 40 - 20) + " " + f2(x) + " " + f2(y) + ")" }, W); } }
// ---------------------------------------------------------------- the cable, opened at its end, and light running away along it
const XA = 2100, XB = 3400, c1 = CableCutaway(st, { parent: S("g", { transform: "translate(" + XA + "," + CY + ") scale(-1,1)" }, W), variant: "today", x: 0, y: 0, scale: K, steps: { armour: 130, coat: 570, copper: 650, glass: 800 }, x0: -(XB - XA) / K });
const arm = V4.flow(W, V4.path([[1700, CY], [3400, CY]]), { color: "#8FF0DE", r: 6, dash: 24, gap: 92, halo: 0.55 });
// the lead from the station and its plug
const FD = [["#2A343B", 30], ["#5B6B75", 20], ["#8896A0", 5]].map(([c, w]) => S("path", { fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, W)), box = S("g", null, W); V4.draw(box, [{ d: "M1526,476 h66 v54 h-66 Z", fill: "#8E9BA1" }, { d: "M1534,484 h50 v14 h-50 Z", fill: "#6F7D84", flat: true }]);
const plug = S("g", null, W); V4.draw(plug, [{ d: "M-176,-17 L-104,-34 V34 L-176,17 Z", fill: "#2F3B43" }, { d: "M-108,-50 H8 a12,12 0 0 1 12,12 V38 a12,12 0 0 1 -12,12 H-108 Z", fill: "#46555F" }, { d: "M-92,-30 H-62 V30 H-92 Z M-48,-30 H-18 V30 H-48 Z", fill: "#5D6E79", flat: true }, { d: "M20,-33 H64 V33 H20 Z", fill: "#D5D9DA" }, { d: "M20,-33 H64 V-20 H20 Z", fill: "#F3F4F2", flat: true }]);
const g0 = V4.glow(W, "teal", 120), g1 = V4.glow(W, "teal", 130), dg = V4.glow(W, "teal", 90), dot = S("circle", { r: 10, fill: "#E9FFFB" }, W), rg = V4.rings(W, "#1C8577", 3), rg2 = V4.rings(W, "#C9FFF5", 3), wh = V4.glow(W, "white", 170), tG = V4.tag(W, "Glass cable", { size: 58, color: "#0E6B60" });
const cam = V4.cam([[W, 1]]), dm = [0.435 * PW, GY - 0.94 * PH + 0.745 * PH], CL = 48.8;
sc.on((t) => {
  const s = track(t, [[T0, 0], [47.72, Math.log(1.02), E.lin], [48.55, Math.log(1.92), E.io2], [T0 + LEN, Math.log(1.98), E.out2]]); cam({ x: track(t, [[T0, 1180], [47.72, 1200, E.lin], [48.55, 1790, E.io2], [T0 + LEN, 1866, E.out2]]), y: track(t, [[T0, 378], [47.72, 384, E.lin], [48.55, 806, E.io2], [T0 + LEN, 806]]), s: Math.exp(s) }); clo(t);
  // the message arrives at the station and runs down the lead to the plug
  const px = mix(1570, XA - K * 650 - 62, seg(t, 48.48, CL, E.in2)), kick = 1 + 0.12 * Math.max(0, 1 - Math.abs(t - CL - 0.04) / 0.1); V4.xf(plug, px, CY, { s: kick }); const F = V4.path(V4.curve([[1559, 520], [1559, 640], [1548, 740], [mix(1470, 1512, seg(t, 48.48, CL)), CY - 26], [px - 172, CY]], 12)); FD.forEach((e) => e.setAttribute("d", F.d));
  const lit = seg(t, 46.95, 47.15); g0.at(dm[0], dm[1], 0.8 * lit, 1); rg(t, 47.05, dm[0], dm[1], 180); const u = seg(t, 47.3, 47.8, E.io2), v = seg(t, 47.78, 48.55, E.io2), q = v > 0 ? F.at(v * 0.98) : mix(dm, [1559, 500], u), on = t > 47.25 && t < CL ? 1 : 0; dg.at(q[0], q[1], on, 1); V4.xf(dot, q[0], q[1], { o: on }); wh.at(px + 60, CY, win(t, CL - 0.02, CL + 0.5, 0.05, 0.42), 1); rg2(t, CL, px + 60, CY, 170);
  // light in the glass
  const gl = seg(t, CL + 0.02, CL + 0.3), reach = CL + 0.1, L = c1.layers.glass; L.halo.setAttribute("opacity", f2(0.6 * gl)); L.lights.setAttribute("opacity", f2(gl)); L.lights.setAttribute("transform", "translate(" + f2(150 - (t * 420) % 150) + ",0)");
  const b = 1700 + Math.max(0, t - reach) * 760; arm.paint(t * 420, XA - K * 560 - 1700, Math.min(b, 3390) - 1700, t > reach ? 0.9 : 0); g1.at(b, CY, t > reach && b < 3300 ? 0.9 : 0, 1); const a = land(t, 49.46); tG.at(XA - K * 420, CY - 122, { s: a.s, o: a.o });
}, T0, T0 + LEN + 0.1);
sc.done();
