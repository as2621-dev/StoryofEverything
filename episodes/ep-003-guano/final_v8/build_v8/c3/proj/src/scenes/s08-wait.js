// 3a. Cream. The sample sits on a shelf; a calendar strip runs 1802 → 1832; dust settles on the sack. No buyer.
const shelf = C.cut(st, C.shelf(560), { x: 520, y: 762 });
shelf.place(tl, w(62.8), { from: "left" });
const sack = WG.sack(st, { x: 520, y: 662, size: 200, text: "GUANO" });
sack.place(tl, w(63.0), { from: "top" });

const yt = C.cut(st, C.yearTile(1802), { x: 1340, y: 470, scale: 1.5 });
yt.place(tl, w(62.9), { from: "right" });
const ytText = yt.art.querySelector("text");
Kit.counter(ytText, 1802, 1832, { format: (v) => String(Math.round(v)), tl, at: w(63.4), dur: 2.8, ease: "power1.inOut" });
[1802, 1812, 1822, 1832].forEach((y, i) => {
  const t = C.cut(st, C.yearTile(y), { x: 1010 + i * 225, y: 700, scale: 0.85 });
  t.place(tl, w(63.4 + i * 0.9), { from: "bottom", dist: 30 });
});
// dust settles on the sack
const dust = C.S("g", null, st.top);
for (let i = 0; i < 46; i++) {
  const x = 440 + Kit.hash2(11, i) * 160, y = 585 + Kit.hash2(12, i) * 120;
  const d = C.S("circle", { cx: x.toFixed(1), cy: y.toFixed(1), r: (2.5 + Kit.hash2(13, i) * 2.5).toFixed(1), fill: "#9A958A" }, dust);
  tl.fromTo(d, { opacity: 0, y: -160 }, { opacity: 0.85, y: 0, duration: 1.3, ease: "power1.in" }, w(64.2 + Kit.hash2(14, i) * 2.6));
}
C.lbl(st, 1340, 330, "30+ YEARS · NO BUYER", w(66.9), tl, { size: 42 });
