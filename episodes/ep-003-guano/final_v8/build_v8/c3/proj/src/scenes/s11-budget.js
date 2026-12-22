// 3b. Ledger. Peru's seal holds the guano heap. A London merchant house sends a bag of cash up front (a placed
// object, no hands); white sacks go the other way. Peru keeps ≈2/3. Then the budget gauge: <10% (1846) → ≈80% (c. 1861).
const seal = WG.seal(st, { x: 560, y: 420, size: 290, text: "PERU" });
seal.place(tl, w(96.6), { from: "top" });
const heap = WG.heap(st, { x: 560, y: 900, size: 560, seed: 6 });
heap.place(tl, w(97.1), { from: "bottom" });
seal.wobble(tl, w(99.6), 0.8, { px: 2, deg: 1.5, fps: 10 });
heap.gleam(tl, w(100.2), 1.8);

const merch = WG.person(st, { x: 1500, y: 520, size: 300, pose: "stand", tone: "dark", label: "LONDON MERCHANT HOUSES", labelDy: 205, labelOpts: { size: 34 } });
merch.place(tl, w(101.8), { from: "right" });
const bag = C.cut(st, C.moneyBag, { x: 1320, y: 560, scale: 0.9 });
bag.place(tl, w(102.4), { from: "right" });
bag.moveTo(tl, w(102.9), { x: 790, y: 470 }, 0.9, "power2.inOut");
const route = Kit.route(st.svg, null, [[820, 830], [1100, 870], [1380, 780]], { greatCircle: false, smooth: true, dash: "dotted", color: "ink2", width: 6, arrow: true });
route.drawOn(tl, w(104.0), 1.0);
const sk = [0, 1, 2].map((i) => {
  const s = WG.sack(st, { size: 80 });
  C.ride(tl, s, route, w(104.3 + i * 0.35), 1.3, { dy: -40, ease: "power1.inOut" });
  tl.fromTo(s.body, { opacity: 0 }, { opacity: 1, duration: 0.15 }, w(104.3 + i * 0.35));
  return s;
});
C.gone(tl, w(106.3), [merch, bag, ...sk]);
C.fadeOut(tl, w(106.3), route.g || route.el, 0.4);

// Peru kept about two-thirds of the profits
const bar = C.cut(st, [0, 1, 2].map((i) => ({ rect: [i * 220, 0, 214, 96, 6], fill: P.card })), { x: 1060, y: 470 });
bar.place(tl, w(106.6), { from: "right" });
const gold = C.cut(st, [{ rect: [0, 0, 434, 96, 6], fill: P.gold }], { x: 1060, y: 470 });
tl.fromTo(gold.art, { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, transformOrigin: "0% 50%", duration: 0.6, ease: "power2.out" }, w(107.6));
const l23 = C.lbl(st, 1277, 640, "PERU KEPT ≈ 2/3", w(107.9), tl, { size: 40 });
C.gone(tl, w(109.2), [bar, gold, l23]);

// the budget gauge
Kit.setDate(tl, w(109.9), "PERU, 1846", st);
const g = WG.gauge(st, { x: 1290, y: 600, value: 0, text: "", sub: "1846" });
g.place(tl, w(109.85), { from: "right" });
g.fill(tl, w(112.1), 0.08, 0.6, { text: "UNDER 10%" });
Kit.setDate(tl, w(115.0), "PERU, c. 1861", st);
g.fill(tl, w(116.4), 0.8, 1.4, { text: "≈80%", sub: "c. 1861" });
heap.gleam(tl, w(118.0), 2.4);
WG.push(tl, WG.world(st), w(117.8), 3.8, { scale: 1.035, origin: "50% 55%", svgOrigin: "960 600" });
