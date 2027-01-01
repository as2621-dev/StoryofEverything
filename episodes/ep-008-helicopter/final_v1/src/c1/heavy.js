// p10: a fan is far too heavy to lift itself; the bat weighs almost nothing, so it flies
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), L = GPS.half(G0, -30, 960, "right"), R = GPS.half(G0, 960, 1950, "none"); G0.appendChild(L.g); PLACE.plain(st, L.in, { c: "#DDE3D2", x0: -40, x1: 960 }); S("rect", { x: -40, y: -40, width: 1000, height: 92, fill: H8.paper(L.in, "#F4EFE0"), filter: H8.lift(L.in) }, L.in); PLACE.dunes(st, R.in, { x0: 950, x1: 1960, y: 930 });
const t1 = W(10, "far too heavy"), t2 = W(10, "itself"), t3 = W(10, "but the bat"), t4 = W(10, "almost nothing"), t5 = W(10, "it flew"), X1 = 470, X2 = 1440, fn = PLACE.fan(L.in, 380, 250), ty = H8.toy(R.in, 330), sh = H8.shade(R.in);
const arr = (p, x, y0, y1, c, w) => H8.bow(p, [[x, y0], [x, y1]], { w, color: c }), u1 = arr(L.in, X1, 215, 120, H8.RED, 20), d1 = arr(L.in, X1, 350, 800, "#4B5963", 40), u2 = arr(R.in, X2 - 185, 640, 440, H8.RED, 24), d2 = arr(R.in, X2 + 175, 700, 775, "#4B5963", 14), g1 = V4.tag(L.in, "its weight", { size: 60 }), g2 = V4.tag(R.in, "its weight", { size: 48 });
const tn = H8.turns([[A, 1.2], [B, 1.2]]), tb = H8.turns([[t3 - 0.1, 0.4], [t4, 2.6], [B, 3.1]]);
sc.on((t) => {
  const tug = 3.5 * Math.sin(t * 23) * win(t, t1, t2 + 0.6, 0.3, 0.3); fn.at(X1 + tug, 50).paint(tn(t), 1.5); u1.draw(seg(t, A + 0.1, A + 0.6)); d1.draw(seg(t, t1 - 0.1, t1 + 0.6, E.io2)); const l = land(t, t1 + 0.35); g1.at(X1 + 250, 640, { s: l.s, o: l.o });
  const rise = 360 * seg(t, t5 - 0.25, B + 0.4, E.in2) + 40 * seg(t, t3, t4), y = 690 - rise; sh.at(X2, 935, 130 * (1 - rise / 900), 0.2 * (1 - rise / 700), 15); ty.at(X2, y + 5 * Math.sin(t * 5), { r: 3 * Math.sin(t * 2.3) }).paint(tb(t), { v: tb.v(t), wind: 1 - 0.3 * seg(t, t3, B) });
  const o = 1 - seg(t, t5 - 0.3, t5); [u2, d2].forEach((e) => e.g.setAttribute("transform", `translate(0,${f2(y - 690)})`)); u2.draw(seg(t, t3, t3 + 0.5)); d2.draw(seg(t, t4 - 0.1, t4 + 0.3)); const m = land(t, t4 + 0.1); g2.at(X2 + 330, 760 + y - 690, { s: m.s, o: m.o * o });
}, -1, B + 1);
sc.done();
