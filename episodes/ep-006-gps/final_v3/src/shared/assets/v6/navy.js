/* ep-006 v3, shots 48 to 51: signs and ships of the Navy, a submarine with a mast, a map pin, a tick, a swinging arrow. Load after street.js.
 *   GPS.navy(parent)          the name tag of the Navy with its anchor (the same one in every shot)   .at(x, y, {s, o})
 *   GPS.anchorBadge(parent, r)   the anchor alone
 *   GPS.navyShip(parent, w)   a grey ship w wide, waterline on y   .at(x, y, {r})
 *   GPS.sub(parent, w)        .paint(t, x, y, {mast: 0..1, r}) ; .mast(x, y, u): the tip of the mast ; .hull: half of its height
 *   GPS.pin(parent, color)    a map pin, its tip on x, y ; GPS.tick(parent, r)   a green tick .at(x, y, {u, s, o})
 *   GPS.swing(parent, {w})    an arrow between a near and a far point of one line: .paint(cx, cy, angle, near, far, headNear 0..1, headFar 0..1, grow 0..1, o) */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, xf = V4.xf, op = V4.op, paper = function (p, c) { return Kit.paperFill(V4.stageOf(p).svg, c); }, lift = function (p) { return Kit.filter(V4.stageOf(p).svg, "lift"); }, GOLD = "#E3B34C";
  function anchor(g, k, c) { return S("path", { transform: "scale(" + k + ")", d: "M0,-58 a13,13 0 1 1 0.1,0 M0,-32 V58 M-30,-18 H30 M-54,14 C-50,44 -26,58 0,58 C26,58 50,44 54,14 M-66,28 L-54,10 L-38,24 M66,28 L54,10 L38,24", fill: "none", stroke: c || GOLD, "stroke-width": 13, "stroke-linecap": "round", "stroke-linejoin": "round" }, g); }
  function anchorBadge(parent, r) { var g = S("g", null, parent); S("circle", { r: r, fill: paper(parent, "#24426E"), filter: lift(parent) }, g); S("circle", { r: r * 0.86, fill: "none", stroke: GOLD, "stroke-width": r * 0.07, "stroke-dasharray": f2(r * 0.16) + " " + f2(r * 0.1) }, g); anchor(g, r / 104); return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; } }; }
  function navy(parent) { var g = S("g", null, parent), t = V4.tag(g, "the U.S. Navy", { size: 62, color: "#24426E" }), b = anchorBadge(g, 74); t.at(48, 0, {}); b.at(-228, 0, {}); return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; } }; }
  function navyShip(parent, w) {
    var g = S("g", null, parent), q = S("g", { transform: "scale(" + f2(w / 1000) + ")" }, g), G1 = "#8A979E", G2 = "#A9B4B9", G3 = "#6E7B82";
    S("path", { d: "M-40,-196 V-372 M-78,-330 H-2 M-66,-352 H-14 M250,-150 V-250", stroke: "#5C686E", "stroke-width": 9, "stroke-linecap": "round", fill: "none" }, q);
    V4.draw(q, [{ d: "M96,-176 L104,-262 H168 L176,-176 Z", fill: G3 }, { d: "M98,-236 H174 L172,-254 H102 Z", fill: "#3E484D", flat: true }, { d: "M-168,-176 V-236 H-112 V-276 H26 V-236 H70 V-176 Z", fill: G2 }, { d: "M-250,-104 V-180 H214 V-140 H330 V-104 Z", fill: G1 }, { d: "M-500,-150 L-360,-126 H-270 V-108 H440 V-122 L490,-122 C486,-70 474,-10 452,30 H-430 C-462,-30 -486,-96 -500,-150 Z", fill: G1 }, { d: "M-446,-2 C-440,10 -436,20 -430,30 H452 C458,20 463,10 468,-2 Z", fill: "#7A3A34", flat: true }]);
    var d = "", i; for (i = 0; i < 6; i++) d += V4.rr(-104 + i * 21, -262, 14, 15, 2) + " "; for (i = 0; i < 12; i++) d += V4.rr(-226 + i * 34, -156, 12, 12, 6) + " "; S("path", { d: d, fill: "#33414B" }, q); S("path", { d: "M-486,-108 L-350,-92 H470", stroke: "#C9D1D4", "stroke-width": 5, fill: "none", opacity: 0.7 }, q);
    var ab = anchorBadge(q, 34); ab.at(-370, -62, {}); var bar = S("g", { transform: "translate(-40,-338)" }, q); S("path", { d: "M-46,-12 H46 L38,8 H-38 Z", fill: "#5C686E" }, bar);
    return { g: g, bar: bar, at: function (x, y, a, t) { xf(g, x, y, a); if (t != null) bar.setAttribute("transform", "translate(-40,-338) scale(" + f2(Math.cos(t * 2.2)) + ",1)"); return this; } };
  }
  function sub(parent, w) {
    var g = S("g", null, parent), k = w / 1915, m = S("path", { stroke: "#B9C7CE", "stroke-width": 11, "stroke-linecap": "round", fill: "none" }, g), m2 = S("circle", { r: 11, fill: "#D9E2E6" }, g), p = V4.pic(g, "submarine", { w: w, ax: 0.5, ay: 0.55 }), X = 1392 * k - w / 2, Y0 = (8 - 0.55 * 411) * k;
    return { g: g, X: X, Y0: Y0, w: w, hull: 0.2 * w, paint: function (t, x, y, q) { q = q || {}; var L = (q.L || 190) * (q.mast || 0); xf(g, x, y, { r: q.r || 0, s: q.s == null ? 1 : q.s, o: q.o == null ? 1 : q.o }); p.at(0, 0); m.setAttribute("d", "M" + f2(X) + "," + f2(Y0 + 26) + " V" + f2(Y0 + 20 - L)); m2.setAttribute("cx", f2(X)); m2.setAttribute("cy", f2(Y0 + 18 - L)); op(m, L > 1 ? 1 : 0); op(m2, L > 1 ? 1 : 0); return this; }, tip: function (x, y, q) { var L = (q.L || 190) * (q.mast || 0), s = q.s == null ? 1 : q.s; return [x + X * s, y + (Y0 + 18 - L) * s]; } };
  }
  function pin(parent, c) { var g = S("g", null, parent); S("path", { d: "M0,0 C-10,-30 -44,-58 -44,-96 A44,44 0 1 1 44,-96 C44,-58 10,-30 0,0 Z", fill: paper(parent, c || "#C5392C"), filter: lift(parent) }, g); S("circle", { cx: 0, cy: -96, r: 17, fill: "#FFFDF4" }, g); return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; } }; }
  function tick(parent, r) { var g = S("g", null, parent); S("circle", { r: r, fill: paper(parent, "#4E9A63"), filter: lift(parent) }, g); var p = S("path", { d: "M" + f2(-r * 0.46) + "," + f2(r * 0.04) + " L" + f2(-r * 0.12) + "," + f2(r * 0.38) + " L" + f2(r * 0.5) + "," + f2(-r * 0.34), fill: "none", stroke: "#FFFDF4", "stroke-width": r * 0.24, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1 }, g); return { g: g, at: function (x, y, a) { a = a || {}; xf(g, x, y, a); var u = a.u == null ? 1 : a.u; p.setAttribute("stroke-dasharray", f2(u * 100) / 100 + " 3"); op(p, u > 0.02 ? 1 : 0); return this; } }; }
  function swing(parent, o) {
    o = o || {}; var w = o.w || 26, p = S("path", { fill: paper(parent, o.color || "#E9B949"), filter: lift(parent) }, parent);
    return { p: p, paint: function (cx, cy, a, n, f, hn, hf, u, al) { var c = Math.cos(a), s = Math.sin(a), h = w * 2.5, F = n + (f - n) * 1, st = f + (n - f) * u, q = function (r, d) { return f2(cx + r * c - d * s) + "," + f2(cy + r * s + d * c); }, N = st, d; op(p, (al == null ? 1 : al) * (u > 0.02 ? 1 : 0)); if (u <= 0.02) return this;
      d = "M" + q(N + h * hn, -w / 2) + " L" + q(F - h * hf, -w / 2) + (hf > 0.02 ? " L" + q(F - h * hf, -w * 1.5 * hf) + " L" + q(F, 0) + " L" + q(F - h * hf, w * 1.5 * hf) : "") + " L" + q(F - h * hf, w / 2) + " L" + q(N + h * hn, w / 2) + (hn > 0.02 ? " L" + q(N + h * hn, w * 1.5 * hn) + " L" + q(N, 0) + " L" + q(N + h * hn, -w * 1.5 * hn) : "") + " Z"; p.setAttribute("d", d); return this; } };
  }
  Object.assign(GPS, { anchor: function (parent, k, c) { var g = S("g", null, parent); anchor(g, k, c); return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; } }; }, anchorBadge: anchorBadge, navy: navy, navyShip: navyShip, sub: sub, pin: pin, tick: tick, swing: swing });
})();
