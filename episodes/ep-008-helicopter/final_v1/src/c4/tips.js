// p42: but it wants to tip over, all the time
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.sky(st, G, "#F3EAD0", [["#E2E8DB", 760, 0.4], ["#C4DADD", 560, 1.7], ["#A3C5D3", 370, 3], ["#86B0C7", 180, 4.2]], { x0: -500, x1: 2420, top: -400 });
const t1 = W(42, "it wants"), t2 = W(42, "tip over"), t3 = W(42, "all the time"), lv = S("path", { stroke: "#2E6A9E", "stroke-width": 9, "stroke-dasharray": "4 26", "stroke-linecap": "round" }, G), dr = H8.machine(G, "drone", { w: 1080, ax: 0.5, ay: 0.4 }), ar = [1, -1].map((s) => H8.bow(G, H8.arc(960, 500, 690, s > 0 ? -28 : 208, s > 0 ? 27 : 153).flatMap((q, i, L) => i ? [[(q[0] + L[i - 1][0]) / 2, (q[1] + L[i - 1][1]) / 2], q] : [q]), { w: 22 })), g1 = V4.tag(G, "it wants to tip over", { size: 66, color: C.red });
sc.on((t) => {
  cam({ x: 960, y: 540, s: track(t, [[A, 1.0], [B, 1.05, E.lin]]) }); lv.setAttribute("d", `M190,500 H1730`); const am = 4 + 17 * seg(t, t1, t2 + 0.4, E.io2), a = am * Math.sin((t - t1) * 3.3); dr.at(960 + 2.4 * a, 500 + 0.5 * Math.abs(a), { r: a }).paint(t * 2.7, { v: 2.7 }); ar[0].draw(clamp((a - 4) / 11, 0, 1)); ar[1].draw(clamp((-a - 4) / 11, 0, 1)); const l = land(t, t2); g1.at(960, 920, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
