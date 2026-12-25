// p16: one minute wrong on the clock is seventeen miles on the map
const sc = GPS.open(PART, { date: "" }), st = sc.st, G0 = sc.world(-1, B + 1), D2 = Math.PI / 180, t1 = W(17, "one minute"), tw = W(17, "wrong"), t17 = W(17, "seventeen miles"); S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: Kit.paperFill(st.svg, "#E7DEC8") }, G0);
const F = GPS.frame(G0, 900, 660), SCL = 34000, mp = V4.map(F.in, { center: [-5.05, 49.82], scale: SCL, r: [1000, 800], k: 26, res: "channel", edge: 5 }), MI = SCL / 3959 / Math.cos(49.8 * D2), X0 = -10, Y0 = 60, X1 = X0 - 17 * MI, ship = V4.pic(F.in, "ship3", { w: 190, ax: 0.5, ay: 0.95 }), cr = GPS.cross(F.in, 24), d = GPS.dot(F.in), dm = GPS.dim(F.in, { w: 8, tick: 20 }), tM = V4.tag(F.in, "17 miles", { size: 78, color: C.red });
const ck = GPS.clock(G0, 270), sec = S("path", { fill: C.red, opacity: 0.85 }, ck.g), tg = V4.tag(G0, "1 minute", { size: 66, color: C.red }); ck.g.insertBefore(sec, ck.hh);
sc.on((t) => {
  const s = seg(t, t1 + 0.25, tw + 0.1, E.io2), m = 900 + s; ck.at(480, 560, { s: 1 }).set(m); sec.setAttribute("d", `M0,0 L0,-262 A262,262 0 0 1 ${f2(262 * Math.sin(6 * s * D2))},${f2(-262 * Math.cos(6 * s * D2))} Z`); V4.op(sec, s > 0.01 ? 0.85 : 0); const l = land(t, t1 + 0.35); tg.at(600, 196, { s: l.s, o: l.o });
  F.at(1340, 580, {}); const u = seg(t, W(17, "put you"), t17 + 0.2, E.io2), x = mix(X0, X1, u); ship.at(X0, Y0 - 30 + 2 * Math.sin(t * 1.2), { r: 1.2 * Math.sin(t) }); d.at(X0, Y0, { s: 1, t: t }); cr.at(x, Y0, { u: u > 0.01 ? 1 : 0 }); dm.paint(X0, Y0 + 58, x, Y0 + 58, u > 0.02 ? 1 : 0); const l2 = land(t, t17); tM.at((X0 + X1) / 2, Y0 + 140, { s: l2.s, o: l2.o });
}, -1, B + 1);
sc.done();
