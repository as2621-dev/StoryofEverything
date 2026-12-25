// c5 "up" (paragraph 43, chapter 122.15-129.58): the island is dark and cut off; the dish on one roof sends a message up, and the camera follows it into the sky.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 122.15, LEN = 7.43, sc = V4.scene("up", LEN, { t0: T0, date: "2022", active: 3, theme: "navy" }), st = sc.st, tl = sc.tl, top = sc.top, uid = st.ctx.id, paper = (c) => Kit.paperFill(st.svg, c);
V4.wipe(sc);
const A = sc.world(T0, T0 + LEN + 0.1), W = S("g", null, A), BG = S("g", null, W), town = TOWN(st, BG, {}); town.G.setAttribute("transform", "translate(192,38) scale(0.8)");
// the high sky: three darker sheets of paper with torn edges, and the stars
[["#152535", -700, 0.5], ["#10202F", -1330, 1.7], ["#0C1A27", -2050, 2.6]].forEach(([c, y, k]) => { let d = "M-300," + y; for (let x = -300; x <= 2300; x += 50) d += " L" + x + "," + f2(y + 26 * Math.sin(x / 260 + k * 2) + 9 * Math.sin(x / 71 + k)); S("path", { d: d + " V-3600 H-300 Z", fill: paper(c) }, W); });
const s1 = V4.stars(W, "up-a", 420, [-200, -3000, 2200, 260]), big = []; { const r = Kit.rng("up-b"); for (let i = 0; i < 26; i++) { const g = S("g", null, W), k = 5 + 9 * r(); S("path", { d: "M0," + f2(-k) + " L" + f2(k * 0.2) + "," + f2(-k * 0.2) + " L" + f2(k) + ",0 L" + f2(k * 0.2) + "," + f2(k * 0.2) + " L0," + f2(k) + " L" + f2(-k * 0.2) + "," + f2(k * 0.2) + " L" + f2(-k) + ",0 L" + f2(-k * 0.2) + "," + f2(-k * 0.2) + " Z", fill: "#EAF2F2" }, g); big.push([g, -60 + 2100 * r(), -2920 + 2900 * r(), r() * 6]); } }
// the roof in front, and its dish
const RW = 2150, RH = 1210, rx = -115, ry = 1196 - RH, roof = V4.pic(W, "roof-dish", { w: RW, ax: 0, ay: 0 }); roof.at(rx, ry); roof.im.setAttribute("filter", FX.tint(st, "up-n" + uid, [0.34, 0, 0, 0, 0.02, 0.02, 0.36, 0, 0, 0.045, 0, 0.05, 0.42, 0, 0.09, 0, 0, 0, 1, 0]));
const u = (x, y) => [rx + x * RW, ry + y * RH], cp = S("clipPath", { id: "up-c" + uid }, st.ctx.defs); S("path", { d: "M" + [[0.545, 0.42], [0.68, 0.42], [0.68, 0.5], [0.64, 0.545], [0.6235, 0.55], [0.6235, 0.6375], [0.6315, 0.6375], [0.635, 0.6825], [0.6035, 0.6825], [0.6035, 0.6375], [0.6137, 0.6375], [0.6137, 0.556], [0.604, 0.56], [0.545, 0.549]].map((q) => u(...q).map(f2).join(",")).join(" L") + " Z" }, cp);
const lit = S("g", { "clip-path": "url(#up-c" + uid + ")" }, W), r2 = V4.pic(lit, "roof-dish", { w: RW, ax: 0, ay: 0 }); r2.at(rx, ry); r2.im.setAttribute("filter", FX.tint(st, "up-l" + uid, [0.72, 0, 0, 0, 0, 0, 0.92, 0, 0, 0.05, 0, 0, 0.9, 0, 0.06, 0, 0, 0, 1, 0])); S("rect", { x: -400, y: ry + RH - 4, width: 2800, height: 500, fill: "#101C27" }, W);
const D = u(0.618, 0.49), gl = V4.glow(W, "teal", 230), rg = V4.rings(W, "#8FF0DE", 3);
// the message: a point of light with a tail; the small light that crosses the sky takes it
const UP = [D[0] - 40, D[1] - 96], MEET = [1128, -2560], TL = V4.path(V4.curve([UP, [UP[0] - 6, UP[1] - 500], [UP[0] - 22, UP[1] - 1300], [UP[0] - 30, UP[1] - 2200], MEET], 24)), tail = [[22, 0.16], [11, 0.42], [4.5, 1]].map(([w, o]) => S("path", { fill: "none", stroke: "#8FF0DE", "stroke-width": w, "stroke-linecap": "round", opacity: o }, W)), dg = V4.glow(W, "teal", 130), dot = S("circle", { r: 14, fill: "#E9FFFB" }, W), sat = S("g", null, W), sg = V4.glow(sat, "white", 74), sT = V4.glow(sat, "teal", 130); S("circle", { r: 7, fill: "#FFFFFF" }, sat);
const cam = V4.cam([[W, 1]]), TM = 127.6;
sc.on((t) => {
  const v = seg(t, 126.28, TM, E.io2), q = TL.at(v), tilt = seg(t, 126.22, 127.75, E.io2), push = seg(t, T0, 126.2, E.sine); cam({ x: mix(mix(960, 1010, push), 1010, tilt), y: mix(mix(556, 540, push), MEET[1] + 170, tilt), s: mix(mix(1.02, 1.09, push), 1, tilt) }); s1(t); big.forEach(([g, x, y, a]) => V4.xf(g, x, y, { s: 0.85 + 0.25 * Math.sin(t * 1.3 + a), o: 0.75 + 0.25 * Math.sin(t * 1.7 + a * 2) }));
  town.paint(t, { win: 0.4, sig: () => 0, a: 0, b: 0, fl: 0 });
  const k = seg(t, 124.05, 124.45), p = 0.5 + 0.5 * Math.sin(t * 6); V4.op(lit, 0.15 + 0.85 * k); gl.at(D[0], D[1], k * (0.62 + 0.2 * p), 1); rg(t, 124.25, D[0], D[1], 210);
  const f = seg(t, 125.15, 125.6, E.out2), hov = 7 * Math.sin((t - 125.6) * 5) * (1 - seg(t, 126.1, 126.3)), x = v > 0 ? q[0] : mix(D[0], UP[0], f), y = v > 0 ? q[1] : mix(D[1], UP[1], f) + hov, on = seg(t, 125.12, 125.3) * (1 - seg(t, TM - 0.06, TM + 0.1)); V4.xf(dot, x, y, { s: mix(0.4, 1, f), o: on }); dg.at(x, y, on * 0.95, 1);
  const a = Math.max(0, v - 0.2 * Math.sin(Math.PI * clamp(v, 0, 1)) - 0.004); tail.forEach((e) => e.setAttribute("d", v > 0.004 && v < 0.999 ? TL.part(TL.L * a, TL.L * v) : "M-9999,0"));
  const sx = MEET[0] + (t - TM) * 118, sy = MEET[1] + 0.00018 * (sx - MEET[0]) * (sx - MEET[0]); V4.xf(sat, sx, sy, { o: seg(t, 126.4, 126.8) }); const hit = t < TM ? 0 : 1 - seg(t, TM, TM + 0.7); sg.at(0, 0, 0.85 + 0.15 * hit, 1 + 0.7 * hit); sT.at(0, 0, t < TM ? 0 : 0.55 + 0.45 * hit, 1 + 0.5 * hit);
}, T0, T0 + LEN + 0.1);
sc.done();
