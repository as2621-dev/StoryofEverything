// p12: but a present only gets as far as your friends do: two short threads on the map of the world
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), CL = TR.cloth(G0), a = CL.way("stone", 5), b = CL.way("bead1", 5), s = CL.put("tr-stone", [36.6, -0.4], 46), d = CL.put("tr-bead1", [28.5, -29.4], 30), p = CL.P([33, -15]), tF = W(12, "as far as");
sc.on((t) => { const u = seg(t, tF - 0.4, B, E.io2); CL.view(mix(p[0], 960, u), mix(p[1], 540, u), mix(3.1, 1.02, u)); a.paint(0, seg(t, A - 0.1, A + 0.7)); b.paint(0, seg(t, A + 0.15, A + 0.95)); s.at(seg(t, A - 0.3, A + 0.1, E.lin)); d.at(seg(t, A - 0.05, A + 0.35, E.lin)); }, -1, B + 1);
sc.done();
