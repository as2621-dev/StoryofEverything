// 3a. Cream. A paper sky packed with locked N≡N pairs, "AIR · ≈78% NITROGEN"; a wheat stalk reaches up and cannot
// take them. Holds through the 2 s pause.
const sky = C.cut(st, [{ rect: [-880, -250, 1760, 500, 8], fill: P.day[0] }], { x: 960, y: 420, parent: st.svg });
sky.place(tl, w(50.7), { from: "top" });
const air = WG.air(st, { x: 960, y: 410, w: 1620, h: 400, n: 12, pairSize: 66, seed: 21 });
air.place(tl, w(51.0), { from: "top" });
air.drift(tl, w(51.2), 7.1, 6);
C.lbl(st, 700, 740, "AIR · ≈78% NITROGEN", w(52.3), tl, { size: 46 });
// "locked in tight chemical pairs": a few pairs pulse
[1, 4, 8, 11].forEach((i, k) => {
  const p = air.pairs[i]; if (!p) return;
  tl.fromTo(p.art, { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.22, duration: 0.22, ease: "power2.out", yoyo: true, repeat: 1, transformOrigin: "50% 50%", immediateRender: false }, w(53.6 + k * 0.15));
});
const wheat = WG.icon(st, "wheat", { x: 1440, y: 900, size: 380 });
wheat.place(tl, w(55.3), { from: "bottom" });
wheat.moveTo(tl, w(56.0), { y: 840, rotate: 3 }, 0.45, "power2.out");
wheat.moveTo(tl, w(56.7), { y: 905, rotate: -2 }, 0.6, "power2.inOut");
