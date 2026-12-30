// after the intro: the sea sinks and the first picture of the story is behind it (for the test clip: v1's atoms)
const sc = COLD.open(PART), G0 = sc.world(-1, B + 1), g = COLD.gas(G0, { n: 90, r: 17, seed: "ti", box: [60, 60, 1860, 1020] }), SE = BAN.sea(sc, sc.st.top); sc.on((t) => { g.paint(60 + 300 * (t - A), 0.62); SE.paint(t, t - A < 0.02 ? 1 : 1 - 2 * seg(t - A, 0.02, 0.6, E.io2), true); }, -1, B + 1);
sc.done();
