// p33: but her grandmother never saw one
const sc = COLD.open(PART, { date: "GOA, INDIA, 1500s" }), CAM = sc.world(-1, B + 1), H = 1040, tN = W(33, "never saw") - 0.1; TR.bg(CAM, "tr-b-goa"); const a = TR.still(CAM, 760, "cook"), b = TR.still(CAM, 700, "granny", { ph: 1.5 }), ch = V4.pic(CAM, "tr-chili", { w: 170, shadow: true }), g = TR.glint(CAM, 70);
sc.on((t) => { TR.push(CAM, t, A, B, 1.12, 1.2, 1000, 620); const j = 16 * Math.max(0, Math.sin((t - tN) * 9)) * (1 - seg(t, tN + 0.3, tN + 0.8)) * (t > tN ? 1 : 0); a.at(760, H, t); b.at(1290 + 14 * seg(t, tN, tN + 0.3), H, t, { dy: -j }); ch.at(924, H - 474 + 16, { r: 82 + 5 * Math.sin(t * 2) }); g.at(930, 580, t, tN + 0.1, 0.7); }, -1, B + 1);
sc.done();
