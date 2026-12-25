/* ep-004 v4 effects, all functions of time. window.FX, load after v4.js.
 *   FX.fire(parent, [[x, y, w, h, t0], ...], {out}) .paint(t)      paper flames that grow at t0 and flicker
 *   FX.smoke(parent, {n, color, rise, drift, r0, r1, speed}) .paint(t, x, y, alpha)
 *   FX.burst(parent, {x, y, t, r, colors, from}) .paint(t)          a firework: rises, opens in petals, falls and fades
 *   FX.tint(svg, id, [16 or 20 numbers]) -> filter url             colour matrix (night)
 *   FX.dust(parent, n, color, seed) .paint(t, t0, x, y, spread)     puffs of dust where something lands
 */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, E = V4.E, FX = {};
  function fl(t, s, w, h) {
    var a = Math.sin(t * 7.3 + s * 2.1) * w * 0.22, b = Math.sin(t * 9.1 + s * 3.7) * w * 0.26, k = 0.92 + 0.12 * Math.sin(t * 11.7 + s * 5.3), H = h * k;
    return "M0," + f2(w * 0.08) + " C" + f2(-w) + "," + f2(w * 0.04) + " " + f2(-w * 0.98) + "," + f2(-H * 0.46) + " " + f2(-w * 0.34 + a) + "," + f2(-H * 0.74) + " C" + f2(-w * 0.32 + a * 0.6) + "," + f2(-H * 0.56) + " " + f2(-w * 0.02) + "," + f2(-H * 0.6) + " " + f2(b) + "," + f2(-H) +
      " C" + f2(w * 0.42 + b * 0.4) + "," + f2(-H * 0.74) + " " + f2(w * 0.98) + "," + f2(-H * 0.36) + " 0," + f2(w * 0.08) + " Z";
  }
  FX.fire = function (parent, list, o) {
    o = o || {}; var cols = o.colors || ["#C9482C", "#EA8B3B", "#F9D27A"], st = Kit.filter ? null : null;
    var fs = list.map(function (q, i) { var g = S("g", null, parent); return { q: q, g: g, p: cols.map(function (c) { return S("path", { fill: c }, g); }), i: i }; });
    return { paint: function (t) { fs.forEach(function (f) {
      var q = f.q, k = seg(t, q[4], q[4] + (o.grow || 0.55), E.out3) * (o.out ? 1 - seg(t, o.out, o.out + 0.6) : 1); V4.op(f.g, k > 0.01 ? 1 : 0); if (k <= 0.01) return;
      f.g.setAttribute("transform", "translate(" + f2(q[0]) + "," + f2(q[1]) + ") scale(" + f2(0.5 + 0.5 * k) + "," + (k * (0.94 + 0.08 * Math.sin(t * 5 + f.i))).toFixed(3) + ")");
      f.p.forEach(function (p, j) { p.setAttribute("d", fl(t + j * 0.13, f.i + j, q[2] * [1, 0.66, 0.36][j], q[3] * [1, 0.68, 0.38][j])); });
    }); } };
  };
  // a puff of paper: it opens, then closes to nothing, and is solid all the time (see-through discs look like bubbles)
  FX.puffR = function (u, r0, r1) { return u <= 0 || u >= 1 ? 0 : mix(r0, r1, E.out2(Math.min(1, u / 0.62))) * Math.min(1, u / 0.08) * (u < 0.62 ? 1 : 1 - E.in2((u - 0.62) / 0.38)); };
  FX.smoke = function (parent, o) {
    o = o || {}; var n = o.n || 14, g = S("g", null, parent), hi = S("g", null, g), lo = S("g", null, g), r = Kit.rng(o.seed || "smoke"), cs = [], co = (o.colors || ["#56616B", "#434E58"]).slice().sort(); g.insertBefore(lo, hi); // the darker paper lies behind
    for (var i = 0; i < n; i++) cs.push([S("circle", { fill: co[i % 2] }, i % 2 ? hi : lo), r(), r() * 6]);
    return { g: g, paint: function (t, x, y, alpha) { V4.op(g, alpha); if (alpha <= 0.004) return; cs.forEach(function (c, i) {
      var u = ((t * (o.speed || 0.3) + i / n) % 1 + 1) % 1; c[0].setAttribute("cx", f2(x + u * u * (o.drift == null ? 240 : o.drift) + 0.2 * (o.r1 || 90) * Math.sin(u * 7 + c[2]) + (c[1] - 0.5) * (o.wide || 30))); c[0].setAttribute("cy", f2(y - u * (o.rise || 460))); c[0].setAttribute("r", f2(FX.puffR(u, o.r0 || 16, (o.r1 || 90) * 0.72))); }); } };
  };
  FX.burst = function (parent, o) {
    var g = S("g", null, parent), cols = o.colors || ["#F2C35B", "#FFF1D0"], R = o.r || 200, n = o.n || 18, gl = V4.glow(g, "warm", R * 1.25), tr = S("path", { stroke: cols[1], "stroke-width": 6, "stroke-linecap": "round", fill: "none" }, g), a0 = (o.x * 7 + o.y) % 1;
    var ps = [0, 1, 2].map(function (j) { return S("path", { fill: cols[j % cols.length] }, g); }), ds = S("path", { fill: cols[1] }, g);
    return { paint: function (t) {
      var u = clamp((t - o.t) / 1.7, 0, 1), v = clamp((t - o.t + 0.6) / 0.6, 0, 1), on = t > o.t - 0.6 && u < 1; V4.op(g, on ? 1 : 0); if (!on) return; var y0 = o.from || 1000;
      if (v < 1) { var y1 = mix(y0, o.y, E.out2(v)), y2 = mix(y0, o.y, E.out2(clamp(v - 0.16, 0, 1))); tr.setAttribute("d", "M" + o.x + "," + f2(y1) + " V" + f2(y2)); V4.op(tr, 0.9); ps.forEach(function (p) { V4.op(p, 0); }); V4.op(ds, 0); gl.at(o.x, o.y, 0); return; } V4.op(tr, 0);
      var fall = 70 * u * u, fade = 1 - seg(u, 0.5, 1, E.lin); gl.at(o.x, o.y, (1 - u) * (1 - u) * 0.7, 1);
      ps.forEach(function (p, j) { var q = E.out3(clamp(u * 1.5 - j * 0.07, 0, 1)), r1 = R * [1, 0.72, 0.4][j] * q, r0 = r1 * mix(0.25, 0.8, clamp(u * 1.4, 0, 1)), w = R * 0.042 * (1 - 0.5 * u), d = "", m = j === 2 ? 10 : n; for (var i = 0; i < m; i++) { var a = (i + j * 0.5) / m * Math.PI * 2 + a0, c = Math.cos(a), s = Math.sin(a), dy = fall * (r1 / R); d += "M" + f2(o.x + c * r0) + "," + f2(o.y + s * r0 + dy) + " L" + f2(o.x + c * (r0 * 0.3 + r1 * 0.7) - s * w) + "," + f2(o.y + s * (r0 * 0.3 + r1 * 0.7) + c * w + dy) + " L" + f2(o.x + c * r1) + "," + f2(o.y + s * r1 + dy) + " L" + f2(o.x + c * (r0 * 0.3 + r1 * 0.7) + s * w) + "," + f2(o.y + s * (r0 * 0.3 + r1 * 0.7) - c * w + dy) + " Z"; } p.setAttribute("d", d || "M0,0"); V4.op(p, fade); });
      var q = E.out3(clamp(u * 1.5, 0, 1)), d2 = "", rr = R * 1.12 * q; for (var i = 0; i < n; i++) { var a = i / n * Math.PI * 2 + a0, x = o.x + Math.cos(a) * rr, y = o.y + Math.sin(a) * rr + fall * 1.3, e = R * 0.024; d2 += "M" + f2(x - e) + "," + f2(y) + " a" + f2(e) + "," + f2(e) + " 0 1 0 " + f2(2 * e) + ",0 a" + f2(e) + "," + f2(e) + " 0 1 0 " + f2(-2 * e) + ",0"; } ds.setAttribute("d", d2); V4.op(ds, fade);
    } };
  };
  FX.tint = function (svg, id, m) { var st = svg.ctx ? svg : null, defs = st ? st.ctx.defs : svg; if (!document.getElementById(id)) { var f = S("filter", { id: id, x: "0", y: "0", width: "100%", height: "100%", "color-interpolation-filters": "sRGB" }, defs); S("feColorMatrix", { type: "matrix", values: m.join(" ") }, f); } return "url(#" + id + ")"; };
  FX.NIGHT = [1.12, 0, -0.66, 0, 0, 0.5, 0.56, -0.5, 0, 0, 0, 0, 0.76, 0, 0, 0, 0, 0, 1, 0]; // marble goes grey-blue, lit yellow windows stay warm
  FX.DIM = function (r, g, b) { return [r, 0, 0, 0, 0, 0, g, 0, 0, 0, 0, 0, b, 0, 0, 0, 0, 0, 1, 0]; };
  FX.dust = function (parent, n, color, seed) {
    var g = S("g", null, parent), r = Kit.rng(seed || "dust"), cs = []; for (var i = 0; i < (n || 9); i++) cs.push([S("circle", { fill: color || "#A39E96" }, g), r(), r()]);
    return { paint: function (t, t0, x, y, sp) { var u = clamp((t - t0) / 1.1, 0, 1); V4.op(g, u > 0 && u < 1 ? 1 : 0); if (u <= 0 || u >= 1) return; cs.forEach(function (c, i) { var a = Math.PI * (1 + (i + 0.5) / cs.length), k = E.out3(u) * (0.6 + 0.6 * c[1]); c[0].setAttribute("cx", f2(x + Math.cos(a) * sp * k)); c[0].setAttribute("cy", f2(y + Math.sin(a) * sp * 0.5 * k)); c[0].setAttribute("r", f2(FX.puffR(u, sp * (0.05 + 0.07 * c[2]), sp * (0.11 + 0.13 * c[2])))); }); } };
  };
  window.FX = FX;
})();
