/* ep-007 chapter 1, final version: the two people on Martinique who carry their ice home, walking. After v8/puppet.js, v8/folk.js and v13/sizes.js (cut by art/cut14.py). Pure functions of the way they went.
 *   FOLK.isleMan(parent, h)    .walk(x, y, way)     an old man with a block of ice under his arm; h: hat to sole; x, y: the ground under his hips
 *   FOLK.isleLady(parent, h)   .walk(x, y, way)     a woman in a long dress: only her shoes come out from under it, and the dress swings with her steps
 *   both: .pt([x, y])          a point of the drawing (parts of the picture) after walk(), in the group it lies in; .stride = the way for two steps */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, TAU = Math.PI * 2, Z = window.V4_SIZES;
  FOLK.isleMan = function (p, h) { return FOLK.legged(p, h, { body: [["isl-man", [0.455, 0.9001]]], top: 604, leg: 427, l1: "isl-leg1", l2: "isl-leg2", a1: [0.3979, 0.1801], b1: [0.7277, 0.8125], a2: [0.2283, 0.1618], b2: [0.4247, 0.7055], heel: [0.3242, 0.9806], toe: [0.9635, 0.8867], an: { r: 0.2, shin: [[1.2, 0.546], [-0.2, 0.964]], shoe: [[-0.2, 0.955], [1.2, 0.537]], under: true }, step: 0.62, sh: 0.2, shx: 0.05, tall: 0.998 }); };
  FOLK.isleLady = function (parent, h) {
    var k = h / 1003, z = Z["isl-woman"], w = z[1] * k, HX = 214, HY = 500, AN = [295, 942], L = (AN[1] - HY) * k, G = PUP.gait(L, [-25 * k, 57 * k], [91 * k, 57 * k], h, L * 0.46), g = S("g", null, parent), id = "isle-" + V4.stageOf(g).ctx.id, defs = V4.stageOf(g).ctx.defs, WY = 412;
    S("ellipse", { rx: f2(h * 0.2), ry: f2(h * 0.02), cx: f2(h * 0.02), fill: "#22303A", opacity: 0.17 }, g);
    var foot = function (d) { var q = S("g", null, g), a = S("g", null, q), b = S("g", null, q), n = Z["isl-shoe" + d], c = d ? "#7F563C" : "#96664A", e = function (v) { return f2(v * k); };
      S("path", { d: "M" + e(-22) + "," + e(4) + " L" + e(-34) + "," + e(-190) + " H" + e(34) + " L" + e(22) + "," + e(4) + " Z", fill: c }, a); [-1, 1].forEach(function (s) { S("path", { d: "M" + e(22 * s) + "," + e(0) + " L" + e(34 * s) + "," + e(-190), stroke: "#3E2A1E", "stroke-width": f2(3 * k), fill: "none" }, a); });
      S("image", { href: "assets/" + n[0], x: e(262 - AN[0]), y: e(931 - AN[1]), width: e(n[1]), height: e(n[2]), preserveAspectRatio: "none" }, b);
      return function (H, F) { var J = PUP.ik(H, F, L / 2, L / 2, 1).J, r = Math.atan2(J[0] - F[0], F[1] - J[1]) * 180 / Math.PI, m = "translate(" + f2(F[0]) + "," + f2(F[1]) + ") rotate("; a.setAttribute("transform", m + f2(r) + ")"); b.setAttribute("transform", m + f2(F[2] * 180 / Math.PI) + ")"); }; };
    var far = foot("-d"), near = foot(""), bd = S("g", null, g), half = function (n, y0, y1) { var c = S("clipPath", { id: id + n }, defs), q = S("g", null, bd); S("rect", { x: f2(-w), y: f2(y0 * k), width: f2(3 * w), height: f2((y1 - y0) * k) }, c); S("image", { href: "assets/" + z[0], x: 0, y: 0, width: f2(w), height: f2(z[2] * k), preserveAspectRatio: "none", "clip-path": "url(#" + id + n + ")" }, q); return q; }, skirt = half("s", WY, 1100); half("t", -20, WY + 1.5);
    return { g: g, h: h, stride: G.stride, walk: function (x, y, way) {
      var ph = way / G.stride, hip = G.hip(ph), H = [0, hip], A = G.foot(ph), C = G.foot(ph + 0.5), sw = 1.5 * Math.sin(TAU * (ph + 0.18)) + 0.7 * Math.sin(2 * TAU * ph), t = Math.tan(sw * Math.PI / 180), r = 0.5 * Math.sin(2 * TAU * ph + 0.5);
      near(H, A); far(H, C); this.at = [x - HX * k, y + hip - HY * k]; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")"); bd.setAttribute("transform", "translate(" + f2(-HX * k) + "," + f2(hip - HY * k) + ") rotate(" + f2(r) + "," + f2(HX * k) + "," + f2(HY * k) + ")"); skirt.setAttribute("transform", "matrix(1,0," + t.toFixed(5) + ",1," + f2(-t * WY * k) + ",0)"); return this; },
      pt: function (v) { return [this.at[0] + v[0] * w, this.at[1] + v[1] * z[2] * k]; } };
  };
})();
