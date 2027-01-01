// p36: Mount Everest in the spring of 2026: right above base camp there is a river of ice
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-icefall", { w: 1990 }).at(960, 540);
const t1 = W(36, "mount everest"), t2 = W(36, "right above"), t3 = W(36, "base camp"), t4 = W(36, "there is a"), t5 = W(36, "river"), t6 = W(36, "of ice"), wk = [0, 1, 2].map((i) => H8.walk(G, ["climb-a", "climb-b"], { h: 112 - 6 * i, step: 0.235, lean: 0.8, foot: [[0.5, 0.975], [0.46, 0.985]] })), g1 = V4.tag(G, "base camp", { size: 58, point: "down" }), g2 = V4.tag(G, "a river of ice", { size: 68, color: "#2E6A9E" });
const BW = [[[1250, 556], [1070, 602], [910, 640], [770, 712], [700, 808]], [[1300, 640], [1140, 690], [1020, 756], [970, 866]], [[1010, 590], [800, 632], [570, 668], [400, 744]]].map((p) => H8.bow(G, PEAK.curve(p), { w: 18, color: "#2E6A9E" }));
sc.date(t1 - 0.02, "Mount Everest, spring 2026"); st.date.cur.style.textShadow = "0 0 5px #F4EFE2, 0 0 9px #F4EFE2, 0 0 14px #F4EFE2";
sc.on((t) => {
  const c = track(t, [[A, [960, 540, 1.0]], [t2 - 0.1, [960, 556, 1.05], E.lin], [t3 + 0.15, [760, 690, 1.34], E.io2], [t4 - 0.1, [768, 690, 1.37], E.lin], [t5 + 0.1, [900, 610, 1.16], E.io2], [B, [900, 616, 1.23], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] });
  wk.forEach((w, i) => w.at(590 + i * 88, 1010 - 7 * i, 24.6 * (Math.floor((t - A) / 0.46 + i * 0.35) + 0.5)));
  const a = land(t, t3 - 0.02); g1.at(400, 846, { s: a.s, o: a.o * (1 - seg(t, t4 + 0.05, t4 + 0.3)) }); BW.forEach((b, i) => b.draw(seg(t, t5 - 0.1 + i * 0.16, t5 + 0.65 + i * 0.16, E.io2))); const l = land(t, t6); g2.at(1000, 450, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
