/* ep-004 v4: things in the sky for chapters 6 and 7. window.SPACE, load after fx.js.
 *   sat(parent, w)            the satellite picture in three pieces: .at(x, y, {s, r, o}), .open(u) unfolds the two panels
 *   dish(parent, k)           a big ground dish in paper: .at(x, y, {s, r, o}), .aim(degrees from straight up), .tip → where its signal leaves (after aim/at)
 *   sheets(st, parent, list)  the sky in torn sheets of paper, from the ground up: [[colour, y, phase], ...]; x0, x1, top
 *   limb(st, parent, o)       the edge of the Earth as a big paper disc with land on it: {x, y, r, land: [[a0, a1], ...]}; .on(a, up) → point (a: degrees from the top)
 *   bigStars(parent, seed, n, box)(t)
 *   tv(parent, w)             the television set; .at(x, y, {s}), .screen = a group (origin = middle of the glass, half size .hw × .hh), .snow(t, o)            */
(function () {
  "use strict";
  var V = function () { return window.V4; }, n = 0;
  function sat(parent, w) {
    var S = V4.S, st = V4.stageOf(parent), id = "sp-s" + st.ctx.id + (++n), h = w * 902 / 1741, g = S("g", null, parent), cl = [[-0.02, 0.392], [0.608, 1.02], [0.39, 0.61]].map(function (q, i) { var c = S("clipPath", { id: id + i }, st.ctx.defs); S("rect", { x: (q[0] - 0.5) * w, y: -0.55 * h, width: (q[1] - q[0]) * w, height: 1.1 * h }, c); return "url(#" + id + i + ")"; });
    var P = cl.map(function (u) { var a = S("g", null, g), b = S("g", { "clip-path": u }, a); V4.pic(b, "sat", { w: w, ax: 0.5, ay: 0.5 }).at(0, 0); return a; });
    // the dish under the body is wider than the body: show it with the body
    var c3 = S("clipPath", { id: id + "d" }, st.ctx.defs); S("rect", { x: -0.17 * w, y: 0.2 * h, width: 0.34 * w, height: 0.4 * h }, c3); var dg = S("g", { "clip-path": "url(#" + id + "d)" }, P[2]); V4.pic(dg, "sat", { w: w, ax: 0.5, ay: 0.5 }).at(0, 0);
    var api = { g: g, w: w, h: h, at: function (x, y, q) { V4.xf(g, x, y, q || {}); return api; }, open: function (u) { var k = Math.max(0.001, u), x = 0.11 * w; P[0].setAttribute("transform", "translate(" + (-x) + ",0) scale(" + k.toFixed(4) + ",1) translate(" + x + ",0)"); P[1].setAttribute("transform", "translate(" + x + ",0) scale(" + k.toFixed(4) + ",1) translate(" + (-x) + ",0)"); V4.op(P[0], u > 0.01 ? 1 : 0); V4.op(P[1], u > 0.01 ? 1 : 0); return api; } };
    return api;
  }
  function dish(parent, k) {
    var S = V4.S, g = S("g", null, parent), base = S("g", null, g), head = S("g", null, g); k = k || 1;
    V4.draw(base, [{ d: "M-74,0 L-34,-96 H34 L74,0 Z", fill: "#8E9BA1" }, { d: "M-58,-2 L-22,-92 H-8 L-30,-2 Z", fill: "#A9B4B8", flat: true }, { d: "M-24,-150 H24 V-88 H-24 Z", fill: "#6F7D84" }]);
    V4.draw(head, [{ d: "M-5,-20 L-44,-128 M5,-20 L44,-128", stroke: "#7B888E", sw: 7 }, { d: "M-150,-64 C-112,34 112,34 150,-64 C96,-34 -96,-34 -150,-64 Z", fill: "#D9D6C8" }, { d: "M-150,-64 C-96,-34 96,-34 150,-64 C96,-84 -96,-84 -150,-64 Z", fill: "#F6F2E6", flat: true }, { d: "M-14,-150 H14 L9,-118 H-9 Z", fill: "#C0503B" }]);
    [[-104, -58, 0, -134], [104, -58, 0, -134]].forEach(function (q) { S("path", { d: "M" + q[0] + "," + q[1] + " L" + q[2] + "," + q[3], stroke: "#7B888E", "stroke-width": 7, "stroke-linecap": "round" }, head); });
    var A = 0, X = 0, Y = 0, Z = 1, R = 0, api = { g: g, tip: [0, 0], aim: function (a) { A = a; head.setAttribute("transform", "translate(0,-150) rotate(" + V4.f2(a) + ")"); return api.fix(); }, at: function (x, y, q) { q = q || {}; X = x; Y = y; Z = (q.s == null ? 1 : q.s) * k; R = q.r || 0; V4.xf(g, x, y, { s: Z, r: R, o: q.o }); return api.fix(); },
      fix: function () { var a = A * Math.PI / 180, r = R * Math.PI / 180, lx = 150 * Math.sin(a), ly = -150 - 150 * Math.cos(a); api.tip = [X + Z * (lx * Math.cos(r) - ly * Math.sin(r)), Y + Z * (lx * Math.sin(r) + ly * Math.cos(r))]; return api; } };
    return api.aim(0);
  }
  function sheets(st, parent, list, o) {
    o = o || {}; var x0 = o.x0 == null ? -200 : o.x0, x1 = o.x1 == null ? 2120 : o.x1, top = o.top == null ? -4000 : o.top;
    return list.map(function (q) { var d = "M" + x0 + "," + q[1]; for (var x = x0; x <= x1; x += 50) d += " L" + x + "," + V4.f2(q[1] + 24 * Math.sin(x / 260 + q[2] * 2) + 9 * Math.sin(x / 71 + q[2])); return V4.S("path", { d: d + " V" + top + " H" + x0 + " Z", fill: Kit.paperFill(st.svg, q[0]) }, parent); });
  }
  function limb(st, parent, o) {
    var S = V4.S, f2 = V4.f2, g = S("g", null, parent), R = o.r, on = function (a, up) { var q = a * Math.PI / 180, r = R + (up || 0); return [o.x + r * Math.sin(q), o.y - r * Math.cos(q)]; }, paper = function (c) { return Kit.paperFill(st.svg, c); };
    (o.air || [["#8FC7D6", 0.1, 0.075], ["#8FC7D6", 0.14, 0.045], ["#B5DCE2", 0.2, 0.02]]).forEach(function (q) { S("circle", { cx: o.x, cy: o.y, r: f2(R * (1 + q[2])), fill: q[0], opacity: q[1] }, g); });
    S("circle", { cx: o.x, cy: o.y, r: R, fill: paper(o.sea || "#3E6E84"), filter: Kit.filter(st.svg, "lift") }, g);
    [["#4E8096", 0.985], ["#3A667B", 0.955], ["#315A70", 0.915], ["#294D62", 0.865]].forEach(function (q) { S("circle", { cx: o.x, cy: o.y, r: f2(R * q[1]), fill: paper(q[0]) }, g); });
    (o.land || []).forEach(function (q, i) { [[o.landC || "#A9B884", 10, 0.05, 0], ["#8FA36B", -R * 0.011, 0.034, 1.4], ["#B79B6B", -R * 0.03, 0.02, 2.2]].forEach(function (c, j) { var a0 = q[0] + (q[0] > -80 ? j * 1.1 : 0), a1 = q[1] - (q[1] < 80 ? j * 1.1 : 0), d = "", N = Math.max(8, Math.round((a1 - a0) * 2)), k; for (k = 0; k <= N; k++) { var p = on(V4.mix(a0, a1, k / N), c[1] + (j ? 0 : 5 * Math.sin(k * 0.9 + i) + 3 * Math.sin(k * 2.3))); d += (d ? " L" : "M") + f2(p[0]) + "," + f2(p[1]); } for (k = N; k >= 0; k--) { var u = k / N, e = Math.pow(Math.sin(Math.PI * u), 0.35), p2 = on(V4.mix(a0, a1, u), c[1] - R * c[2] * e * (1 + 0.22 * Math.sin(k * 0.8 + i * 2 + j))); d += " L" + f2(p2[0]) + "," + f2(p2[1]); } S("path", { d: d + " Z", fill: paper(c[0]), filter: j ? null : Kit.filter(st.svg, "lift") }, g); }); });
    return { g: g, on: on };
  }
  function bigStars(parent, seed, N, b) {
    var S = V4.S, f2 = V4.f2, r = Kit.rng(seed), o = []; for (var i = 0; i < N; i++) { var g = S("g", null, parent), k = 5 + 9 * r(), h = k * 0.2; S("path", { d: "M0," + f2(-k) + " L" + f2(h) + "," + f2(-h) + " L" + f2(k) + ",0 L" + f2(h) + "," + f2(h) + " L0," + f2(k) + " L" + f2(-h) + "," + f2(h) + " L" + f2(-k) + ",0 L" + f2(-h) + "," + f2(-h) + " Z", fill: "#EAF2F2" }, g); o.push([g, b[0] + (b[2] - b[0]) * r(), b[1] + (b[3] - b[1]) * r(), r() * 6]); }
    return function (t) { o.forEach(function (q) { V4.xf(q[0], q[1], q[2], { s: 0.85 + 0.25 * Math.sin(t * 1.3 + q[3]), o: 0.75 + 0.25 * Math.sin(t * 1.7 + q[3] * 2) }); }); };
  }
  function tv(parent, w) {
    var S = V4.S, st = V4.stageOf(parent), id = "sp-t" + st.ctx.id + (++n), h = w * 1046 / 896, g = S("g", null, parent), p = V4.pic(g, "tv-set", { w: w, ax: 0.419, ay: 0.505 }); p.at(0, 0);
    var hw = 0.326 * w, hh = 0.222 * h, D = "M" + (-hw * 0.93) + "," + (-hh * 0.94) + " Q0," + (-hh * 1.1) + " " + (hw * 0.93) + "," + (-hh * 0.94) + " Q" + (hw * 1.07) + ",0 " + (hw * 0.93) + "," + (hh * 0.94) + " Q0," + (hh * 1.1) + " " + (-hw * 0.93) + "," + (hh * 0.94) + " Q" + (-hw * 1.07) + ",0 " + (-hw * 0.93) + "," + (-hh * 0.94) + " Z", c = S("clipPath", { id: id }, st.ctx.defs); S("path", { d: D }, c);
    var cg = S("g", { "clip-path": "url(#" + id + ")" }, g), scr = S("g", null, cg), sn = S("g", null, cg), rows = [], r = Kit.rng("tv-snow"), i, j; S("rect", { x: -hw * 1.1, y: -hh * 1.1, width: hw * 2.2, height: hh * 2.2, fill: "#3A444B" }, sn);
    for (i = 0; i < 6; i++) { var d = ""; for (j = 0; j < 210; j++) { var x = (r() * 2.2 - 1.1) * hw, y = (r() * 2.2 - 1.1) * hh, l = w * (0.008 + 0.03 * r()); d += "M" + V4.f2(x) + "," + V4.f2(y) + "h" + V4.f2(l); } rows.push(S("path", { d: d, stroke: i % 2 ? "#DDE4E4" : "#8C989E", "stroke-width": V4.f2(w * 0.0075), opacity: 0.8 }, sn)); }
    var bar = S("rect", { x: -hw * 1.1, y: 0, width: hw * 2.2, height: hh * 0.3, fill: "#DDE4E4", opacity: 0.16 }, sn); S("path", { d: "M" + (-hw * 0.82) + "," + (-hh * 0.1) + " Q" + (-hw * 0.84) + "," + (-hh * 0.86) + " " + (-hw * 0.1) + "," + (-hh * 0.9) + " L" + (-hw * 0.36) + "," + (-hh * 0.72) + " Q" + (-hw * 0.72) + "," + (-hh * 0.62) + " " + (-hw * 0.82) + "," + (-hh * 0.1) + " Z", fill: "#FFFFFF", opacity: 0.13 }, cg);
    return { g: g, w: w, h: h, hw: hw, hh: hh, screen: scr, at: function (x, y, q) { V4.xf(g, x, y, q || {}); }, snow: function (t, o) { V4.op(sn, o); if (o <= 0) return; var f = Math.floor(t * 15); rows.forEach(function (p, i) { p.setAttribute("visibility", (f + i) % 3 === 0 ? "hidden" : "visible"); p.setAttribute("transform", "translate(" + V4.f2(((f * 37 + i * 53) % 40) - 20) + "," + V4.f2(((f * 61 + i * 29) % 44) - 22) + ")"); }); bar.setAttribute("y", V4.f2(-hh * 1.2 + ((t * 0.7) % 1) * hh * 2.4)); } };
  }
  window.SPACE = { sat: sat, dish: dish, sheets: sheets, limb: limb, bigStars: bigStars, tv: tv };
})();
