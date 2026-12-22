// 3a THE REVEAL. "What looked like snow": the close islands (mystery state) gleam under a slow push. On "bird
// droppings" crossfade to the monumental white peak filling the frame; birds rise off it; on "Guano." the word lands
// big on the peak and holds through the pause.
const heap = WG.heap(st, { x: 960, y: 1150, size: 1900, parent: st.svg, seed: 5 });
heap.el.setAttribute("opacity", "0");
const isl = WG.islands(st, { x: 960, y: 880, size: 1400, state: "mystery", seed: 11 });
isl.gleam(tl, w(29.5), 2.6, 0.9);
isl.moveTo(tl, w(29.3), { scale: isl.scale * 1.05, y: 900 }, 3.2, "sine.inOut");

tl.fromTo(heap.el, { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power1.inOut", immediateRender: false }, w(32.3));
C.fadeOut(tl, w(32.35), isl.el, 0.45);

const f = WG.flock(st, { x: 960, y: 640, size: 1500, flyers: 44, flyColor: "bird", seed: 17 });
f.fly(tl, w(32.9), 7);
const stamp = Kit.stamp(st, "GUANO", { x: 960, y: 600, size: 250, color: "#C03F27", rotate: -4 });
stamp.in(tl, w(33.7));
heap.gleam(tl, w(34.4), 2.6);
WG.push(tl, WG.world(st), w(33.95), 3.2, { scale: 1.045, origin: "50% 52%", svgOrigin: "960 560" });
