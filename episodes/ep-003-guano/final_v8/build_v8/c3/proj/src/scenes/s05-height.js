// 3a. Cream. (1) The heap grows beside a 15-floor block, ≈45–50 m, held ~5 s. (2) Andean farmers carry baskets
// from the heap to a terraced field, held ~5 s. (3) Manure heap with one N vs a guano heap packed with N: ≈20–30×.
const chip = C.schematic(st, tl, w(37.0));
const H = 493;
const hA = WG.heap(st, { x: 640, y: 900, size: 880, shown: 0, seed: 5 });
hA.grow(tl, w(36.9), 2.0, { to: 8 });
const base = C.cut(st, C.soil(300), { x: 1230, y: 900 });
base.place(tl, w(38.8), { from: "bottom" });
const tw = C.cut(st, C.tower(H, 190), { x: 1230, y: 900 });
tw.parts.floor.forEach((fl, i) => tl.fromTo(fl, { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: 0.22, ease: "back.out(1.4)" }, w(39.15 + i * 0.1)));
tl.fromTo(tw.parts.roof, { opacity: 0 }, { opacity: 1, duration: 0.2 }, w(40.7));
const line = C.S("path", { d: `M660,${900 - H} L1120,${900 - H}`, stroke: P.ink2, "stroke-width": 4, "stroke-dasharray": "14 12", fill: "none" }, st.top);
tl.fromTo(line, { opacity: 0 }, { opacity: 1, duration: 0.3 }, w(40.8));
const lf = C.lbl(st, 1350, 680, "15 FLOORS", w(40.1), tl, { size: 38, anchor: "start" });
const lm = C.lbl(st, 900, 360, "≈ 45–50 M, IN PLACES", w(39.7), tl, { size: 42 });
WG.push(tl, WG.world(st), w(39.0), 3.0, { scale: 1.03, origin: "50% 60%", svgOrigin: "960 650" });
WG.push(tl, WG.world(st), w(42.0), 0.6, { scale: 1.0, origin: "50% 60%", svgOrigin: "960 650" });
C.gone(tl, w(41.9), [tw, base, lf, lm, line]);
C.fadeOut(tl, w(41.9), chip.el, 0.4);

// (2) Andean farmers
hA.moveTo(tl, w(42.0), { x: 380, scale: hA.scale * 0.78 }, 0.8);
const field = C.cut(st, C.terraces, { x: 1460, y: 900, scale: 1.12 });
field.place(tl, w(42.2), { from: "right" });
const lfm = C.lbl(st, 1020, 330, "ANDEAN FARMERS", w(42.6), tl, { size: 44 });
const carriers = [0, 1, 2].map((i) => {
  const c = C.cut(st, null, { x: 640 + i * 175, y: 785, scale: 1.15 });
  WG.person(st, { parent: c.art, x: 0, y: 0, size: 200, tone: "dark", paper: false });
  WG.draw(c.art, C.basket().map((p) => Object.assign({}, p, { transform: "translate(0,-120)" })));
  c.place(tl, w(42.5 + i * 0.25), { from: "left" });
  c.moveTo(tl, w(43.3), { x: 1190 + i * 175 }, 2.5, "sine.inOut");
  c.wobble(tl, w(43.3), 2.5, { fps: 6, px: 4, deg: 2.5, seed: 40 + i });
  return c;
});
const sp = C.cut(st, C.sprouts, { x: 1460, y: 900, scale: 1.12 });
tl.fromTo(sp.art, { opacity: 0, scaleY: 0.2, transformOrigin: "50% 100%" }, { opacity: 1, scaleY: 1, transformOrigin: "50% 100%", duration: 0.6, ease: "back.out(1.4)" }, w(45.4));
C.gone(tl, w(47.0), [lfm, ...carriers, sp, field, hA]);

// (3) weight for weight
const man = C.cut(st, C.manure, { x: 560, y: 880, scale: 0.9 });
man.place(tl, w(47.3), { from: "left" });
const nMan = WG.nToken(st, { x: 560, y: 790, size: 72 });
nMan.place(tl, w(47.6), { from: "top" });
const hB = WG.heap(st, { x: 1340, y: 880, size: 820, tokens: 9, tokenSize: 78, seed: 8 });
hB.place(tl, w(47.45), { from: "right" });
C.lbl(st, 560, 975, "FARM MANURE", w(47.8), tl, { size: 36 });
C.lbl(st, 1340, 975, "GUANO", w(47.9), tl, { size: 36 });
C.lbl(st, 960, 250, "≈ 20–30× THE NITROGEN, WEIGHT FOR WEIGHT", w(48.3), tl, { size: 42 });
hB.gleam(tl, w(48.9), 1.8);
