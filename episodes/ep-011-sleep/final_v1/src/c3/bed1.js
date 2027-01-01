// p32: one o'clock: a small clock glows behind Nora's eyes, and the slow waves go on
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), cm = S("g", null, G0), R = SLP.room(sc, cm, { pic: "s/bed-sleep" });
sc.on((t) => { const s = W(32, "a small clock"), w = W(32, "but what"), h = R.p(0.17, 0.4); SLP.camera(cm, t, [[A, 960, 540, 1], [s - 0.3, 940, 550, 1.03], [s + 1.6, h[0] + 330, h[1] - 60, 1.5], [w - 0.2, h[0] + 330, h[1] - 60, 1.46], [B, 940, 560, 1.06]]); R.paint(t, { night: 1, moon: mix(0.44, 0.53, seg(t, A, B, (v) => v)), clock: 60 + (t - A) / 30, breathe: 1.3, waves: 1, small: seg(t, s - 0.1, s + 0.5), sx: h[0] + 4, sy: h[1] - 14 }); });
sc.done();
