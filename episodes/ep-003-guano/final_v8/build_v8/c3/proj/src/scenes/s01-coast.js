// 3a. Navy ocean, paper map of Peru's coast. Cloud stays dry ("almost never rains"); Humboldt Current packed with fish.
const map = Kit.flatMap(st.svg, { fitBounds: [[-92, -22], [-62, 2]], landColor: P.sand, graticule: false });
const pr = (ll) => map.project(ll);
const pe = pr([-73.2, -12.2]);
C.lbl(st, pe[0], pe[1], "PERU", w(0.5), tl, { size: 46, tracking: "0.2em", color: P.ink2, halo: false });
WG.push(tl, WG.world(st), w(0.3), 9.4, { scale: 1.05, svgOrigin: "900 560", origin: "47% 52%" });

// dry cloud: drifts in over the coast, a few drops that never reach the ground
const cl = C.cut(st, C.cloud, { x: 1500, y: 300, scale: 1.1 });
cl.place(tl, w(1.5), { from: "right" });
cl.moveTo(tl, w(1.9), { x: 1000, y: 300 }, 1.4, "sine.inOut");
const drops = C.S("g", { transform: "translate(1000,360)" }, st.top);
for (let i = 0; i < 6; i++) C.S("path", { d: `M${-90 + i * 36},0 L${-98 + i * 36},26`, stroke: "#C9D6DC", "stroke-width": 5, "stroke-linecap": "round" }, drops);
tl.fromTo(drops, { opacity: 0, y: -10 }, { opacity: 1, y: 6, duration: 0.25, ease: "power1.out" }, w(2.45));
tl.to(drops, { opacity: 0, y: 20, duration: 0.45, ease: "power1.in" }, w(2.75));
const dry = C.lbl(st, 1000, 470, "ALMOST NO RAIN", w(2.7), tl, { size: 36 });
C.gone(tl, w(3.5), [cl, dry]);

// Humboldt Current band along the coast, then the anchoveta
const band = [[-82.6, -2.4], [-82.4, -5.6], [-81.1, -8.6], [-79.5, -11.6], [-78.1, -14.1], [-76.3, -16.6], [-73.8, -18.8], [-71.6, -20.6]].map(pr);
const bd2 = "M" + band.map((p) => p[0].toFixed(1) + "," + p[1].toFixed(1)).join(" L");
const bandEl = C.S("path", { d: bd2, fill: "none", stroke: "#3E6E8C", "stroke-width": 78, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0.92, filter: Kit.filter(st.svg, "piece") }, st.svg);
const L = bandEl.getTotalLength();
bandEl.setAttribute("stroke-dasharray", L + " " + (L + 100));
tl.fromTo(bandEl, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: 1.1, ease: "power2.inOut" }, w(4.3));
const hl = pr([-83.5, -12.5]);
C.lbl(st, hl[0] - 30, hl[1], "HUMBOLDT CURRENT", w(4.6), tl, { size: 36, anchor: "end" });

const fishG = C.S("g", { filter: Kit.filter(st.top, "pinlift") }, st.top), fishes = [];
for (let i = 0; i < 24; i++) {
  const p = bandEl.getPointAtLength(L * (0.04 + 0.92 * (i / 23)));
  const off = (Kit.hash2(31, i) - 0.5) * 46;
  const f = C.cut(st, C.fish, { parent: fishG, x: p.x + off * 0.6, y: p.y + off, scale: 1.35, rotate: 62 + (Kit.hash2(7, i) - 0.5) * 30, paper: false });
  fishes.push(f);
  tl.fromTo(f.body, { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "none" }, w(6.2 + i * 0.03));
}
// shimmer: fish nudge along the current
const fx = { s: 0 };
tl.fromTo(fx, { s: 0 }, { s: 3.2, duration: 3.2, ease: "none", immediateRender: false, onUpdate: () => {
  fishes.forEach((f, i) => f.wob.setAttribute("transform", `translate(${(Math.sin(fx.s * 3 + i) * 5).toFixed(2)},0)`));
} }, w(6.5));
C.lbl(st, hl[0] - 30, hl[1] + 56, "ANCHOVETA", w(7.9), tl, { size: 36, anchor: "end", color: "#C9D6DC" });
