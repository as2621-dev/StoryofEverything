// p49: and on Mars there is not even a hand: the helicopter gets small in the wide red land
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.mars(st, G, { x0: -2400, x1: 4400, y: 640, top: -1500, seed: "nh" }); S("rect", { x: -2400, y: 1240, width: 6800, height: 900, fill: H8.paper(G, "#A95635") }, G);
const t1 = W(49, "on mars"), t2 = W(49, "not even"), t3 = W(49, "a hand", 2), sh = H8.shade(G, { color: "#4A1F12" }), m = H8.machine(G, "marsheli", { w: 300, ax: 0.518, ay: 0.98 }), g1 = V4.tag(G0, "nobody here", { size: 72 });
sc.on((t) => { const s = Math.exp(track(t, [[A, Math.log(1.9)], [t1 + 0.1, Math.log(1.75), E.lin], [t3 + 0.3, Math.log(0.52), E.io2], [B, Math.log(0.49), E.lin]])); cam({ x: 960, y: mix(690, 600, seg(t, t1, t3, E.io2)), s }); sh.at(960, 806, 150, 0.3, 17); m.at(960, 804).paint(0.13, { v: 0 }); const l = land(t, t3 + 0.12); g1.at(960, 300, { s: l.s, o: l.o }); }, -1, B + 1);
sc.done();
