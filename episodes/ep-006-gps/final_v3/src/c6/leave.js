// p50: the dot leaves the Earth
const sc = GPS.open(PART, { date: "", active: 4, theme: "navy" }), G0 = sc.world(-1, B + 1), tL = W(53, "left"), tE = W(53, "the earth"); GPS.sky(G0, "space"); const s1 = V4.stars(G0, "lv-a", 420, [-100, -100, 2020, 1180]), MO = GPS.moon(G0, 100), G = V4.globe(G0, { r: 520, x: 520, y: 760, sea: "#3E7288", land: "#C6C694" }), tr = S("path", { fill: "none", stroke: "#8CC4EE", "stroke-width": 8, "stroke-dasharray": "3 20", "stroke-linecap": "round" }, G0), d = GPS.dot(G0);
sc.on((t) => {
  s1(t); const z = seg(t, tL - 0.5, B + 0.3, E.io2), R = mix(470, 170, z), cx = mix(620, 330, z), cy = mix(700, 820, z); G.look(-80 + 3 * (t - A), 30, R, cx, cy); const mx = 1500, my = 330, ms = mix(0.62, 1.15, z); MO.at(mx, my, { s: ms }); const u = seg(t, tL - 0.25, B + 0.45, E.io2), P0 = G.xy([-86, 40]).slice(0, 2), P1 = [mx - 40, my + 30], Q = [mix(P0[0], P1[0], 0.42), Math.min(P0[1], P1[1]) - 60], bz = (v) => [0, 1].map((i) => (1 - v) * (1 - v) * P0[i] + 2 * v * (1 - v) * Q[i] + v * v * P1[i]);
  let s = ""; const n = Math.max(1, Math.ceil(30 * u)); for (let i = 0; i <= n; i++) s += (i ? " L" : "M") + bz(u * i / n).map(f2).join(","); tr.setAttribute("d", s); V4.op(tr, u > 0.02 ? 0.9 : 0); const p = bz(u), l = land(t, A + 0.35); d.at(p[0], p[1], { s: mix(1.4, 1.0, u) * l.s, r: 40 * (1 - u), o: l.o, t: t }); tE;
}, -1, B + 1);
GPS.lit(sc, 4); // cut v3: the chapter's own icon stays lit
sc.done();
