// c5 "kao" (new times 13.5-22.7): the 1960s. Charles Kao at his bench: a light goes on, a piece of glass comes down into it, and the glass lights up.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 13.5, LEN = 9.2, sc = V4.scene("kao", LEN, { t0: T0, date: " ", active: 3, theme: "navy" }), st = sc.st, uid = st.ctx.id;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc); sc.date(14.85, "1960s");
const A = sc.world(T0, T0 + LEN + 0.1), W = S("g", null, A), AX = 632, TB = 716;
// ---------------- the room
rect(W, -200, -200, 2320, 1240, "#4B6879"); { let d = ""; for (let x = -150; x < 2150; x += 150) d += "M" + x + ",-200 V880"; S("path", { d, stroke: "#567587", "stroke-width": 5 }, W); }
V4.draw(W, [{ d: "M-200,880 H2120 V1014 H-200 Z", fill: "#3B5464" }, { d: "M-200,866 H2120 V886 H-200 Z", fill: "#6A8797", flat: true }, { d: "M-200,1008 H2120 V1400 H-200 Z", fill: "#4A3828" }, { d: "M-200,1008 H2120 V1024 H-200 Z", fill: "#6E5236", flat: true }]);
// a window with the night in it
V4.draw(W, [{ d: "M84,172 h300 v390 h-300 Z", fill: "#D9D2BC" }, { d: "M104,192 h260 v350 h-260 Z", fill: "#182B3C", flat: true }]); const ws = V4.stars(W, "ka-s", 20, [110, 198, 358, 440]); V4.draw(W, [{ circle: [184, 258, 28], fill: "#F1E6C4", flat: true }, { circle: [196, 251, 24], fill: "#182B3C", flat: true }, { d: "M104,494 C160,464 220,498 280,476 S350,476 364,470 V542 H104 Z", fill: "#24404F", flat: true }, { d: "M234,192 v350 M104,366 h260", stroke: "#D9D2BC", sw: 13, flat: true, cap: "butt" }]);
// a shelf with pieces of glass
const gl_ = "#A9C6C6", gE = "#D7E6E3"; V4.draw(W, [{ d: "M1390,392 H1850 V416 H1390 Z", fill: "#80603F" }, { d: "M1440,416 l0,52 l44,-52 Z M1800,416 l0,52 l-44,-52 Z", fill: "#664A30", flat: true }, { d: "M1414,300 h70 v92 h-70 Z", fill: gl_ }, { d: "M1424,310 v70", stroke: gE, sw: 7, flat: true }, { d: "M1496,336 h96 v56 h-96 Z", fill: "#93B3B6" }, { d: "M1506,346 h60", stroke: gE, sw: 6, flat: true },
  { d: "M1632,262 h30 v52 l38,66 a10,12 0 0 1 -9,12 h-88 a10,12 0 0 1 -9,-12 l38,-66 Z", fill: gl_ }, { d: "M1610,366 l14,-26 h46 l14,26 Z", fill: "#5E8E9A", flat: true }, { d: "M1626,258 h42 v10 h-42 Z", fill: gE, flat: true }, { d: "M1728,270 h96 v122 h-96 Z", fill: "#B2553D" }, { d: "M1728,270 h30 v122 h-30 Z M1790,270 h34 v122 h-34 Z", fill: "#D8C9A4", flat: true }, { d: "M1758,270 h32 v122 h-32 Z", fill: "#6A8797", flat: true }]);
