// p24, p25: seventy stations and almost a third of the Earth; then the side with nothing but water
const sc = GPS.open(PART, { date: "1945", theme: "navy" }), G0 = sc.world(-1, B + 1), t7 = W(25, "about seventy"), tSt = W(25, "stations"), tCo = W(25, "covered"), t3 = W(25, "a third"), tN = W(25, "at night"), tL = W(26, "on land"), tM = W(26, "most of"), tW = W(26, "is water"); GPS.sky(G0, "space"); const s1 = V4.stars(G0, "cv-a", 260, [0, 0, 1920, 1080]), R = 430, G = V4.globe(G0, { r: R, x: 960, y: 575, sea: "#2F566C", land: "#A9AE86", res: "50m", shade: 0.12 }), cov = S("path", { fill: "#F6E3A0", opacity: 0.42, "fill-rule": "nonzero" }, G.on), pts = GPS.LORAN.map(() => S("circle", { r: 9, fill: "#F9C74A", stroke: "#FFFDF4", "stroke-width": 3 }, G.on)), CI = GPS.LORAN.map((q) => d3.geoCircle().center(q).radius(13)());
const a7 = V4.tag(G0, "70 stations", { size: 66 }), a3 = V4.tag(G0, "almost 1/3", { size: 72, color: C.red });
sc.date(tM, "");
sc.on((t) => {
  s1(t); const lon = track(t, [[A, -36], [tN + 0.6, -62, E.sine], [tW + 0.5, -128, E.io2], [B + 0.6, -134]]), lat = track(t, [[A, 34], [tN + 0.4, 30, E.sine], [tW + 0.5, -34, E.io2], [B + 0.6, -35]]); G.look(lon, lat, R, 960, 575);
  const c = seg(t, tCo - 0.1, t3 + 0.3, E.io2); cov.setAttribute("d", c > 0.01 ? CI.map((q, i) => { const k = clamp(c * 1.5 - (i % 9) / 18, 0, 1); return k > 0.02 ? G.path(k > 0.99 ? q : d3.geoCircle().center(GPS.LORAN[i]).radius(13 * k)()) || "" : ""; }).join(" ") || "M0,0" : "M0,0");
  const order = 1.25 / pts.length; pts.forEach((p, i) => { const q = G.xy(GPS.LORAN[i]), u = seg(t, t7 - 0.1 + ((i * 29) % 72) * order, t7 + 0.08 + ((i * 29) % 72) * order, E.out3); p.setAttribute("cx", f2(q[0])); p.setAttribute("cy", f2(q[1])); p.setAttribute("r", f2(9 * u + 2.5 * Math.sin(t * 5 + i) * (t > tL - 0.2 && t < tM ? 1 : 0))); V4.op(p, q[2] && u > 0.02 ? 1 : 0); });
  const l = land(t, t7 + 0.05), m = land(t, t3 - 0.15), out = 1 - seg(t, tM - 0.4, tM - 0.1); a7.at(300, 470, { s: l.s, o: l.o * out }); a3.at(1628, 470, { s: m.s, o: m.o * out });
}, -1, B + 1);
sc.done();
