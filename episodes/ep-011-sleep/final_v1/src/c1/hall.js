// p7: they brought a gift, and in the evening they lay down in a long hall. The lamps go out; a dog finds its place; everybody waits for the god
const sc = COLD.open(PART, {}), G0 = sc.world(-1, B + 1), cm = S("g", null, G0), H = SLP.hall(cm, { floor: 760, n: 5 }), e = W(7, "evening"), lay = W(7, "lay down"), br = W(7, "brought");
SLP.up(cm, "M1640,760 v-40 h240 v40 Z M1674,722 v-36 h172 v36 Z", "#E6D8B6"); const god = SLP.halo(cm, "#FFDF9A", 420), lamps = [190, 575, 960, 1345].map((x) => SLP.hang(cm).at(x, 330)); // the empty place at the end of the hall
const gifts = ["#EFE4C9", "#B5483A", "#6E8FA6"].map((c) => { const g = S("g", null, cm); SLP.up(g, "M-46,0 Q-54,-40 -40,-48 H40 Q54,-40 46,0 Z", "#B07B45"); SLP.line(g, "M-44,-14 H44 M-48,-30 H48", "#8E5F33", 4); SLP.up(g, "M-44,-46 Q-20,-74 4,-58 Q30,-76 44,-46 Z", c); return SLP.thing(g); });
const dk = SLP.dark(cm, "#5A628E", "#1A1826"), beds = ["s/hall-1", "s/euph-bed", "s/hall-2"].map((n, i) => SLP.sleeper(cm, n, 600, { ax: 0, ay: 1, ph: i * 0.3, base: 0.6 })), dog = SLP.frames(cm, ["s/dog-walk-1", "s/dog-walk-2"], { h: 210 }), dl = V4.pic(cm, "s/dog-lie-1", { w: 330, ay: 1, shadow: true }), dk2 = SLP.dark(cm, "#7C86AE", "#1A1826"), gl = SLP.halo(cm, "#FFD88A", 620), nm = V4.tag(G0, "Asclepius", { size: 54, sub: "the god of healing" });
sc.on((t) => {
  const d0 = W(7, "dogs lived"), as = W(7, "asclepius"), wait = W(7, "everybody waited"), n = seg(t, e, e + 1.8); SLP.camera(cm, t, [[A, 960, 540, 1], [wait - 0.2, 960, 540, 1], [B, 1240, 560, 1.14]]);
  lamps.forEach((l, i) => l.paint(t, 1 - seg(t, e + 0.1 + i * 0.36, e + 0.35 + i * 0.36))); dk(0.72 * n); dk2(0.42 * n); gifts.forEach((g, i) => { const l = land(t, br - 0.1 + i * 0.16, 0.4); g.at([300, 900, 1500][i], 812, { s: l.s, o: l.o }); });
  beds.forEach((b, i) => { const u = seg(t, lay - 0.35 + i * 0.22, lay + 0.3 + i * 0.22, E.out3); b.at([40, 660, 1280][i], 1040 + (1 - u) * 420, {}); b.breathe(t, 0.9); });
  const down = d0 + 2.0, x = track(t, [[d0 - 0.4, -260], [down, 610, (u) => u]]); if (t < down) dog.walk(t, x, 1066, { rate: 5, o: t > d0 - 0.4 ? 1 : 0 }); else dog.show(-1, 0, 0); dl.at(650, 1072, { o: t >= down ? 1 : 0, sx: 1, sy: 1 + 0.02 * Math.sin(t * 1.6) });
  const a = seg(t, as - 0.3, as + 0.7); god.at(1760, 560, 0.9 * a, 1 + 0.03 * Math.sin(t * 2)); gl.at(1760, 540, 0.55 * a, 1 + 0.04 * Math.sin(t * 1.6)); const l = land(t, as - 0.05, 0.45); nm.at(1500, 300, { s: l.s, o: l.o });
});
sc.done();
