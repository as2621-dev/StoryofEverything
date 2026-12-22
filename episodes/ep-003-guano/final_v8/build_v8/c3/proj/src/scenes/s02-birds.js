// 3a. Seabirds over the three bare rocks; the three species land and are named in turn; century after century the
// white layers build up (hourglass, not a clock) and the flock settles on them.
const isl = WG.islands(st, { x: 960, y: 930, size: 1500, state: "stripped", layers: 3, birds: 60, flyers: 34, flyColor: "flyer", seed: 11 });
isl.fly(tl, w(9.5), 9.2);   // "Millions of seabirds"

const names = [["cormorant", 511, 802, 1.0, "GUANAY CORMORANT", 11.9], ["booby", 1120, 838, 1.0, "PERUVIAN BOOBY", 12.6], ["pelican", 1555, 860, 0.92, "PERUVIAN PELICAN", 13.5]];
const big = names.map(([k, x, y, s, name, t]) => {
  const b = C.bird(st, k, { x, y, scale: s });
  b.place(tl, w(t), { from: "top", dist: 60 });
  const L = C.lbl(st, x, y - (k === "pelican" ? 290 : 240), name, w(t + 0.12), tl, { size: 36 });
  return [b, L];
});
C.gone(tl, w(15.0), big.flat());

// "Century after century": hourglass runs, layers stack on all three rocks, the flock settles on them
const hg = WG.hourglass(st, { x: 1730, y: 430, size: 210, level: 1 });
hg.place(tl, w(15.2), { from: "right" });
hg.run(tl, w(15.5), 4.6, { to: 0 });
isl.addLayer(tl, w(16.0));
isl.addLayer(tl, w(17.2));
isl.addLayer(tl, w(18.2));
isl.settle(tl, w(18.8), 1.4);
