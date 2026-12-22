// 3c end. Ledger. Lima's skyline in paper; coins stream from the islands into the state seal (no clinking);
// the budget gauge sits in the corner at ≈80%. Calm hold; nothing new in the last 2 s.
const sea = C.cut(st, [{ rect: [-240, 0, 480, 110, 8], fill: P.sea }], { x: 470, y: 830, parent: st.svg });
const isl = WG.islands(st, { x: 470, y: 845, size: 400, state: "revealed", birds: 30, flyers: 0, seed: 11 });
const ground = C.cut(st, [{ rect: [-360, 0, 720, 40, 4], fill: P.sandDark }], { x: 1100, y: 880 });
const city = C.cut(st, C.skyline, { x: 1100, y: 882 });
city.place(tl, w(186.6), { from: "bottom" });
ground.place(tl, w(186.6), { from: "bottom" });
const seal = WG.seal(st, { x: 1100, y: 380, size: 200, text: "PERU" });
seal.place(tl, w(186.9), { from: "top" });
const g = WG.gauge(st, { x: 1690, y: 610, mini: true, value: 0.8, text: "≈80%" });
g.place(tl, w(187.2), { from: "right" });
const route = Kit.route(st.svg, null, [[640, 745], [840, 480], [1000, 400]], { greatCircle: false, smooth: true, dash: "dotted", color: "gold", width: 5 });
route.drawOn(tl, w(187.4), 0.9);
for (let i = 0; i < 10; i++) {
  const c = C.cut(st, C.coin(24), {});
  const t = 188.2 + i * 0.4;
  C.ride(tl, c, route, w(t), 1.4, { ease: "power1.in" });
  tl.fromTo(c.body, { opacity: 0 }, { opacity: 1, duration: 0.15 }, w(t));
  tl.fromTo(c.wob, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, w(t + 1.25));
}
seal.wobble(tl, w(189.0), 1.2, { px: 1.5, deg: 1, fps: 8 });
