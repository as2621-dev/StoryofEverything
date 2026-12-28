// p14: John Harrison in his workshop, and the first sea clock he finished. The clock is drawn to the scale of the bench; the camera goes to it
const sc = GPS.open(PART, { date: "", theme: "navy", active: 1 }), st = sc.st, tl = sc.tl, G0 = sc.world(-1, B + 1), tJ = W(14, "john harrison"), tT = W(14, "taught himself"), tI = W(14, "in 1735"), tF = W(14, "his first"), tC = W(14, "sea clock"), R = S("g", null, G0), CB = GPS.cabin(R, { wx: -4000, floor: 930 }), ON = CB.on;
V4.pic(ON, "tool-board", { w: 800, ax: 0.5, ay: 0 }).at(1090, 112); S("ellipse", { cx: 1250, cy: 962, rx: 620, ry: 20, fill: "#1B2A33", opacity: 0.28 }, ON); const bench = V4.pic(ON, "bench", { w: 1200, ax: 0.5, ay: 0.975 }).at(1250, 970), sh = S("ellipse", { cx: 1180, cy: 621, rx: 236, ry: 9, fill: "#1B2A33", opacity: 0.3 }, ON), h1 = GPS.h1(ON, 470);
const por = Kit.portrait(st, { src: "assets/portraits/harrison.jpg", name: "John Harrison", role: "Carpenter", x: 370, y: 440, w: 390, seed: 8, fit: "xMidYMin slice" }); por.plate.querySelector(".kit-plate-name").style.fontSize = "46px"; por.plate.querySelector(".kit-plate-role").style.fontSize = "21px"; st.el.insertBefore(por.el, st.el.querySelector(".kit-vignette")); por.in(tl, sc.T(tJ - 0.25));
sc.date(tI, "1735");
sc.on((t) => {
  CB.roll(0, t); const l = E.out3(clamp((t - tF + 0.1) / 0.7, 0, 1)), z = 1 + 0.03 * seg(t, A, tI, E.sine) + 0.72 * seg(t, tF - 0.2, tC + 0.75, E.io2), X = mix(960, 1276, seg(t, tF - 0.2, tC + 0.75, E.io2)), Y = mix(600, 640, seg(t, tF - 0.2, tC + 0.75, E.io2)), px = mix(960, 1180, seg(t, tF - 0.2, tC + 0.75, E.io2)), py = mix(600, 498, seg(t, tF - 0.2, tC + 0.75, E.io2));
  R.setAttribute("transform", `translate(${f2(X)},${f2(Y)}) scale(${z.toFixed(4)}) translate(${f2(-px)},${f2(-py)})`); h1.at(1180, 622 - 60 * (1 - l), { o: clamp((t - tF + 0.1) / 0.15, 0, 1), s: 0.94 + 0.06 * l }).paint(t, 600 + t); V4.op(sh, 0.3 * l); tT; bench;
}, -1, B + 1);
GPS.lit(sc, 1); // cut v3 (notes of 2026-12-28): the chapter's own icon, the clock, stays lit
sc.done();
