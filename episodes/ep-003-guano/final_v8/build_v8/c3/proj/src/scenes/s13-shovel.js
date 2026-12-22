// 3b → 3c. Navy. Back to the white cliff on the Chinchas; a single shovel stands upright in it. Calm hold.
const heap = WG.heap(st, { x: 960, y: 1060, size: 1500, parent: st.svg, seed: 5 });
heap.gleam(tl, w(133.2), 2.0);
const sh = WG.shovel(st, { x: 1150, y: 262, size: 300, rotate: 5 });
sh.place(tl, w(135.15), { from: "top", dist: 60, dur: 0.35, ease: "power3.in", rot: 2 });
WG.push(tl, WG.world(st), w(135.9), 2.5, { scale: 1.035, origin: "60% 30%", svgOrigin: "1150 320" });
