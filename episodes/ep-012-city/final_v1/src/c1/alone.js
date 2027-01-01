// p9: nobody can raise a child alone: from the baby to the whole circle around it
const sc = CITY.open(PART), G0 = sc.world(-1, B + 1), tN = W(9, "nobody"), CA = CITY.shot(sc, [[A, 930, 690, 2.0], [tN - 0.6, 940, 680, 1.85], [B - 0.3, 990, 556, 1.04], [B + 0.3, 990, 556, 1.04]], G0), L = CA.layer(1), Q = CITY.still(L, "baby"), e1 = CITY.people(Q.back, [["campA", 168, 880, 330], ["campC", 1660, 800, 420], ["campB", 1716, 965, 290]]), sm = CITY.ribbon(L, { h: 180, w: 14, drift: 26 });
sc.on((t) => { Q.paint(t, { all: { k: 1.3, b: t > tN + 1.2 ? 1 : 0 }, fire: { k: 0 } }); e1.paint(t, { all: { k: 1.3 } }); sm.paint(t, 342, 590, 1); }, -1, B + 1);
sc.date(A, "23,000 years ago"); sc.done();
