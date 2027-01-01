// p35: the boy likes the laboratory: it means time with his dad. They walk down the corridor hand in hand
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), cm = S("g", null, G0); SLP.corridor(cm); const p = V4.pic(cm, "s/eu-ar-back", { h: 640, ay: 1, shadow: true });
sc.on((t) => { const v = (t - A) / (B - A), y = mix(1010, 850, E.sine(clamp(v, 0, 1))), s = mix(1, 0.62, E.sine(clamp(v, 0, 1))); SLP.camera(cm, t, [[A, 960, 560, 1.02], [B, 960, 600, 1.12]]); const w = t * 3.6; p.at(960 + 7 * Math.sin(Math.PI * w / 1), y - 9 * s * Math.abs(Math.sin(Math.PI * w / 1)), { s, r: 1.6 * Math.sin(Math.PI * w) }); });
sc.done();
