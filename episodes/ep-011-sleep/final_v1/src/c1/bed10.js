// p14: ten o'clock. Nora has fallen asleep: two closed eyes, and a blanket that goes up and down
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), cm = S("g", null, G0), R = SLP.room(sc, cm, { pic: "s/bed-sleep" });
sc.on((t) => { const e = W(14, "we see two"), h = R.p(0.2, 0.42); SLP.camera(cm, t, [[A, 960, 540, 1], [e - 0.4, 940, 545, 1.03], [e + 1.3, h[0] + 330, h[1] - 40, 1.5], [B, h[0] + 390, h[1] - 60, 1.36]]); R.paint(t, { night: 1, moon: mix(0.06, 0.14, seg(t, A, B, (v) => v)), clock: 600 + (t - A) / 30, breathe: 1.4 }); });
sc.done();
