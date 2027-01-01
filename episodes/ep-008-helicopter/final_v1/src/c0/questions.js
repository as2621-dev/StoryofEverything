// p4: five questions between Leonardo's paper and Mars, five red circles on his page
const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0), SE = BAN.sea(sc, st.top), t0 = W(4, "five questions"), Q = [W(4, "can it fly at all"), W(4, "can it carry"), W(4, "can it help"), W(4, "can it fly without"), W(4, "can it fly on")], E1 = [WE(4, "at all"), WE(4, "carry us"), WE(4, "help us"), WE(4, "without us"), WE(4, "another planet")];
sc.on((t) => {
  const c = track(t, [[A, [0, 20, 1.1]], [t0 + 1.6, [0, 0, 1.02], E.io2], [Q[0] - 0.1, [-60, -40, 1.05], E.io2], [Q[2], [-60, 60, 1.05], E.io2], [Q[3] - 0.1, [60, 0, 1.05], E.io2], [B, [0, 0, 1.02], E.io2]]); pg.at(960 - c[2] * c[0], 540 - c[2] * c[1], { s: c[2] });
  pg.paint(t, { q: Q.map((q, i) => ({ c: seg(t, t0 + 0.05 + i * 0.3, t0 + 0.55 + i * 0.3, E.io2), qm: land(t, t0 + 0.4 + i * 0.3), txt: seg(t, q - 0.05, q + 0.25), hot: win(t, q - 0.1, E1[i] + 0.35, 0.2, 0.3) })) });
  SE.paint(t, t - A < 0.02 ? 1 : 1 - 2 * seg(t - A, 0.02, 0.62, E.io2), true);
}, -1, B + 1);
sc.done();
