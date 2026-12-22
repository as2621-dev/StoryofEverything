// 3c. Dark slate. One labourer with a wheelbarrow at the foot of the heap; five white blocks stack to
// "5 TONS · EVERY DAY"; a paper elephant stands level; the week's days flip in, Sunday included, none crossed out.
const heap = WG.heap(st, { x: 120, y: 960, size: 1000, seed: 9 });
const ground = C.cut(st, [{ rect: [-1000, 0, 2000, 140, 0], fill: "#23282E" }], { x: 960, y: 960, parent: st.svg });
const man = WG.person(st, { x: 560, y: 800, size: 320, pose: "barrow", tone: "light" });
man.place(tl, w(155.7), { from: "left" });
man.wobble(tl, w(156.8), 1.2, { px: 3, deg: 2, fps: 6, seed: 4 });
man.moveTo(tl, w(157.8), { x: 640 }, 1.2, "sine.inOut");
const blocks = [0, 1, 2, 3, 4].map((i) => {
  const b = C.cut(st, C.block(210, 70), { x: 1120, y: 960 - i * 74 });
  b.place(tl, w(158.2 + i * 0.22), { from: "top", dist: 40, dur: 0.35 });
  return b;
});
C.lbl(st, 1120, 548, "5 TONS · EVERY DAY", w(161.0), tl, { size: 40, halo: false });
const el = C.cut(st, C.elephant, { x: 1560, y: 960, scale: 1.3 });
el.place(tl, w(163.2), { from: "right" });
const lvl = C.S("path", { d: "M1015,590 L1790,590", stroke: P.inkLight, "stroke-width": 3, "stroke-dasharray": "12 10", fill: "none" }, st.top);
tl.fromTo(lvl, { opacity: 0 }, { opacity: 0.75, duration: 0.3 }, w(163.7));
"MTWTFSS".split("").forEach((ch, i) => {
  const d = C.cut(st, C.dayTile(ch, { rim: i === 6 }), { x: 560 + i * 132, y: 260 });
  d.place(tl, w(164.3 + i * 0.283), { from: "top", dist: 30, dur: 0.35 });
});
WG.drift(tl, WG.world(st), w(161.4), 5.6, { dx: -18 });
