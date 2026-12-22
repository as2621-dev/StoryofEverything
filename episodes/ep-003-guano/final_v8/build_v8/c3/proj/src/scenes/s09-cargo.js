// 3b. Ledger. (1) A ship loads white sacks at the Chinchas and sails to a paper map of Britain. (2) The farm trial:
// a few sacks of guano (3 cwt) vs a huge cart of manure (20 tons); the guano plot's turnip pile grows taller.
// (3) 1851: sacks pile on an English dock; counter to 200,000+ tons.

// (1) sea strip with the islands, a Britain map inset
const sea = C.cut(st, [{ rect: [-830, 0, 1660, 190, 6], fill: P.sea }], { x: 1040, y: 600, parent: st.svg });
sea.place(tl, w(69.6), { from: "bottom" });
const isl = WG.islands(st, { x: 470, y: 720, size: 520, state: "revealed", birds: 40, flyers: 0, seed: 11 });
isl.place(tl, w(69.8), { from: "left" });
const map = Kit.flatMap(st.svg, { fitBounds: [[-11, 49.6], [3, 59.4]], landColor: P.sand, seaColor: P.sea, graticule: false });
const clip = C.S("clipPath", { id: "c3uk" }, st.svg); C.S("rect", { x: 0, y: 0, width: 1920, height: 1080 }, clip);
map.g.setAttribute("clip-path", "url(#c3uk)");
map.g.setAttribute("transform", "translate(1440,180) scale(0.21)");
map.g.setAttribute("filter", Kit.filter(st.svg, "lift"));
tl.fromTo(map.g, { opacity: 0 }, { opacity: 1, duration: 0.4 }, w(70.6));
const lEng = C.lbl(st, 1642, 445, "ENGLAND", w(73.5), tl, { size: 36 });
const pile = WG.sacks(st, { x: 720, y: 690, size: 150, rows: [2, 1] });
pile.place(tl, w(71.4), { from: "top" });
const ship = WG.ship(st, { x: 900, y: 735, size: 250, load: true, seed: 4 });
ship.place(tl, w(71.6), { from: "left" });
pile.moveTo(tl, w(72.6), { x: 890, y: 690, scale: pile.scale * 0.5 }, 0.5, "power2.in");
C.fadeOut(tl, w(72.95), pile.art, 0.2);
ship.moveTo(tl, w(73.1), { x: 1380 }, 2.0, "sine.inOut");
ship.bob(tl, w(73.1), 2.4);
C.gone(tl, w(75.5), [sea, isl, ship, lEng]);
C.fadeOut(tl, w(75.5), map.g, 0.4);

// (2) farm trial
const soilL = C.cut(st, C.soil(640), { x: 560, y: 880 }), soilR = C.cut(st, C.soil(700), { x: 1360, y: 880 });
soilL.place(tl, w(76.3), { from: "bottom" }); soilR.place(tl, w(76.5), { from: "bottom" });
const sk = WG.sacks(st, { x: 380, y: 832, size: 170, rows: [2, 1] });
sk.place(tl, w(77.8), { from: "top" });
const lG = C.lbl(st, 380, 975, "GUANO · 3 CWT", w(78.0), tl, { size: 36 });
const cart = C.cut(st, C.cart, { x: 1230, y: 880, scale: 0.72 });
cart.place(tl, w(80.1), { from: "right" });
const lM = C.lbl(st, 1230, 975, "MANURE · 20 TONS", w(80.4), tl, { size: 36 });
const pileOf = (cx, rows, t0, step) => {
  const out = []; let k = 0;
  rows.forEach((n, r) => { for (let i = 0; i < n; i++) {
    const tp = C.cut(st, C.turnip, { x: cx + (i - (n - 1) / 2) * 64, y: 840 - r * 64, scale: 0.78 });
    tl.fromTo(tp.body, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(1.6)" }, w(t0 + k * step)); k++; out.push(tp);
  } });
  return out;
};
const tL = pileOf(690, [5, 4, 3, 2, 1], 78.7, 0.085);   // ≈23 tons of turnips
const tR = pileOf(1600, [5, 4, 3, 2], 81.0, 0.085);      // ≈19 tons
const lH = C.lbl(st, 1230, 560, "OVER 100× HEAVIER", w(82.4), tl, { size: 38 });
C.gone(tl, w(83.4), [sk, lG, cart, lM, lH, soilL, soilR, ...tL, ...tR], { stagger: 0.01 });

// (3) 1851: the English dock
Kit.setDate(tl, w(84.2), "1851", st);
const dock = C.cut(st, [{ rect: [-760, 0, 1520, 36, 4], fill: P.wood }, { d: "M-700,36 L-700,120 M-350,36 L-350,120 M0,36 L0,120 M350,36 L350,120 M700,36 L700,120", stroke: P.woodDark, sw: 16 }], { x: 960, y: 900 });
dock.place(tl, w(83.8), { from: "bottom" });
[[320, 85.2], [610, 85.6], [900, 86.1], [1110, 87.2]].forEach(([x, t], i) => {
  WG.sacks(st, { x, y: 826, size: 300, rows: [3, 2, 1], seed: i }).place(tl, w(t), { from: "top" });
});
const card = WG.card(st, { x: 1300, y: 330, w: 520, eyebrow: "ARRIVED IN ENGLAND", big: "0", small: "TONS · 1851", bigSize: 104, bigColor: "ink" });
card.in(tl, w(85.5), "place");
Kit.counter(card.parts.big, 0, 200000, { format: (v) => Math.round(v).toLocaleString("en-US") + (v >= 199999 ? "+" : ""), tl, at: w(85.9), dur: 1.4, ease: "power2.out" });
WG.drift(tl, WG.world(st), w(87.8), 3.2, { dx: -24 });