// ---------------- the bench
V4.draw(W, [{ d: "M590,744 H2100 V1012 H590 Z", fill: "#6B4E35" }, { d: "M560," + TB + " H2120 V" + (TB + 34) + " H560 Z", fill: "#93704D" }, { d: "M560," + (TB + 4) + " H2120", stroke: "#AE8A62", sw: 5, flat: true }]); [640, 1090, 1540].forEach((x) => V4.draw(W, [{ d: "M" + x + ",790 h400 v84 h-400 Z M" + x + ",896 h400 v84 h-400 Z", fill: "#7E5E41" }, { d: "M" + (x + 172) + ",832 h56 M" + (x + 172) + ",938 h56", stroke: "#D3AE63", sw: 11, flat: true }]));
// the card at the far end, which catches the light
V4.draw(W, [{ d: "M1716,700 h84 v18 h-84 Z", fill: "#59646B" }, { d: "M1746,512 h24 v192 h-24 Z", fill: "#F4EFE2" }]);
// ---------------- the light, the glass
const bg = S("g", null, W), beam = [["#FFF3C4", 0.3, 15, 46], ["#FFFBEA", 0.75, 6, 15]].map(([c, o, a, b]) => { const p = S("path", { fill: c, opacity: o }, bg); p.__a = a; p.__b = b; return p; }), sp = V4.glow(W, "white", 130), spw = V4.glow(W, "warm", 210);
const X0 = 930, X1 = 1590, R = 45, rodG = S("g", null, W), stand = (x) => [{ d: "M" + (x - 46) + "," + (TB + 2) + " L" + (x - 30) + "," + (AX + 20) + " H" + (x + 30) + " L" + (x + 46) + "," + (TB + 2) + " Z", fill: "#59646B" }]; V4.draw(rodG, stand(1050).concat(stand(1470)));
const rod = "M" + X0 + "," + (AX - R) + " H" + X1 + " a15," + R + " 0 0 1 0," + 2 * R + " H" + X0 + " a15," + R + " 0 0 1 0," + -2 * R + " Z"; S("path", { d: rod, fill: paper("#8FB0B0"), filter: Kit.filter(st.svg, "lift") }, rodG); const lit = S("g", null, rodG), l1 = S("path", { d: rod, fill: "#C9FBF1" }, lit); S("path", { d: "M" + X0 + "," + AX + " H" + (X1 + 8), stroke: "#FFFFFF", "stroke-width": 22, opacity: 0.9 }, lit); S("path", { d: "M" + (X0 + 14) + "," + (AX - R * 0.62) + " H" + (X1 - 14), stroke: "#FFFFFF", "stroke-width": 8, opacity: 0.45, "stroke-linecap": "round" }, rodG); S("path", { d: rod, fill: "none", stroke: "#E3EFEB", "stroke-width": 4, opacity: 0.85 }, rodG); const halo = V4.glow(W, "teal", 420);
// ---------------- the lamp, and Kao with his hand on it
const lamp = S("g", null, W); V4.draw(lamp, [{ d: "M622,694 h36 v24 h-36 Z M736,694 h36 v24 h-36 Z", fill: "#4C575E" }, { d: V4.rr(604, 566, 186, 132, 14), fill: "#8794A0" }, { d: "M640,594 h84 M640,616 h84 M640,638 h84", stroke: "#4C575E", sw: 8, flat: true }, { d: "M788," + (AX - 42) + " h34 v84 h-34 Z", fill: "#59646B" }]); const sw_ = S("circle", { cx: 754, cy: 672, r: 11, fill: C.red }, lamp), lg = V4.glow(W, "white", 120);
const MH = 860, man = V4.pic(W, "lab-man", { h: MH, ax: 0.42, ay: 1 }), mx = 700 - 0.58 * man.w, UI = sc.world(T0, T0 + LEN + 0.1), nm = V4.tag(UI, "Charles Kao", { size: 92, sub: "ENGINEER" }), cam = V4.cam([[W, 1]]);
sc.on((t) => {
  const u = seg(t, T0, T0 + LEN, E.lin); cam({ x: mix(930, 990, u), y: mix(560, 566, u), s: mix(1.03, 1.1, u) }); ws(t);
  const pr = win(t, 19.0, 19.5, 0.16, 0.2), on = t > 19.24 ? 1 : 0; man.at(mx, 1040, { r: 0.35 * Math.sin(t * 1.25) + 0.9 * pr }); sw_.setAttribute("fill", on ? "#4FD6C2" : C.red);
  // light: a beam runs to the card; glass: the rod comes down into it
  const go = seg(t, 19.24, 19.5, E.lin), xe = mix(822, 1748, go), dn = seg(t, 19.72, 20.1, E.in2), bo = t > 20.1 ? 7 * Math.exp(-(t - 20.1) * 9) * Math.cos((t - 20.1) * 26) : 0, gk = seg(t, 20.08, 20.34); rodG.setAttribute("transform", "translate(0," + f2(-560 * (1 - dn) - Math.abs(bo)) + ")"); V4.op(rodG, t > 19.7 ? 1 : 0);
  beam.forEach((p) => p.setAttribute("d", go > 0 ? "M822," + (AX - p.__a) + " L" + f2(xe) + "," + f2(AX - mix(p.__a, p.__b, go)) + " V" + f2(AX + mix(p.__a, p.__b, go)) + " L822," + (AX + p.__a) + " Z" : "M0,0"));
  lg.at(822, AX, on * (0.86 + 0.08 * Math.sin(t * 9)), 1); sp.at(1750, AX, go >= 1 ? 0.95 : 0, mix(1, 0.72, gk)); spw.at(1750, AX, go >= 1 ? 0.7 : 0, 1); V4.op(lit, gk); l1.setAttribute("opacity", f2(0.55 + 0.1 * Math.sin(t * 5))); halo.at((X0 + X1) / 2, AX, 0.42 * gk, 1);
  const l = land(t, 16.86); nm.at(1004, 270, { s: l.s, o: l.o * (1 - seg(t, 19.3, 19.6)) });
}, T0, T0 + LEN + 0.1);
sc.done();
