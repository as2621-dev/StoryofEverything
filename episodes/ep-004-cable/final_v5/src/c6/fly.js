// c6 "fly" (paragraph 49, new times 12.42-17.95): a Starlink satellite comes round the Earth, just above it; then closer, to scale: 300 miles up.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 12.42, LEN = 5.53, sc = V4.scene("fly", LEN, { t0: T0, date: "", active: 4, theme: "navy" }), st = sc.st, D2 = Math.PI / 180, paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc);
// one unit in this world is one mile; the Earth's middle is at 0, 0
const A = sc.world(T0, T0 + LEN + 0.1), R = 3960, LO = 300, S0 = 330 / R; rect(A, -20, -20, 1960, 1120, "#102436"); const s1 = V4.stars(A, "fy-a", 380, [0, 0, 1920, 1080]), s2 = SPACE.bigStars(A, "fy-b", 22, [40, 60, 1880, 900]);
const Z = S("g", null, A), LB = SPACE.limb(st, Z, { x: 0, y: 0, r: R, land: [[-64, -5.2], [1.4, 64]] }), G = V4.globe(A, { r: 330, x: 960, y: 640, sea: "#3E7288", land: "#B9BE8E", lon: -60, lat: 36 }), U = S("g", null, A);
const ring = S("circle", { cx: 960, fill: "none", stroke: "#F4EFE2", "stroke-width": 4, "stroke-dasharray": "2 18", "stroke-linecap": "round", opacity: 0.5 }, U), glow = V4.glow(U, "teal", 150), sw = V4.pic(U, "starlink", { w: 215, ax: 0.5, ay: 0.92 });
const dim = S("path", { stroke: "#F4EFE2", "stroke-width": 6, "stroke-linecap": "round", fill: "none" }, U), tS = V4.tag(U, "Starlink", { size: 92 }), t3 = V4.tag(U, "300 miles", { size: 104, color: C.red });
sc.on((t) => {
  s1(t); s2(t); const z = seg(t, 14.15, 15.4, E.io2), s = Math.exp(mix(Math.log(S0), 0, z)), ty = mix(310, 806, z), cy = ty + R * s;
  Z.setAttribute("transform", "translate(960," + f2(cy) + ") scale(" + s.toFixed(6) + ") rotate(" + (-1.15 * (t - 13.9)).toFixed(3) + ")"); const gz = seg(z, 0.06, 0.34, E.lin); if (gz < 1) G.look(-52 - 7 * (t - T0), 34, R * s, 960, cy); V4.op(G.g, 1 - gz); V4.op(LB.g, z > 0.005 ? 1 : 0);
  // the satellite on its way, close over the ground
  const a = track(t, [[T0, -128], [14.8, 0, E.out2]]), h = (R + LO) * s, p = [960 + h * Math.sin(a * D2), cy - h * Math.cos(a * D2)], k = mix(0.5, 1, seg(z, 0.2, 1)); ring.setAttribute("cy", f2(cy)); ring.setAttribute("r", f2(h)); sw.at(p[0], p[1], { s: k, r: a }); glow.at(p[0], p[1], 0.4, k);
  const l = land(t, 13.42); tS.at(p[0] + mix(-350, -372, z), p[1] + mix(-40, -96, z), { s: l.s, o: l.o });
  // how high
  const d = seg(t, 15.45, 15.9, E.out2), gy = ty, hy = ty - LO; dim.setAttribute("d", "M934," + f2(gy - 8) + " h52 M960," + f2(gy - 8) + " V" + f2(mix(gy - 8, hy + 62, d)) + (d >= 1 ? " m-26,0 h52" : "")); V4.op(dim, d > 0 ? 1 : 0); const m = land(t, 15.74); t3.at(960, gy + 118, { s: m.s, o: m.o });
}, T0, T0 + LEN + 0.1);
sc.done();
