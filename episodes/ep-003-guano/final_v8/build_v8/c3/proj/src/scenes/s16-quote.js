// 3c. Dark slate, restraint. Peck's quote card beside the empty cliff (slow push, read twice); the tally fills to 60+
// "IN TWO YEARS"; on "He called it" the card and tally lift; the empty heap under a hard white daylight sun. Stillness.
const sky = WG.sky(st, { kind: "day", horizon: 700, opacity: 0 });
const heap = WG.heap(st, { x: 1480, y: 960, size: 820, seed: 9 });
const ground = C.cut(st, [{ rect: [-1000, 0, 2000, 140, 0], fill: "#23282E" }], { x: 960, y: 960, parent: st.svg });
const q = WG.quote(st, { x: 110, y: 200, w: 980, text: "Almost every week some of them commit suicide by throwing themselves from the cliff.", source: "— G. W. PECK, 1854", size: 52 });
q.in(tl, w(168.0), "place");
WG.push(tl, WG.world(st), w(168.8), 8.0, { scale: 1.03, origin: "40% 50%", svgOrigin: "760 540" });

// tally: 60 marks, 12 groups of five
const tally = C.S("g", null, st.top), marks = [];
for (let g = 0; g < 12; g++) {
  const gx = 150 + (g % 6) * 92, gy = 700 + Math.floor(g / 6) * 120;
  for (let m = 0; m < 5; m++) {
    const d = m < 4 ? `M${gx + m * 16},${gy} L${gx + m * 16},${gy + 76}` : `M${gx - 8},${gy + 62} L${gx + 58},${gy + 14}`;
    marks.push(C.S("path", { d, stroke: P.inkLight, "stroke-width": 5, "stroke-linecap": "round", fill: "none" }, tally));
  }
}
marks.forEach((m, i) => tl.fromTo(m, { opacity: 0 }, { opacity: 0.9, duration: 0.08, ease: "none" }, w(177.2 + i * 0.035)));
const n60 = C.lbl(st, 720, 800, "60+", w(179.3), tl, { font: "serif", size: 96, weight: 700, anchor: "start", halo: false });
const n2y = C.lbl(st, 720, 860, "IN TWO YEARS", w(179.45), tl, { size: 38, anchor: "start", halo: false });

// "He called it": lift, then the empty heap under a hard sun. Nothing moves.
C.gone(tl, w(180.9), [q, n60, n2y]);
C.fadeOut(tl, w(180.95), tally, 0.5);
sky.show(tl, w(181.0), 0.8);
heap.moveTo(tl, w(181.0), { x: 1000, scale: heap.scale * 1.12 }, 1.4, "sine.inOut");
const sun = WG.sun(st, { x: 470, y: 330, size: 230 });
sun.place(tl, w(181.6), { from: "top" });
sun.turn(tl, w(182.2), 4.4, 3);
// daylight: chrome ink turns dark so the date reads on the bright sky (call last)
Kit.themeFlip(tl, w(181.0), { to: "cream", stage: st });
