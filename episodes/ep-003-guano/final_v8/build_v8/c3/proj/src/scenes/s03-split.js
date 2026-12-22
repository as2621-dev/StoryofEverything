// 3a. Explanation on cream, split frame. Left: a white heap under rain, its N tokens wash away.
// Right: the same heap under a dry sky; the layers stack high and keep their nitrogen.
const panel = (x, fill) => C.cut(st, [{ rect: [-410, -380, 820, 760, 6], fill }], { x, y: 565, parent: st.svg });
const pl = panel(520, "#9FB0BA"), prt = panel(1400, P.day[1]);
const gl = C.cut(st, [{ rect: [-410, 0, 820, 80, 0], fill: P.rockDark }], { x: 520, y: 865, parent: st.svg });
const gr = C.cut(st, [{ rect: [-410, 0, 820, 80, 0], fill: P.rockDark }], { x: 1400, y: 865, parent: st.svg });
pl.place(tl, w(20.0), { from: "left" }); gl.place(tl, w(20.0), { from: "left" });
prt.place(tl, w(20.25), { from: "right" }); gr.place(tl, w(20.25), { from: "right" });

const hL = WG.heap(st, { x: 520, y: 870, size: 600, tokens: 5, tokenSize: 100, shown: 6, ground: false, seed: 5 });
const hR = WG.heap(st, { x: 1400, y: 870, size: 600, tokens: 5, tokenSize: 100, shown: 3, ground: false, seed: 5 });
hL.place(tl, w(20.3), { from: "bottom" });
hR.place(tl, w(20.5), { from: "bottom" });
C.lbl(st, 520, 250, "ALMOST ANYWHERE ELSE", w(20.4), tl, { size: 34, halo: false });
C.lbl(st, 1400, 250, "PERU'S DRY COAST", w(24.9), tl, { size: 34, halo: false });

// rain on the left panel only
const cp = C.S("clipPath", { id: "c3rain" }, st.top); C.S("rect", { x: 112, y: 186, width: 816, height: 680 }, cp);
const rainWrap = C.S("g", { "clip-path": "url(#c3rain)" }, st.top);
const rain = C.S("g", { opacity: 0 }, rainWrap);
for (let i = 0; i < 48; i++) {
  const x = 120 + Kit.hash2(3, i) * 880, y = -60 + Kit.hash2(4, i) * 900;
  C.S("path", { d: `M${x.toFixed(1)},${y.toFixed(1)} l-10,36`, stroke: "#E9EEF0", "stroke-width": 4, "stroke-linecap": "round" }, rain);
}
tl.fromTo(rain, { opacity: 0 }, { opacity: 0.9, duration: 0.4, ease: "none", immediateRender: false }, w(21.5));
const rp = { v: 0 };
tl.fromTo(rp, { v: 0 }, { v: 1, duration: 7.9, ease: "none", immediateRender: false, onUpdate: () => {
  rain.setAttribute("transform", `translate(${(-rp.v * 7.9 * 40 % 60).toFixed(1)},${(rp.v * 7.9 * 220 % 240).toFixed(1)})`);
} }, w(21.5));
// tokens wash out of the left heap, then its layers dissolve
const loose = [[380, 700], [520, 640], [650, 720]].map(([x, y], i) => {
  const n = WG.nToken(st, { x, y, size: 60 });
  tl.fromTo(n.body, { opacity: 0 }, { opacity: 1, duration: 0.2 }, w(21.0 + i * 0.1));
  tl.fromTo(n.wob, { x: 0, y: 0, opacity: 1 }, { x: -120 - i * 40, y: 200, opacity: 0, duration: 1.4, ease: "power1.in", immediateRender: false }, w(22.5 + i * 0.25));
  return n;
});
hL.shrink(tl, w(22.8), 2.0, { to: 1 });

// right: dry sky, a sun, the heap stacks high and keeps its N
const sun = WG.sun(st, { x: 1700, y: 330, size: 150 });
sun.place(tl, w(24.9), { from: "top" });
hR.grow(tl, w(26.2), 1.6, { to: 8 });
hR.gleam(tl, w(28.2), 1.4);
