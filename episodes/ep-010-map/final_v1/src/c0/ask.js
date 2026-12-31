// p3: the clay on the left, the star map on the right, the same size. Then only the clay, with five question marks: the places where nobody can go
const sc = COLD.open(PART, { theme: "navy" }), G = sc.world(-1, B + 1), CL = W(3, "from the clay") - 0.25, TH = W(3, "to this"), HO = W(3, "and how"), NO = W(3, "where nobody"); GPS.sky(G, "space"); const bg = SPACE.bigStars(G, "m2", 60, [-60, -60, 1980, 1140]), mp = M.starmap(G, 448, { n: 2600 }), cl = M.clay(G);
sc.on((t) => {
  bg(t); const a = seg(t, CL - 0.35, CL + 0.5, E.io3), b = seg(t, HO + 0.2, HO + 1.2, E.io3), k0 = 1.05, k = 0.74; mp.at(mix(960, 1420, a) + 900 * b, 540, { s: mix(k0, 0.72, a), r: 0, o: 1 - 0.0 * b }).paint(t, 1);
  cl.at(mix(mix(-700, 520, a), 960, b), mix(540, 575, b), { s: mix(k, 1.02, b), r: mix(-7, 0, a) }).all(t, 0, { each: (i) => ({ q: seg(t, NO - 0.35 + i * 0.16, NO + 0.05 + i * 0.16) }) });
});
sc.done();
