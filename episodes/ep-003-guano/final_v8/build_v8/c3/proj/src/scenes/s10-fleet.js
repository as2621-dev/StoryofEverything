// 3b. Navy. A dense fleet of sailing ships crowds the three white rocks; counter "100+ SHIPS AT ANCHOR". Calm hold.
const back = WG.group(st), mid = WG.group(st), front = WG.group(st);
const isl = WG.islands(st, { parent: mid, x: 960, y: 800, size: 1000, state: "revealed", birds: 48, flyers: 22, seed: 11 });
const row = (parent, n, y, size, x0, x1, t0, t1, seed, skip) => {
  for (let i = 0; i < n; i++) {
    const x = x0 + (x1 - x0) * (i + 0.5) / n + (Kit.hash2(seed, i) - 0.5) * 50;
    if (skip && skip(x)) continue;
    const s = WG.ship(st, { parent, x, y: y + (Kit.hash2(seed + 1, i) - 0.5) * 16, size: size * (0.9 + Kit.hash2(seed + 2, i) * 0.2), load: Kit.hash2(seed + 3, i) < 0.5, seed: seed + i });
    s.place(tl, w(t0 + (t1 - t0) * i / Math.max(1, n - 1)), { from: "bottom", dist: 24, dur: 0.4 });
  }
};
// back row behind the rocks, middle row in front, front row nearest
row(back, 12, 770, 80, 160, 1760, 91.0, 91.8, 50);
mid.parentNode.appendChild(mid);
row(front, 10, 880, 120, 140, 1780, 92.0, 92.8, 60);
row(front, 7, 1000, 160, 140, 1400, 93.0, 93.6, 70);
front.parentNode.appendChild(front);
isl.fly(tl, w(92.4), 4.5);

const num = C.lbl(st, 960, 330, "0", w(92.6), tl, { font: "serif", size: 120, weight: 700, halo: false });
Kit.counter(num.el, 0, 100, { format: (v) => Math.round(v) + (v >= 99.5 ? "+" : ""), tl, at: w(92.7), dur: 0.8, ease: "power2.out" });
C.lbl(st, 960, 405, "SHIPS AT ANCHOR", w(93.3), tl, { size: 42 });
WG.push(tl, WG.world(st), w(93.8), 2.6, { scale: 1.03, origin: "50% 70%", svgOrigin: "960 760" });
