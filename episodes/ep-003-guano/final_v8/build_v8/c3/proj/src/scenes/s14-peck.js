// 3c. Dark slate. A guano ship at anchor beside the cliff; a small anonymous figure at the rail with a notebook,
// GEORGE WASHINGTON PECK. On "about a thousand", rows of figures appear on the heap, counted to ≈ 1,000+;
// overseers with whips stand on top (big enough to read).
const water = C.cut(st, [{ rect: [-1000, 0, 2000, 220, 0], fill: "#22384A" }], { x: 960, y: 900, parent: st.svg });
const heapH = 672, hx = 640, hy = 1000;
const heap = WG.heap(st, { x: hx, y: hy, size: 1200, seed: 9 });
const ship = WG.ship(st, { x: 1530, y: 930, size: 430, load: true, seed: 5 });
ship.place(tl, w(140.3), { from: "right" });
ship.bob(tl, w(140.9), 14.5, { deg: 1.0, fps: 6 });
const peck = WG.person(st, { x: 1706, y: 816, size: 130, tone: "light" });
const nb = C.cut(st, C.notebook, { x: 1740, y: 800, scale: 1.5 });
peck.place(tl, w(142.4), { from: "top", dist: 30 });
nb.place(tl, w(142.6), { from: "top", dist: 20 });
const lead = C.S("path", { d: "M1706,605 L1706,735", stroke: P.inkLight, "stroke-width": 3, "stroke-dasharray": "8 8", fill: "none" }, st.top);
tl.fromTo(lead, { opacity: 0 }, { opacity: 0.8, duration: 0.3 }, w(142.7));
const lp = C.lbl(st, 1540, 585, "GEORGE WASHINGTON PECK", w(142.5), tl, { size: 38, halo: false });
nb.wobble(tl, w(146.2), 1.6, { px: 2, deg: 3, fps: 8 });
C.gone(tl, w(148.2), [lp]);
C.fadeOut(tl, w(148.2), lead, 0.3);

// rows of workers on the heap face (one filtered group)
const crew = C.S("g", { filter: Kit.filter(st.top, "piece") }, st.top);
const half = (h) => 600 * Math.pow(1 - Math.pow(h / heapH, 1 / 1.15), 1 / 1.7);
let k = 0;
[60, 190, 320, 450].forEach((h, r) => {
  const hw = half(h) * 0.86, n = Math.max(3, Math.floor((2 * hw) / 78));
  for (let i = 0; i < n; i++) {
    const x = hx - hw + (2 * hw) * (i + 0.5) / n, y = hy - h - 32;
    const p = WG.person(st, { parent: crew, x, y, size: 64, tone: "dark", paper: false, pose: (i + r) % 3 === 0 ? "arms" : "stand" });
    tl.fromTo(p.body, { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.18, ease: "back.out(1.6)" }, w(149.1 + (k++) * 0.022));
  }
});
const num = C.lbl(st, 1420, 300, "≈ 0", w(149.1), tl, { font: "serif", size: 112, weight: 700, halo: false });
Kit.counter(num.el, 0, 1000, { format: (v) => "≈ " + Math.round(v).toLocaleString("en-US") + (v >= 999.5 ? "+" : ""), tl, at: w(149.2), dur: 0.9, ease: "power2.out" });
C.lbl(st, 1420, 380, "MEN ON TWO ISLANDS", w(149.9), tl, { size: 34, halo: false });
C.lbl(st, 1400, 440, "CHINESE CONTRACT LABOURERS", w(150.7), tl, { size: 36, halo: false, color: "#E6DFCF" });

// overseers with heavy whips
const overseer = (x, surfY, flip, t) => {
  const o = C.cut(st, null, { x, y: surfY - 80, scale: 0.8 });
  WG.person(st, { parent: o.art, x: 0, y: 0, size: 200, tone: "red", paper: false });
  WG.draw(o.art, C.whip().map((p) => Object.assign({}, p, { transform: `translate(${flip * 24},-70) scale(${flip},1)` })));
  o.place(tl, w(t), { from: "top", dist: 40 });
  return o;
};
overseer(520, 352, -1, 153.3);
overseer(770, 380, 1, 153.55);
C.lbl(st, 645, 170, "OVERSEERS", w(153.8), tl, { size: 40, halo: false, color: "#DF716B" });
WG.push(tl, WG.world(st), w(151.0), 4.4, { scale: 1.05, origin: "33% 50%", svgOrigin: "640 560" });
