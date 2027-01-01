// p24: eleven o'clock, Nora's bed again. Now we can see more: big slow waves of light roll over it
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), cm = S("g", null, G0), R = SLP.room(sc, cm, { pic: "s/bed-sleep" });
sc.on((t) => { const s = W(24, "now we can"), b = W(24, "big slow"); SLP.camera(cm, t, [[A, 960, 540, 1], [s, 950, 545, 1.03], [B, 860, 600, 1.2]]); R.paint(t, { night: 1, moon: mix(0.26, 0.34, seg(t, A, B, (v) => v)), clock: 660 + (t - A) / 30, breathe: 1.3, waves: seg(t, b - 0.5, b + 1.4) }); });
sc.done();
