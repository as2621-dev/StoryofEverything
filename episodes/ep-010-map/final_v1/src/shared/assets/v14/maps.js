/* ep-010 "The Map": the clay map, the map of the stars, flat maps and globes. window.MAPS (M in the scenes), load after v7/cold.js. Everything is a pure function of time.
 *   clay(parent, {k})            THE CLAY. Its origin is the middle of the ring of sea (outer radius M.RING = 236). .at(x, y, {s}) .cunei(u) .river(u) .box(u) .name(u) .sea(u, t) .towns(u)
 *                                .tri(i, {line, fill, glow, q, t})   triangle i (0..4): its outline, its paper and picture, its light, its question mark      .mid(i) .tip(i)   points of it
 *   clayStill(parent, {...})     the same with everything on it: n = how many triangles are full
 *   starmap(parent, R)           the round map of the stars: .paint(t, u)   u: how much of it is there      .at(x, y, {s})
 *   stars3(parent, n, seed)      stars in space: .paint(cam)                 cam: {x, y, z, yaw, f, cx, cy, clip}
 *   gores(parent, {n, s, lon0})  the skin of the ball in n strips: .paint(a, b, {from, to, lift}) a: stretched sideways, b: stretched up and down (1, 1 = Mercator)      .P(lon, lat, a, b)
 *   merc(lat)                    how high Mercator draws a latitude (radians)
 *   ringOf(lon, lat)             the coast around a place      africa()      move(ring, from, to)   the same land somewhere else on the ball, same size, same way up
 *   path(ring, P)                an outline through a projection             RIDGE   the mountains in the middle of the oceans      quakes(n)   points along them
 *   spiral(parent, R)            our galaxy from outside                      fans(parent, R)   the map of the galaxies
 *   profile(seed)                the bottom of the sea on the way across the Atlantic: h(u) 0..1                                                                                       */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, E = V4.E, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land, xf = V4.xf, op = V4.op, rr = V4.rr, D2 = Math.PI / 180, TAU = Math.PI * 2;
  var paper = function (el, c) { return Kit.paperFill(V4.stageOf(el).svg, c); }, lift = function (el) { return Kit.filter(V4.stageOf(el).svg, "lift"); }, nid = 0;
  var uid = function (el) { return "mp-" + V4.stageOf(el).ctx.id + "-" + (++nid); }, defs = function (el) { return V4.stageOf(el).ctx.defs; };
  var pol = function (a, r) { return [r * Math.cos(a * D2), r * Math.sin(a * D2)]; };
  // a closed soft line through points
  function soft(p, k) { var n = p.length, d = "M" + f2(p[0][0]) + "," + f2(p[0][1]); k = k || 6; for (var i = 0; i < n; i++) { var a = p[(i + n - 1) % n], b = p[i], c = p[(i + 1) % n], e = p[(i + 2) % n]; d += " C" + f2(b[0] + (c[0] - a[0]) / k) + "," + f2(b[1] + (c[1] - a[1]) / k) + " " + f2(c[0] - (e[0] - b[0]) / k) + "," + f2(c[1] - (e[1] - b[1]) / k) + " " + f2(c[0]) + "," + f2(c[1]); } return d + " Z"; }

  // ------------------------------------------------------------------ the clay map
  var ANG = [-90, -18, 54, 126, 198], RI = 194, RO = 236, RB = 256, RT = 414, HA = 21, COL = ["#F2C14E", "#E8833A", "#8FB35A", "#2F86AD", "#18284A"];
  var T3 = ANG.map(function (a) { return { a: a, p: [pol(a - HA, RB), pol(a, RT), pol(a + HA, RB)], c: pol(a, 303), b: pol(a, RB * Math.cos(HA * D2)) }; });
  var CLAY = { body: "#CDA373", side: "#9C7048", lo: "#7A5030", hi: "#EED3A9" }, RED = { body: "#C4583B", side: "#8E3925", lo: "#5E2113", hi: "#E89A7C" };
  // a line pressed into clay: a dark groove with a lit edge. draw(0..1)
  function groove(parent, d, w, col) {
    var g = S("g", null, parent), at = { d: d, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1000, "stroke-dasharray": "1002 1600" }, q = col || CLAY;
    var hi = S("path", Object.assign({ stroke: q.hi, "stroke-width": f2(w * 0.95), transform: "translate(" + f2(w * 0.34) + "," + f2(w * 0.44) + ")" }, at), g), lo = S("path", Object.assign({ stroke: q.lo, "stroke-width": f2(w) }, at), g);
    return { g: g, draw: function (u, a) { var v = f2(1002 * (1 - clamp(u, 0, 1))); hi.setAttribute("stroke-dashoffset", v); lo.setAttribute("stroke-dashoffset", v); op(g, u <= 0.002 ? 0 : a == null ? 1 : a); return this; } };
  }
  // one wedge as a reed leaves it, its head at 0, 0
  function wedge(x, y, r, k) { var c = Math.cos(r * D2) * k, s = Math.sin(r * D2) * k, P = function (a, b) { return f2(x + a * c - b * s) + "," + f2(y + a * s + b * c); }; return "M" + P(-7, -7) + " L" + P(7, 0) + " L" + P(-7, 7) + " Z M" + P(4, -1.6) + " L" + P(25, -0.4) + " L" + P(25, 0.4) + " L" + P(4, 1.6) + " Z "; }
  // the picture in each full triangle, drawn round 0, 0
  var SIGN = [
    function (g) { V4.draw(g, [{ d: "M-70,34 H70 V80 H-70 Z", fill: "#D99B2B", flat: true }, { d: "M3,34 L52,47 L49,53 L-3,38 Z", fill: "#6E4A1C", flat: true, opacity: 0.75 }, { d: "M-5,-14 H5 V38 H-5 Z", fill: "#7A5231" }]); var s = GPS.sun(g, 15); s.at(-1, -44, { t: 0 }); return s; },
    function (g) { V4.draw(g, [{ circle: [0, 8, 41], fill: "#F4A24B" }, { circle: [0, 8, 33], fill: "#FDEBC9", flat: true }]); var d = "", i, a; for (i = 0; i < 8; i++) { a = i * 45; var p = pol(a + 6, 29), q = pol(a + 39, 29), m = pol(a + 22.5, 6); d += "M" + f2(m[0]) + "," + f2(m[1] + 8) + " L" + f2(p[0]) + "," + f2(p[1] + 8) + " A29,29 0 0 1 " + f2(q[0]) + "," + f2(q[1] + 8) + " Z "; } S("path", { d: d, fill: "#EE8E3C", stroke: "#EE8E3C", "stroke-width": 3, "stroke-linejoin": "round" }, g); },
    function (g) { V4.draw(g, [{ d: "M-80,46 C-40,26 40,26 80,46 V90 H-80 Z", fill: "#6F9446", flat: true }, { d: "M-14,40 V-10 H14 V40 Z", fill: "#EADFC6" }, { d: "M-19,-9 L0,-52 L19,-9 Z", fill: "#B2492F" }, { d: "M-4,16 V4 Q0,-2 4,4 V16 Z", fill: "#4A3B28", flat: true }]); },
    function (g) { V4.draw(g, [{ d: "M-90,58 L-52,22 L-38,34 L-16,-26 L-5,8 L0,24 L5,8 L16,-26 L38,34 L52,22 L90,58 V100 H-90 Z", fill: "#143A54", flat: true }]); S("path", { d: "M-60,-46 q15,-12 30,0 t30,0 t30,0 t30,0", fill: "none", stroke: "#CFE7EE", "stroke-width": 7, "stroke-linecap": "round" }, g); },
    function (g) { var r = Kit.rng("m-sign5"), d = "", i; for (i = 0; i < 26; i++) d += "M" + f2(r() * 170 - 85) + "," + f2(r() * 170 - 85) + "h.01"; S("path", { d: d, stroke: "#F4EFE2", "stroke-width": 5, "stroke-linecap": "round" }, g); S("path", { d: "M0,-40 Q4,-5 38,0 Q4,5 0,40 Q-4,5 -38,0 Q-4,-5 0,-40 Z", fill: "#FFE3A0" }, g); }
  ];
  function clay(parent, o) {
    o = o || {}; var g = S("g", null, parent), q = o.red ? RED : CLAY, r = Kit.rng(o.seed || "clay"), i, d = "", e = "", x, y, full = o.full !== false;
    var PT = [[-588, -446], [-300, -470], [0, -462], [320, -472], [592, -440], [624, -200], [612, 60], [620, 250], [578, 404], [300, 434], [0, 425], [-310, 438], [-582, 400], [-622, 220], [-609, -20], [-624, -240]], body = soft(PT);
    S("path", { d: body, fill: "#0E0A06", opacity: 0.3, transform: "translate(16,44)" }, g); S("path", { d: body, fill: paper(parent, q.side), transform: "translate(0,24)" }, g); S("path", { d: body, fill: paper(parent, q.body), filter: lift(parent) }, g);
    S("path", { d: soft(PT.map(function (p) { return [p[0] * 0.975, p[1] * 0.965 - 3]; })), fill: "none", stroke: q.hi, "stroke-width": 7, "stroke-opacity": 0.4 }, g);
    for (i = 0; i < 230; i++) { x = (r() * 2 - 1) * 575; y = r() * 830 - 435; if (i % 3) d += "M" + f2(x) + "," + f2(y) + "h.01"; else e += "M" + f2(x) + "," + f2(y) + "h.01"; }
    S("path", { d: d, stroke: q.lo, "stroke-width": 4.5, "stroke-linecap": "round", opacity: 0.22 }, g); S("path", { d: e, stroke: q.hi, "stroke-width": 6, "stroke-linecap": "round", opacity: 0.4 }, g);
    S("path", { d: "M-606,150 l44,-16 l22,18 l38,-12 M604,-300 l-40,22 l-14,30 l-30,8 M250,430 l-12,-34 l16,-22", fill: "none", stroke: q.lo, "stroke-width": 3.4, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0.5 }, g);
    // the writing in the two upper corners
    var CU = []; if (o.text !== false) [-1, 1].forEach(function (s) { for (var j = 0; j < 4; j++) for (x = 0; x < 9 - j; x++) { var X = s < 0 ? -556 + x * 43 : 556 - 344 + x * 43 - (s > 0 ? 0 : 0) + j * 43, z = [0, 90, 0, -45, 0, 90][Math.floor(r() * 6)]; CU.push([X + 6 * r(), -408 + j * 41, z]); } });
    CU.sort(function (a, b) { return a[1] - b[1] || a[0] - b[0]; }); var cg = CU.map(function (c) { var h = S("g", null, g), w = wedge(c[0], c[1], c[2], 1.05); S("path", { d: w, fill: q.hi, transform: "translate(1.6,2.2)" }, h); S("path", { d: w, fill: q.lo }, h); return h; });
    // the ring of sea, the river, the city
    var sea = S("path", { d: "M" + -RO + ",0 A" + RO + "," + RO + " 0 1 1 " + RO + ",0 A" + RO + "," + RO + " 0 1 1 " + -RO + ",0 Z M" + -RI + ",0 A" + RI + "," + RI + " 0 1 0 " + RI + ",0 A" + RI + "," + RI + " 0 1 0 " + -RI + ",0 Z", "fill-rule": "evenodd", fill: paper(parent, o.red ? "#D98A6B" : "#6FA3B5") }, g);
    var wv = [0, 1].map(function () { return S("path", { fill: "none", stroke: "#F3F7F4", "stroke-width": 4.5, "stroke-linecap": "round", opacity: 0.75 }, g); });
    var c1 = groove(g, "M0," + -RI + " A" + RI + "," + RI + " 0 1 1 -0.1," + -RI, 9, q), c2 = groove(g, "M0," + -RO + " A" + RO + "," + RO + " 0 1 1 -0.1," + -RO, 9, q);
    var rv = [groove(g, "M-21,-186 C-38,-96 -14,34 -27,170", 8, q), groove(g, "M21,-186 C8,-96 32,34 17,170", 8, q)];
    var bx = S("g", null, g); S("path", { d: "M-108,-134 H108 V-70 H-108 Z", fill: paper(parent, o.red ? "#D06A4B" : "#DDB889") }, bx); var bl = groove(bx, "M-108,-134 H108 V-70 H-108 Z", 8, q), nm = V4.txt(g, o.name || "BABYLON", { y: -88, size: o.nameSize || 35, fill: q.lo, ls: 0.04 });
    var TW = (o.towns || [[-126, -30], [124, -40], [131, 40], [-131, 56], [92, 112], [-92, 128]]).map(function (p) { return groove(g, "M" + (p[0] + 14) + "," + p[1] + " A14,14 0 1 1 " + (p[0] + 13.9) + "," + (p[1] - 0.1), 6.5, q); });
    // the triangles
    var TR = T3.map(function (t, i) {
      var h = S("g", null, g), dd = V4.toD(t.p) + " Z", id = uid(parent); S("path", { d: dd }, S("clipPath", { id: id }, defs(parent)));
      var gl = [30, 16].map(function (w, k) { return S("path", { d: dd, fill: "none", stroke: k ? "#FFE9A8" : "#FFD25E", "stroke-width": w, "stroke-linejoin": "round", opacity: 0 }, h); });
      var hole = S("path", { d: dd, fill: q.lo, opacity: 0.16 }, h), fl = S("g", null, h), cl = S("g", { "clip-path": "url(#" + id + ")" }, fl); S("path", { d: dd, fill: paper(parent, COL[i]) }, cl); var sg = S("g", { transform: "translate(" + f2(t.c[0]) + "," + f2(t.c[1]) + ") scale(0.92)" }, cl); if (!o.red) SIGN[i](sg);
      var ln = groove(h, dd, 9, q), qm = S("g", null, h), qs = [V4.txt(qm, "?", { x: 3, y: 41, size: 118, fill: q.hi }), V4.txt(qm, "?", { x: 0, y: 38, size: 118, fill: q.lo })];
      return { g: h, set: function (z) { z = z || {}; var u = z.line == null ? 1 : z.line, f = clamp(z.fill || 0, 0, 1), k = f >= 1 ? 1 : f <= 0 ? 0 : E.back(f), a = z.glow || 0; ln.draw(u); op(hole, 0.16 * u); op(fl, f > 0.001 ? 1 : 0); if (f > 0) fl.setAttribute("transform", k === 1 ? "" : "translate(" + f2(t.b[0]) + "," + f2(t.b[1]) + ") scale(" + f2(Math.max(0.01, k) * 100) / 100 + ") translate(" + f2(-t.b[0]) + "," + f2(-t.b[1]) + ")");
        var p = 0.72 + 0.28 * Math.sin((z.t || 0) * 3.6); op(gl[0], 0.3 * a * p); op(gl[1], 0.72 * a * p); var l = z.q == null ? 0 : z.q; xf(qm, t.c[0], t.c[1], { s: l <= 0 ? 0.01 : 0.55 + 0.45 * E.back(clamp(l, 0, 1)), o: clamp(l * 4, 0, 1) }); } };
    });
    var api = { g: g, q: q, at: function (X, Y, z) { xf(g, X, Y, z); return api; }, cunei: function (u) { var n = u * cg.length; cg.forEach(function (h, i) { op(h, i < n ? 1 : 0); }); return api; }, river: function (u) { rv[0].draw(u); rv[1].draw(u); return api; }, box: function (u) { op(bx, u > 0.01 ? 1 : 0); bl.draw(u); return api; }, name: function (u) { op(nm.g, u); return api; },
      sea: function (u, t, w) { c1.draw(clamp(u * 1.25, 0, 1)); c2.draw(clamp(u * 1.25 - 0.25, 0, 1)); w = w == null ? seg(u, 0.75, 1) : w; op(sea, 0.8 * w); wv.forEach(function (p, k) { op(p, 0.75 * w); if (w <= 0) return; var s = "", R = k ? 224 : 207, n = 18, j; for (j = 0; j < n; j++) { var a = j * 360 / n + k * 10 + (t || 0) * (k ? -3.4 : 3.4), A = pol(a, R), B = pol(a + 10, R), m = pol(a + 5, R + 11); s += "M" + f2(A[0]) + "," + f2(A[1]) + " Q" + f2(m[0]) + "," + f2(m[1]) + " " + f2(B[0]) + "," + f2(B[1]) + " "; } p.setAttribute("d", s); }); return api; },
      towns: function (u) { TW.forEach(function (w, i) { w.draw(clamp(u * TW.length - i, 0, 1)); }); return api; }, tri: function (i, z) { TR[i].set(z); return api; }, tris: TR, mid: function (i) { return T3[i].c; }, tip: function (i) { return T3[i].p[1]; }, foot: function (i) { return T3[i].b; }, corners: function (i) { return T3[i].p; } };
    api.all = function (t, n, z) { z = z || {}; api.cunei(1).river(1).box(1).name(1).sea(1, t).towns(1); for (var i = 0; i < 5; i++) api.tri(i, Object.assign({ fill: i < n ? 1 : 0, t: t }, z.each ? z.each(i) : {})); return api; };
    return api.all(0, 0);
  }
  // the table under the clay: dark planks
  function table(parent, o) {
    o = o || {}; var g = S("g", null, parent), c = o.color || "#55402E", r = Kit.rng("m-table"), d = "", i, k = "", x; S("rect", { x: -400, y: -400, width: 2720, height: 1900, fill: paper(parent, c) }, g);
    for (i = 0; i < 11; i++) { var y = -330 + i * 172; d += "M-400," + y + " H2320 "; for (x = -300 + 900 * r(); x < 2300; x += 900 + 700 * r()) d += "M" + f2(x) + "," + y + " v172 "; for (var j = 0; j < 5; j++) { x = -300 + 2500 * r(); var yy = y + 26 + 120 * r(), l = 120 + 260 * r(); k += "M" + f2(x) + "," + f2(yy) + " q" + f2(l / 2) + "," + f2(-10 + 20 * r()) + " " + f2(l) + ",0 "; } }
    S("path", { d: k, stroke: "#2A1C10", "stroke-width": 3, fill: "none", opacity: 0.2, "stroke-linecap": "round" }, g); S("path", { d: d, stroke: "#241708", "stroke-width": 5, fill: "none", opacity: 0.42 }, g); return g;
  }
  // the reed: its cut tip at 0, 0, leaning to the right
  function reed(parent, L) {
    var g = S("g", null, parent), q = S("g", { transform: "rotate(32)" }, g); L = L || 520; S("path", { d: "M-6,-4 L10,-30 V" + -L + " H-16 V-24 Z", fill: "#0E0A06", opacity: 0.25, transform: "translate(16,10)" }, q);
    V4.draw(q, [{ d: "M0,0 L15,-34 V" + -L + " H-15 V-22 Z", fill: "#D8B45F" }, { d: "M4,-34 V" + -L + " H15 V-34 Z", fill: "#B48E3F", flat: true }, { d: "M0,0 L15,-34 L-15,-22 Z", fill: "#F1DDA6", flat: true }]); [0.34, 0.68].forEach(function (u) { V4.draw(q, [{ d: rr(-18, -L * u - 6, 36, 12, 5), fill: "#A67F35", flat: true }]); });
    return { g: g, at: function (x, y, z) { xf(g, x, y, z); return this; } };
  }

  // ------------------------------------------------------------------ the map of the stars
  var KINDS = [["#FFF6DC", 1, 0.62], ["#FFF6DC", 1.55, 0.85], ["#FFFFFF", 2.6, 1], ["#FFC98A", 2.1, 0.95], ["#A9CDFB", 2.1, 0.95]];
  function gauss(r) { return (r() + r() + r() + r() - 2) * 1.15; }
  function starmap(parent, R, o) {
    o = o || {}; var g = S("g", null, parent), r = Kit.rng(o.seed || "m-stars"), id = uid(parent), N = o.n || 1500, B = 14, i, b, k, D = [], w0 = R * 0.0052;
    S("circle", { r: f2(R * 1.02), fill: paper(parent, "#F0D9B0"), filter: lift(parent) }, g); S("circle", { r: R, fill: "#0C1230" }, g); S("circle", { r: R }, S("clipPath", { id: id }, defs(parent)));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g), bd = S("g", { transform: "rotate(-17)" }, c), milk = S("g", null, bd);
    [["#5A5C9E", 1.05, 0.3, 0.75], ["#8B7DB0", 0.86, 0.17, 0.6], ["#D7B28E", 0.5, 0.26, 0.55], ["#FFE2B0", 0.24, 0.17, 0.6]].forEach(function (q) { var h = S("g", { transform: "scale(1," + f2(q[2] / q[1] * 100) / 100 + ")", opacity: q[3] }, milk); COLD.halo(h, q[0], R * q[1]).at(0, 0, 1, 1); });
    var ds = ""; for (i = 0; i < 26; i++) { var x = (r() * 2 - 1) * R * 0.8, y = gauss(r) * R * 0.03, a = R * (0.04 + 0.09 * r()), h = R * (0.01 + 0.014 * r()); ds += "M" + f2(x - a) + "," + f2(y) + " Q" + f2(x) + "," + f2(y - h * 2) + " " + f2(x + a) + "," + f2(y + h * 0.4) + " Q" + f2(x) + "," + f2(y + h * 2) + " " + f2(x - a) + "," + f2(y) + " Z "; } S("path", { d: ds, fill: "#0C1230", opacity: 0.5 }, milk);
    for (b = 0; b < B; b++) { D.push(["", "", "", "", ""]); }
    for (i = 0; i < N; i++) { var X, Y; if (r() < 0.72) { X = gauss(r) * R * 0.62; Y = gauss(r) * R * (0.1 + 0.12 * Math.exp(-X * X / (R * R * 0.05))); } else { X = (r() * 2 - 1) * R; Y = (r() * 2 - 1) * R; } if (X * X + Y * Y > R * R * 0.96) continue; k = r(); k = k < 0.6 ? 0 : k < 0.84 ? 1 : k < 0.9 ? 2 : k < 0.96 ? 3 : 4; D[Math.floor(r() * B)][k] += "M" + f2(X) + "," + f2(Y) + "h.01"; }
    var P = []; D.forEach(function (q, j) { q.forEach(function (d, k2) { if (d) P.push([S("path", { d: d, stroke: KINDS[k2][0], "stroke-width": f2(w0 * KINDS[k2][1]), "stroke-linecap": "round", fill: "none" }, bd), j, KINDS[k2][2], r() * 6.28, 1.1 + 1.6 * r()]); }); });
    var api = { g: g, R: R, at: function (x, y, z) { xf(g, x, y, z); return api; }, paint: function (t, u) { u = u == null ? 1 : u; op(milk, seg(u, 0.1, 1)); P.forEach(function (p) { var a = clamp(u * (B + 2) - p[1], 0, 1); op(p[0], a * p[2] * (0.84 + 0.16 * Math.sin(t * p[4] + p[3]))); }); return api; } };
    return api.paint(0, 1);
  }
  // stars in space; cam: where we are, which way we look (yaw), how strong the lens is
  function stars3(parent, o) {
    o = o || {}; var r = Kit.rng(o.seed || "m-stars3"), N = o.n || 1300, L = [], i, g = S("g", null, parent), P = {}; for (i = 0; i < N; i++) { var k = r(), z = r() * (o.depth || 9000); L.push([(r() * 2 - 1) * (o.w || 2600), gauss(r) * (o.h || 760) + (r() < 0.2 ? (r() * 2 - 1) * 1500 : 0), z, k < 0.62 ? 0 : k < 0.8 ? 1 : k < 0.86 ? 2 : k < 0.93 ? 3 : 4, 0.7 + 0.8 * r()]); }
    var SZ = [2.2, 3.2, 4.6, 6.6, 9.5, 14, 20], cols = KINDS.map(function (k) { return k[0]; }); cols.forEach(function (c, ci) { SZ.forEach(function (s, si) { P[ci + "-" + si] = S("path", { stroke: c, "stroke-width": s, "stroke-linecap": "round", fill: "none" }, g); }); });
    return { g: g, paint: function (c) {
      var d = {}, f = c.f || 900, cx = c.cx == null ? 960 : c.cx, cy = c.cy == null ? 540 : c.cy, D = o.depth || 9000, sy = Math.sin(c.yaw || 0), cw = Math.cos(c.yaw || 0), cr = Math.cos(c.roll || 0), sr = Math.sin(c.roll || 0);
      L.forEach(function (p) { var z = p[2] - c.z; z = ((z % D) + D) % D; var x = p[0] - (c.x || 0), y = p[1] - (c.y || 0), X = x * cw - (z - 1200) * sy, Z = x * sy + (z - 1200) * cw + 1200; if (Z < 60) return; var u = f / Z, a = X * u, b = y * u, px = cx + a * cr - b * sr, py = cy + a * sr + b * cr; if (c.clip ? (px - cx) * (px - cx) + (py - cy) * (py - cy) > c.clip * c.clip : px < -20 || px > 1940 || py < -20 || py > 1100) return; var s = clamp(p[4] * 3400 / Z * (KINDS[p[3]][1] * 0.6 + 0.5) * (c.size || 1), 0, 30), si = 0; if (s < 1.1) return; while (si < SZ.length - 1 && SZ[si] < s) si++; var q = p[3] + "-" + si; d[q] = (d[q] || "") + "M" + f2(px) + "," + f2(py) + "h.01"; });
      for (var q in P) { P[q].setAttribute("d", d[q] || "M-99,-99"); } } };
  }

  // ------------------------------------------------------------------ the skin of the ball, flat
  function merc(lat) { return Math.log(Math.tan((45 + clamp(lat, -89, 89) / 2) * D2)); }
  function invMerc(y) { return 2 * Math.atan(Math.exp(y)) / D2 - 90; }
  function polys(res) { var out = []; (V4.landOf(res).features || [V4.landOf(res)]).forEach(function (f) { var g = f.geometry; if (g.type === "Polygon") out.push(g.coordinates); else if (g.type === "MultiPolygon") g.coordinates.forEach(function (c) { out.push(c); }); }); return out; }
  function unwrap(ring) { var o = [ring[0].slice()], i, p, q, l; for (i = 1; i < ring.length; i++) { p = ring[i]; q = o[o.length - 1]; l = p[0]; while (l - q[0] > 180) l -= 360; while (l - q[0] < -180) l += 360; o.push([l, p[1]]); } if (Math.abs(o[o.length - 1][0] - o[0][0]) > 180) { o.push([o[o.length - 1][0], -90]); o.push([o[0][0], -90]); } return o; }
  var LC = {};
  // all land as rings cut to a box of longitudes and latitudes
  function landIn(res, w, e, s, n, st, min) {
    var k = [res, w, e, s, n, st, min].join(); if (LC[k]) return LC[k]; var L = []; polys(res).forEach(function (p) { p.forEach(function (r0) { var rg = unwrap(r0), a = 1e9, b = -1e9; rg.forEach(function (q) { a = Math.min(a, q[0]); b = Math.max(b, q[0]); }); for (var j = -2; j <= 2; j++) { if (b + 360 * j < w || a + 360 * j > e) continue; var q = rg.map(function (v) { return [v[0] + 360 * j, v[1]]; }); q = cutHalf(q, 0, w, 1); if (q.length > 2) q = cutHalf(q, 0, e, -1); if (q.length > 2) q = cutHalf(q, 1, s, 1); if (q.length > 2) q = cutHalf(q, 1, n, -1); if (q.length < 3) continue; if (min) { var x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; q.forEach(function (v) { x0 = Math.min(x0, v[0]); x1 = Math.max(x1, v[0]); y0 = Math.min(y0, v[1]); y1 = Math.max(y1, v[1]); }); if (Math.max(x1 - x0, y1 - y0) < min) continue; } L.push(st ? dense(q, st) : q); } }); }); return (LC[k] = L);
  }
  // a flat world map in Mercator's way (b = 1) or with even steps (b = 0). s: size (its width is 2 pi s), lon0: the middle. .P(lon, lat)  .g  .edge {x0, x1, y0, y1}
  function flat(parent, o) {
    o = Object.assign({ s: 255, lon0: 0, half: 180, lat0: -58, lat1: 83.7, b: 1, res: "110m", sea: "#8FAFBB", land: "#E3D8B6", line: "#FFFDF4", lw: 2, min: 0 }, o || {}); var g = S("g", null, parent), w = o.lon0 - o.half, e = o.lon0 + o.half, Y = function (la) { return -o.s * mix(la * D2, merc(la), o.b); }, P = function (lo, la) { while (lo < w - 1e-6) lo += 360; while (lo > e + 1e-6) lo -= 360; return [o.s * D2 * (lo - o.lon0), Y(la)]; };
    var X0 = -o.s * D2 * o.half, Y0 = Y(o.lat1), Y1 = Y(o.lat0), box = "M" + f2(X0) + "," + f2(Y0) + " H" + f2(-X0) + " V" + f2(Y1) + " H" + f2(X0) + " Z"; S("path", { d: box, fill: paper(parent, o.sea) }, g); var mid = S("g", null, g);
    var d = ""; landIn(o.res, w, e, o.lat0, o.lat1, o.b ? 6 : 0, o.min).forEach(function (r) { r.forEach(function (p, i) { d += (i ? "L" : "M") + f2(o.s * D2 * (p[0] - o.lon0)) + "," + f2(Y(p[1])); }); d += "Z "; }); var id = uid(parent); S("path", { d: box }, S("clipPath", { id: id }, defs(parent))); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), ld = S("path", { d: d, fill: paper(parent, o.land), stroke: o.line, "stroke-width": o.lw, "stroke-linejoin": "round" }, c), top = S("g", { "clip-path": "url(#" + id + ")" }, g);
    return { g: g, P: P, land: ld, mid: mid, top: top, d: d, box: box, edge: { x0: X0, x1: -X0, y0: Y0, y1: Y1 }, at: function (x, y, z) { xf(g, x, y, z); return this; } };
  }
  function cutHalf(ring, ax, v, sg) { // the part of a ring on one side of a line of longitude (ax 0) or latitude (ax 1)
    var o = [], n = ring.length, i; for (i = 0; i < n; i++) { var a = ring[i], b = ring[(i + 1) % n], ia = (a[ax] - v) * sg >= 0, ib = (b[ax] - v) * sg >= 0; if (ia) o.push(a); if (ia !== ib) { var u = (v - a[ax]) / (b[ax] - a[ax]); o.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]); } } return o;
  }
  function dense(ring, st) { var o = [], n = ring.length; ring.forEach(function (a, i) { var b = ring[(i + 1) % n], m = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])) / st)); for (var k = 0; k < m; k++) o.push([a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m]); }); return o; }
  function gores(parent, o) {
    o = Object.assign({ n: 12, s: 260, lon0: 0, lim: 75, res: "110m", sea: "#8FAFBB", land: "#E3D8B6" }, o || {}); var g = S("g", null, parent), W = 360 / o.n, G = [], i;
    for (i = 0; i < o.n; i++) { var w = -180 + i * W, L = []; if (!o.bare) L = landIn(o.res, w, w + W, -o.lim, o.lim, 5, 0); var c = w + W / 2; G.push({ c: c, off: ((c - o.lon0 + 540) % 360) - 180, L: L }); }
    G.sort(function (a, b) { return a.off - b.off; });
    var sh = S("path", { fill: "#1B2A33", opacity: 0.22, transform: "translate(5,9)" }, g), sea = S("path", { fill: paper(parent, o.sea), stroke: o.edge || "#FBF6EA", "stroke-width": o.ew || 3, "stroke-linejoin": "round" }, g), ld = S("path", { fill: paper(parent, o.land), stroke: "#FFFDF4", "stroke-width": 2, "stroke-linejoin": "round" }, g), gr = S("path", { fill: "none", stroke: "#FFFFFF", "stroke-width": 1.6, opacity: o.grid == null ? 0.25 : o.grid }, g);
    // P: a place on the map. a: the strips are pulled wide, b: pulled long by the same amount
    var P = function (lon, lat, a, b, k) { var q = k == null ? G.find(function (e) { return Math.abs(((lon - e.c + 540) % 360) - 180) <= W / 2 + 1e-6; }) : G[k], dl = ((lon - q.c + 540) % 360) - 180; return [o.s * D2 * (q.off + dl * mix(Math.cos(lat * D2), 1, a)), -o.s * mix(lat * D2, merc(lat), b)]; };
    var api = { g: g, P: P, n: o.n, W: 2 * Math.PI * o.s, G: G, at: function (x, y, z) { xf(g, x, y, z); return api; }, paint: function (a, b, z) {
      z = z || {}; var f = z.from || 0, t = z.to == null ? o.n : z.to, ds = "", dl = "", dg = ""; for (var k = 0; k < o.n; k++) { var u = clamp(t - k, 0, 1) - clamp(f - k, 0, 1); if (u <= 0.001) continue; var e = G[k], x0 = o.s * D2 * e.off, X = function (d, lat) { return f2(x0 + o.s * D2 * d * mix(Math.cos(lat * D2), 1, a)); }, Y = function (lat) { return f2(-o.s * mix(lat * D2, merc(lat), b)); }, lat, hw = W / 2, rt = -hw + W * u;
        for (lat = -o.lim; lat <= o.lim; lat += 5) ds += (lat === -o.lim ? "M" : "L") + X(-hw, lat) + "," + Y(lat); for (lat = o.lim; lat >= -o.lim; lat -= 5) ds += "L" + X(rt, lat) + "," + Y(lat); ds += "Z ";
        if (u > 0.999) { e.L.forEach(function (q) { q.forEach(function (p, i) { dl += (i ? "L" : "M") + X(p[0] - e.c, p[1]) + "," + Y(p[1]); }); dl += "Z "; }); if (o.grid !== 0) [-60, -30, 0, 30, 60].forEach(function (v) { dg += "M" + X(-hw, v) + "," + Y(v) + "L" + X(hw, v) + "," + Y(v); }); } }
      sea.setAttribute("d", ds || "M0,0"); sh.setAttribute("d", ds || "M0,0"); ld.setAttribute("d", dl || "M0,0"); gr.setAttribute("d", dg || "M0,0"); if (z.land != null) op(ld, z.land); return api; } };
    return api;
  }
  // coasts
  var RC = {};
  function ringOf(lon, lat, res) { var k = [lon, lat, res].join(); if (RC[k]) return RC[k]; var best = null; polys(res || "50m").forEach(function (p) { if (d3.geoContains({ type: "Polygon", coordinates: p }, [lon, lat])) best = p[0]; }); return (RC[k] = best.slice(0, -1)); }
  function africa() { // the part of the big coast from the Nile delta round the Cape to Suez
    if (RC.af) return RC.af; var R = ringOf(20, 5), n = R.length, near = function (p) { var b = 0, m = 1e9; R.forEach(function (q, i) { var d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d < m) { m = d; b = i; } }); return b; }, a = near([32.6, 31.05]), b = near([32.55, 29.95]), one = [], two = [], i; for (i = a; i !== b; i = (i + 1) % n) one.push(R[i]); one.push(R[b]); for (i = b; i !== a; i = (i + 1) % n) two.push(R[i]); two.push(R[a]); var has = function (L) { return L.some(function (q) { return q[1] < -30; }); }; return (RC.af = has(one) ? one : two);
  }
  function bearing(a, b) { var dl = (b[0] - a[0]) * D2, p = a[1] * D2, q = b[1] * D2; return Math.atan2(Math.sin(dl) * Math.cos(q), Math.cos(p) * Math.sin(q) - Math.sin(p) * Math.cos(q) * Math.cos(dl)); }
  function dest(a, az, d) { var p = a[1] * D2, q = Math.asin(Math.sin(p) * Math.cos(d) + Math.cos(p) * Math.sin(d) * Math.cos(az)), l = a[0] * D2 + Math.atan2(Math.sin(az) * Math.sin(d) * Math.cos(p), Math.cos(d) - Math.sin(p) * Math.sin(q)); return [l / D2, q / D2]; }
  function rel(ring, c) { return ring.map(function (p) { return [bearing(c, p), d3.geoDistance(c, p)]; }); }
  function put(R, c, turn) { return R.map(function (q) { return dest(c, q[0] + (turn || 0) * D2, q[1]); }); }
  function move(ring, a, b, turn) { return put(rel(ring, a), b, turn); }
  function path(ring, P, open) { var d = ""; ring.forEach(function (p, i) { var q = P(p); d += (i ? "L" : "M") + f2(q[0]) + "," + f2(q[1]); }); return d + (open ? "" : " Z"); }

  // the Earth as a ball, radius R, middle at 0, 0. look(lon, lat, roll): what is in the middle, turned by roll degrees (clockwise). known: {c: [lon, lat], r: degrees}: only that part has colours, the rest is white paper
  // .xy(lon, lat) -> [x, y, in front?]   .line(points, {color, w}) -> .paint() after look   .rim(lon, lat) -> angle on the edge
  function ball(parent, R, o) {
    o = Object.assign({ res: "110m", sea: "#7FB0C4", land: "#E3D3A2", white: "#F6F1E4", shade: 0.16 }, o || {}); var g = S("g", null, parent), pr = d3.geoOrthographic().scale(R).translate([0, 0]).clipAngle(90).precision(0.6), pa = d3.geoPath(pr), L = V4.landOf(o.res), id = uid(parent), id2 = uid(parent), lines = [], grat = d3.geoGraticule().step([30, 30])();
    S("circle", { r: R + (o.rim || 0), fill: paper(parent, o.known ? o.white : o.sea), filter: o.flat ? null : lift(parent) }, g); S("circle", { r: R }, S("clipPath", { id: id }, defs(parent))); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), gr = S("path", { fill: "none", stroke: o.known ? "#CFC6AE" : "#FFFFFF", "stroke-width": 1.6, opacity: o.known ? 0.8 : 0.28 }, c), k = c, kc = null, ks = null; if (o.known) { kc = S("path", {}, S("clipPath", { id: id2 }, defs(parent))); k = S("g", { "clip-path": "url(#" + id2 + ")" }, c); ks = S("rect", { x: -R, y: -R, width: 2 * R, height: 2 * R, fill: paper(parent, o.sea) }, k); }
    var ld = S("path", { fill: paper(parent, o.land), stroke: "#FFFDF4", "stroke-width": o.lw || 2, "stroke-linejoin": "round" }, k), ke = o.known ? S("path", { fill: "none", stroke: "#A98C50", "stroke-width": 5, "stroke-dasharray": "2 13", "stroke-linecap": "round" }, c) : null, ov = S("g", null, c), sh = S("path", { fill: "#1B2A33", opacity: o.shade }, c), api;
    api = { g: g, over: ov, R: R, pr: pr, at: function (x, y, z) { xf(g, x, y, z); return api; }, xy: function (lo, la) { var p = pr([lo, la]) || [0, 0], v = d3.geoDistance([lo, la], [-pr.rotate()[0], -pr.rotate()[1]]) < Math.PI / 2; return [p[0], p[1], v]; },
      look: function (lo, la, roll, kr) { pr.rotate([-lo, -la, -(roll || 0)]); ld.setAttribute("d", pa(L) || "M0,0"); gr.setAttribute("d", pa(grat) || "M0,0"); if (o.known) { var q = d3.geoCircle().center(o.known.c).radius(kr == null ? o.known.r : kr)(), dd = pa(q) || "M0,0"; kc.setAttribute("d", dd); ke.setAttribute("d", dd); } var a = (o.light == null ? 135 : o.light) * D2, x = Math.cos(a), y = Math.sin(a); sh.setAttribute("d", "M" + f2(-y * R) + "," + f2(x * R) + " A" + R + "," + R + " 0 0 0 " + f2(y * R) + "," + f2(-x * R) + " A" + f2(R * 1.35) + "," + f2(R * 1.35) + " 0 0 1 " + f2(-y * R) + "," + f2(x * R) + " Z"); lines.forEach(function (l) { l.p.setAttribute("d", pa({ type: "LineString", coordinates: l.L }) || "M0,0"); }); return api; },
      line: function (pts, z) { z = z || {}; var l = { L: pts, p: S("path", { fill: "none", stroke: z.color || "#C9452B", "stroke-width": z.w || 6, "stroke-linecap": "round", "stroke-linejoin": "round", "stroke-dasharray": z.dash || null }, ov) }; lines.push(l); return l; } };
    return api.look(0, 0, 0);
  }

  // the mountains in the middle of the oceans: the main line, then its branches (places rounded)
  var RIDGE = [[[8, 73], [-6, 71], [-17, 67.5], [-19, 65], [-23, 63.4], [-30, 58], [-35, 53.5], [-30, 51], [-28, 45], [-30, 40], [-34, 37], [-42, 30], [-45, 25], [-46, 20], [-46, 15], [-42, 11], [-38, 7], [-32, 3], [-29, 1], [-25, -1], [-14, -2], [-13, -8], [-14, -14], [-13, -22], [-14, -30], [-16, -38], [-12, -44], [-6, -50], [0, -54], [10, -53], [22, -53], [30, -48], [38, -44], [47, -39], [55, -33], [62, -28], [70, -25.5], [78, -36], [88, -42], [100, -48], [115, -50], [130, -50], [140, -52], [152, -60], [160, -63], [172, -64], [185, -65], [200, -62], [215, -57], [230, -55], [242, -50], [247, -40], [248, -30], [247, -22], [250, -12], [255, -5], [258, 3], [256, 10], [254, 18], [251, 23]], [[70, -25.5], [67, -18], [67, -10], [68, -3], [64, 3], [60, 8], [57, 11], [52, 14], [45, 12]]];
  var ATL = RIDGE[0].slice(1, 29);
  function quakes(n, seed, line, sp) { var r = Kit.rng(seed || "m-quake"), L = line || ATL, o = []; for (var i = 0; i < n; i++) { var u = r() * (L.length - 1), k = Math.floor(u), f = u - k; o.push([mix(L[k][0], L[k + 1][0], f) + gauss(r) * (sp || 0.7), mix(L[k][1], L[k + 1][1], f) + gauss(r) * (sp || 0.7), r()]); } return o; }

  // the mountains of the sea on a map: short strokes on both sides, the valley in the middle. w: how wide on the screen
  function ridge(parent, P, o) {
    o = Object.assign({ w: 34, step: 1.1, seed: "m-ridge", rock: "#E9DEC4", dark: "#20445C", valley: "#C9452B", lines: RIDGE, vw: 4 }, o || {}); var g = S("g", null, parent), r = Kit.rng(o.seed), N = 24, H = [], i, A = []; o.lines.forEach(function (L) { var q = [], p, j; for (p = 0; p < L.length - 1; p++) { var n = Math.max(1, Math.round(Math.hypot((L[p + 1][0] - L[p][0]) * Math.cos(L[p][1] * D2), L[p + 1][1] - L[p][1]) / o.step)); for (j = 0; j < n; j++) q.push([mix(L[p][0], L[p + 1][0], j / n) + (r() - 0.5) * 0.9, mix(L[p][1], L[p + 1][1], j / n) + (r() - 0.5) * 0.9]); } q.push(L[L.length - 1]); A.push(q); });
    var tot = A.reduce(function (s, q) { return s + q.length; }, 0), k = 0, lo = [], hi = [], va = [], M0 = []; for (i = 0; i < N; i++) { lo.push(""); hi.push(""); va.push(""); }
    A.forEach(function (q) { var last = null; q.forEach(function (c, j) { var b = Math.min(N - 1, Math.floor(k++ / tot * N)), p = P(c[0], c[1]), n = q[Math.min(q.length - 1, j + 1)], m = q[Math.max(0, j - 1)], a = P(m[0], m[1]), z = P(n[0], n[1]); if (!p || !a || !z || Math.hypot(z[0] - a[0], z[1] - a[1]) > 160) { last = null; return; } var dx = z[0] - a[0], dy = z[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l; [-1, 1].forEach(function (s) { for (var e = 0; e < 3; e++) { var u = 0.16 + 0.84 * Math.pow(r(), 1.4), x = p[0] + s * nx * u * o.w + (r() - 0.5) * 6, y = p[1] + s * ny * u * o.w + (r() - 0.5) * 6, h = o.w * (0.42 - 0.26 * u) * (0.8 + 0.5 * r()), t = "M" + f2(x - h * 0.5) + "," + f2(y + h * 0.4) + " L" + f2(x) + "," + f2(y - h * 0.6) + " L" + f2(x + h * 0.5) + "," + f2(y + h * 0.4) + " Z "; hi[b] += t; lo[b] += "M" + f2(x) + "," + f2(y - h * 0.6) + " L" + f2(x + h * 0.5) + "," + f2(y + h * 0.4) + " L" + f2(x + h * 0.08) + "," + f2(y + h * 0.4) + " Z "; } }); if (last) va[b] += "M" + f2(last[0]) + "," + f2(last[1]) + " L" + f2(p[0]) + "," + f2(p[1]) + " "; last = p; }); });
    var E1 = hi.map(function (d, j) { return [S("path", { d: d || "M0,0", fill: o.rock }, g), S("path", { d: lo[j] || "M0,0", fill: o.dark, opacity: 0.55 }, g)]; }), E2 = va.map(function (d) { return S("path", { d: d || "M0,0", fill: "none", stroke: o.valley, "stroke-width": o.vw, "stroke-linecap": "round" }, g); });
    return { g: g, draw: function (u, v) { v = v == null ? u : v; E1.forEach(function (e, j) { var a = clamp(u * N - j, 0, 1); op(e[0], a); op(e[1], 0.55 * a); }); E2.forEach(function (e, j) { op(e, clamp(v * N - j, 0, 1)); }); return this; } };
  }
  // a cut through the sea floor as a closed shape: x0..x1, the surface at y0, the deepest place at y1
  function floor(seed, x0, x1, y0, y1, o) { o = o || {}; var h = profile(seed, o), n = o.n || 240, p = [], i; for (i = 0; i <= n; i++) p.push([x0 + (x1 - x0) * i / n, y1 - (y1 - y0) * h(i / n)]); return { p: p, h: h, line: V4.toD(p), shape: function (b) { return "M" + f2(x0) + "," + f2(b) + " L" + p.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L") + " L" + f2(x1) + "," + f2(b) + " Z"; }, at: function (u) { return y1 - (y1 - y0) * h(u); } }; }

  // ------------------------------------------------------------------ triangles over a country: corners left and right of a way
  function chain(way, w, seed) { var r = Kit.rng(seed || "m-chain"), L = V4.path(way), n = Math.round(L.L / (w * 0.62)), p = [], i; for (i = 0; i <= n; i++) { var u = i / n, a = L.at(u), b = L.at(Math.min(1, u + 0.01)), c = L.at(Math.max(0, u - 0.01)), dx = b[0] - c[0], dy = b[1] - c[1], l = Math.hypot(dx, dy) || 1, s = (i % 2 ? 1 : -1) * w * (0.42 + 0.14 * r()); p.push([a[0] - dy / l * s + (r() - 0.5) * w * 0.12, a[1] + dx / l * s + (r() - 0.5) * w * 0.12]); } return p; }

  // ------------------------------------------------------------------ galaxies
  // our galaxy from outside. .turn(degrees) .paint(u) u: how much of it is there, from the middle out
  function spiral(parent, R, o) {
    o = o || {}; var g = S("g", null, parent), q = S("g", null, g), r = Kit.rng(o.seed || "m-spiral"), N = o.n || 2300, B = 12, D = [], i, b; for (b = 0; b < B; b++) D.push(["", "", "", ""]);
    COLD.halo(q, "#5A5C9E", R * 1.02).at(0, 0, 0.5, 1); COLD.halo(q, "#FFE2B0", R * 0.4).at(0, 0, 0.75, 1);
    for (i = 0; i < N; i++) { var x, y, k, z = r(), a, d; if (z < 0.17) { x = gauss(r) * R * 0.17; y = gauss(r) * R * 0.055; a = -28 * D2; d = x * Math.cos(a) - y * Math.sin(a); y = x * Math.sin(a) + y * Math.cos(a); x = d; k = r() < 0.5 ? 2 : 1; } else if (z < 0.86) { d = 0.17 + 0.8 * Math.pow(r(), 0.8); var arm = Math.floor(r() * 4), th = Math.log(d / 0.17) / Math.tan(13 * D2) + arm * Math.PI / 2 + (arm % 2 ? 0.1 : 0) - 28 * D2, w = (arm % 2 ? 0.05 : 0.032) * (0.5 + d); x = R * (d * Math.cos(th) + gauss(r) * w); y = R * (d * Math.sin(th) + gauss(r) * w); k = r() < 0.35 ? 3 : r() < 0.7 ? 0 : 1; } else { d = Math.sqrt(r()) * 0.98; a = r() * TAU; x = R * d * Math.cos(a); y = R * d * Math.sin(a); k = 0; } var h = Math.hypot(x, y) / R; if (h > 1) continue; D[Math.min(B - 1, Math.floor(h * B))][k] += "M" + f2(x) + "," + f2(y) + "h.01"; }
    var st = [["#C9CBE8", 0.0052, 0.6], ["#FFF6DC", 0.0068, 0.85], ["#FFCF8E", 0.0085, 0.95], ["#A9CDFB", 0.0078, 0.95]], P = []; D.forEach(function (e, j) { e.forEach(function (d, k) { if (d) P.push([S("path", { d: d, stroke: st[k][0], "stroke-width": f2(R * st[k][1]), "stroke-linecap": "round", fill: "none" }, q), j, st[k][2]]); }); });
    var api = { g: g, R: R, at: function (x, y, z) { xf(g, x, y, z); return api; }, turn: function (a) { q.setAttribute("transform", "rotate(" + f2(a) + ")"); return api; }, paint: function (u) { P.forEach(function (p) { op(p[0], p[2] * clamp(u * (B + 1) - p[1], 0, 1)); }); return api; }, sun: function (a) { var v = (a || 0) * D2 + 1.15; return [R * 0.52 * Math.cos(v), R * 0.52 * Math.sin(v)]; } };
    return api.paint(1);
  }
  // the map of the galaxies: two wide fans that meet where we are. .paint(t, u) u: how far out it has grown
  function fans(parent, R, o) {
    o = o || {}; var g = S("g", null, parent), r = Kit.rng(o.seed || "m-fans"), N = o.n || 2600, B = 16, D = [], i, b, col = ["#9CC8FF", "#BFE0C8", "#FFD79A", "#F6A37E", "#E77FA8"]; for (b = 0; b < B; b++) D.push(["", ""]);
    if (o.disc !== false) { S("circle", { r: f2(R * 1.02), fill: paper(parent, "#F0D9B0"), filter: lift(parent) }, g); S("circle", { r: R, fill: "#0A0B1C" }, g); }
    var kn = []; for (i = 0; i < 150; i++) kn.push([Math.pow(r(), 0.6), (r() * 2 - 1) * 62, r() * 0.06, r() * 180]);
    for (i = 0; i < N; i++) { var s = r() < 0.5 ? -90 : 90, d, a; if (r() < 0.62) { var q = kn[Math.floor(r() * kn.length)], l = (r() * 2 - 1) * q[2] * 1.6; d = q[0] + l * Math.cos(q[3] * D2) + gauss(r) * 0.006; a = q[1] + l * Math.sin(q[3] * D2) * 57 / Math.max(0.2, q[0]) + gauss(r) * 0.5; } else { d = Math.pow(r(), 0.62); a = (r() * 2 - 1) * 64; } if (d < 0.035 || d > 0.985 || Math.abs(a) > 64) continue; var p = pol(s + a, d * R); D[Math.min(B - 1, Math.floor(d * B))][r() < 0.8 ? 0 : 1] += "M" + f2(p[0]) + "," + f2(p[1]) + "h.01"; }
    var ramp = COLD.ramp(col.map(function (c, i) { return [i / (col.length - 1), c]; })), P = []; D.forEach(function (e, j) { e.forEach(function (d2, k) { if (d2) P.push([S("path", { d: d2, stroke: ramp(j / (B - 1)), "stroke-width": f2(R * (k ? 0.0125 : 0.0075)), "stroke-linecap": "round", fill: "none" }, g), j, k ? 1 : 0.8]); }); });
    var api = { g: g, R: R, at: function (x, y, z) { xf(g, x, y, z); return api; }, paint: function (t, u) { P.forEach(function (p) { op(p[0], p[2] * clamp((u == null ? 1 : u) * (B + 1) - p[1], 0, 1) * (0.9 + 0.1 * Math.sin(t * 1.7 + p[1] * 1.3))); }); return api; } };
    return api.paint(0, 1);
  }

  // ------------------------------------------------------------------ the bottom of the sea
  // across the Atlantic from west to east: u 0..1 -> height 0..1 (1 = the surface). In the middle the mountains, and in the middle of them the valley
  function profile(seed, o) {
    o = Object.assign({ valley: 0.2, w: 0.012, top: 0.66 }, o || {}); var r = Kit.rng("m-prof" + seed), W = [], i, m = 0.5 + (o.shift || 0); for (i = 0; i < 9; i++) W.push([14 + 62 * i * (0.8 + 0.4 * r()) / 2, r() * 6.28, 1 / (1 + i * 0.55)]);
    var n = function (u) { var s = 0; W.forEach(function (q) { s += q[2] * Math.sin(u * q[0] + q[1]); }); return s / 3; };
    return function (u) { var d = Math.abs(u - m), rg = Math.pow(clamp(1 - d / 0.27, 0, 1), 1.35), sh = Math.max(Math.exp(-u / 0.028), Math.exp(-(1 - u) / 0.028)), jag = 0.03 + 0.26 * rg, h = 0.1 + (o.top - 0.1) * rg + jag * n(u) * 0.62 + 0.86 * sh; h -= (o.valley + 0.05) * Math.exp(-Math.pow(d / o.w, 2)) * 1.25; return clamp(h, 0.03, 1.02); };
  }

  // ------------------------------------------------------------------ the five chapters: icons (kit pieces, box -56..56)
  var ICON = {
    shadow: function () { return [{ circle: [0, 0, 54], fill: "#F7E3AC" }, { d: "M-50,20 A54,54 0 0 0 50,20 Z", fill: "#DDA93D", flat: true }, { d: "M3,21 L44,30 L38,37 L-3,25 Z", fill: "#5A3F1C", flat: true }, { d: "M-5,-20 H5 V26 H-5 Z", fill: "#7A5231" }, { circle: [-24, -26, 12], fill: "#EFA62E" }]; },
    orange: function () { var L = [{ circle: [0, 4, 48], fill: "#EC8A37" }, { circle: [0, 4, 39], fill: "#FDEBC9", flat: true, solid: true }], d = "", i; for (i = 0; i < 8; i++) { var p = pol(i * 45 + 6, 34), q = pol(i * 45 + 39, 34), m = pol(i * 45 + 22.5, 7); d += "M" + f2(m[0]) + "," + f2(m[1] + 4) + " L" + f2(p[0]) + "," + f2(p[1] + 4) + " L" + f2(q[0]) + "," + f2(q[1] + 4) + " Z "; } L.push({ d: d, fill: "#F09A45", stroke: "#F09A45", sw: 3, flat: true, solid: true }, { d: "M4,-42 C16,-60 36,-58 42,-52 C32,-38 14,-36 4,-42 Z", fill: "#6F9A4E" }); return L; },
    tower: function () { return [{ circle: [0, 0, 54], fill: "#CFE0D2" }, { d: "M-51,18 C-26,8 26,8 51,18 A54,54 0 0 1 -51,18 Z", fill: "#7FA352", flat: true }, { d: "M-46,30 L0,-34 L46,30 Z", stroke: "#C9452B", sw: 6, flat: true }, { d: "M-13,26 V-10 H13 V26 Z", fill: "#EFE4CB" }, { d: "M-18,-9 L0,-46 L18,-9 Z", fill: "#B2492F" }, { d: "M-4,10 V0 Q0,-5 4,0 V10 Z", fill: "#4A3B28", flat: true }]; },
    wave: function () { return [{ circle: [0, 0, 54], fill: "#2F86AD" }, { d: "M-50,20 L-30,6 L-22,14 L-10,-16 L-3,8 L0,18 L3,8 L10,-16 L22,14 L30,6 L50,20 A54,54 0 0 1 -50,20 Z", fill: "#143A54", flat: true }, { d: "M-38,-28 q9.5,-9 19,0 t19,0 t19,0 t19,0", stroke: "#E4F2F5", sw: 6.5, flat: true }]; },
    eye: function () { return [{ circle: [0, 0, 54], fill: "#18284A" }, { d: "M-44,6 Q0,-38 44,6 Q0,46 -44,6 Z", fill: "#FBF6E8" }, { circle: [0, 4, 17], fill: "#2F6E9E", flat: true, solid: true }, { circle: [0, 4, 8.5], fill: "#14202B", flat: true, solid: true }, { circle: [6, -2, 4], fill: "#FFFFFF", flat: true, solid: true }, { d: "M28,-46 Q30,-34 42,-32 Q30,-30 28,-18 Q26,-30 14,-32 Q26,-34 28,-46 Z", fill: "#FFD978", flat: true, solid: true }]; }
  };
  V4.icons = ICON; V4.reasons = [{ icon: ICON.shadow, label: "The shadow" }, { icon: ICON.orange, label: "The orange" }, { icon: ICON.tower, label: "The triangle" }, { icon: ICON.wave, label: "The echo" }, { icon: ICON.eye, label: "The blink" }];

  var MISS = {}, none = { g: null, w: 0, h: 0, at: function () { return this; }, o: function () { return this; } };
  function who(parent, name, o) { if (window.V4_SIZES[name]) { o = Object.assign({}, o || { h: 600 }); if (o.h) delete o.w; var pc = V4.pic(parent, name, o), lg = (window.MAPS_LONG || {})[name]; if (lg && !o.short) { var n = function (k) { return +pc.im.getAttribute(k); }, x0 = n("x"), w0 = n("width"), h0 = n("height"); pc.im.setAttribute("href", "assets/" + lg.f); pc.im.setAttribute("x", f2(x0 - lg.l * w0)); pc.im.setAttribute("width", f2(w0 * (1 + lg.l + lg.r))); pc.im.setAttribute("height", f2(h0 * (1 + lg.b))); } return pc; } if (!MISS[name]) { MISS[name] = 1; console.log("no picture yet: " + name); } o = o || {}; var h = o.h || 300, w = o.w || h * 0.4, g = S("g", null, parent), ax = o.ax == null ? 0.5 : o.ax, ay = o.ay == null ? 0.5 : o.ay; S("rect", { x: f2(-ax * w), y: f2(-ay * h), width: f2(w), height: f2(h), rx: 26, fill: "#C9452B", "fill-opacity": 0.25, stroke: "#C9452B", "stroke-width": 4, "stroke-dasharray": "14 12" }, g); V4.txt(g, name, { x: f2((0.5 - ax) * w), y: f2((0.5 - ay) * h), size: 30, fill: "#7A2313", halo: "#FFFFFF" }); return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, o: function (v) { op(g, v); } }; }

  function bg(parent, name, o) {
    o = o || {}; var g = S("g", null, parent); if (window.V4_SIZES[name]) V4.pic(g, name, { w: o.w || 1990, ax: 0.5, ay: o.ay == null ? 0.5 : o.ay }).at(o.x == null ? 960 : o.x, o.y == null ? 540 : o.y, {}); else { S("rect", { x: -100, y: -100, width: 2120, height: 1300, fill: "#C9BCA0" }, g); S("rect", { x: -100, y: 760, width: 2120, height: 500, fill: "#A8956E" }, g); V4.txt(g, name, { x: 960, y: 120, size: 40, fill: "#7A2313" }); if (!MISS[name]) { MISS[name] = 1; console.log("no picture yet: " + name); } }
    return { g: g, at: function (cx, cy, k) { g.setAttribute("transform", "translate(" + f2(cx * (1 - k)) + "," + f2(cy * (1 - k)) + ") scale(" + (+k).toFixed(4) + ")"); return this; } };
  }
  // rings of sound: n arcs that open by "half" degrees round the direction a (0 = right, 90 = down). .paint(x, y, r, a, o): the first arc has the radius r
  function sound(parent, o) {
    o = Object.assign({ n: 3, gap: 34, w: 12, color: "#FFF6DC", half: 42 }, o || {}); var g = S("g", null, parent), p = [], i; for (i = 0; i < o.n; i++) p.push(S("path", { fill: "none", stroke: o.color, "stroke-width": f2(o.w * (1 - 0.18 * i)), "stroke-linecap": "round" }, g));
    return { g: g, paint: function (x, y, r, a, op_) { p.forEach(function (e, j) { var q = r - j * o.gap, h = Math.min(o.half, 200 / Math.max(1, q) * 57); if (q < 10 || op_ <= 0.004) { op(e, 0); return; } var u = pol(a - h, q), v = pol(a + h, q); e.setAttribute("d", "M" + f2(x + u[0]) + "," + f2(y + u[1]) + " A" + f2(q) + "," + f2(q) + " 0 0 1 " + f2(x + v[0]) + "," + f2(y + v[1])); op(e, op_ * (1 - 0.25 * j)); }); } };
  }
  // a brick wall, its foot in the middle at 0, 0
  function wall(parent, w, h) { var g = S("g", null, parent), d = "", r, c; S("rect", { x: -w / 2, y: -h, width: w, height: h, rx: 4, fill: paper(parent, "#B9684B"), filter: lift(parent) }, g); for (r = 0; r * 44 < h; r++) { d += "M" + -w / 2 + "," + (-h + r * 44) + " H" + w / 2 + " "; for (c = 0; c < 3; c++) { var x = -w / 2 + (c + (r % 2 ? 0.5 : 0)) * w / 2; if (x > -w / 2 + 4 && x < w / 2 - 4) d += "M" + f2(x) + "," + (-h + r * 44) + " v44 "; } } S("path", { d: d, stroke: "#8E4A33", "stroke-width": 5, opacity: 0.7 }, g); S("rect", { x: -w / 2 - 12, y: -h - 26, width: w + 24, height: 34, rx: 5, fill: paper(parent, "#D9B08A"), filter: lift(parent) }, g); return { g: g, at: function (x, y, z) { xf(g, x, y, z); return this; } }; }

  window.MAPS = { bg: bg, sound: sound, wall: wall, ball: ball, flat: flat, landIn: landIn, unwrap: unwrap, cutHalf: cutHalf, dense: dense, ridge: ridge, floor: floor, chain: chain, who: who, RING: RO, RIN: RI, COL: COL, SIGN: SIGN, ANG: ANG, D2: D2, TAU: TAU, paper: paper, lift: lift, uid: uid, defs: defs, pol: pol, soft: soft, gauss: gauss, groove: groove, wedge: wedge, clay: clay, table: table, reed: reed, starmap: starmap, stars3: stars3, merc: merc, invMerc: invMerc, polys: polys, gores: gores, ringOf: ringOf, africa: africa, bearing: bearing, dest: dest, rel: rel, put: put, move: move, path: path, RIDGE: RIDGE, ATL: ATL, quakes: quakes, spiral: spiral, fans: fans, profile: profile, icons: ICON };
})();
