// p10: some of the beads come from more than 200 miles away
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), CL = TR.cloth(G0), th = CL.way("bead1", 5), p0 = CL.P([28.5, -29.4]), bd = V4.pic(CL.it, "tr-bead1", { w: 34, shadow: true }), tM = W(10, "two hundred"), tg = V4.tag(G0, "more than 200 miles", { size: 84, color: C.red });
sc.on((t) => { const u = seg(t, A + 0.3, WE(10, "miles away") - 0.1, E.io2), q = th.at(1 - u), l = land(t, tM); CL.view(mix(p0[0] - 10, p0[0] + 18, u), p0[1] - 6, mix(5.4, 6.2, seg(t, A - 0.3, B, E.sine))); th.paint(1 - u, 1); bd.at(q[0], q[1]); tg.at(960, 200, { s: l.s, o: l.o }); }, -1, B + 1);
sc.done();
