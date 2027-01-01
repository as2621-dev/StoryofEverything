/* ep-007 final version, chapters 1 and 2: a man pushes a row of ice blocks with his hook pole, one after the other falls through the hatch in the roof of the ice car. After v8/folk.js, v11/pond.js and v13/sizes.js (cut by art/cut15.py). Pure functions of time and distance.
 *   FOLK.icer(parent, h, "a"|"b")            .walk(x, y, way, {a, dir})     one man; h: cap to sole; .hook = how far in front of x his hook is, in px
 *   FOLK.icing(parent, h, "a"|"b", {n, w, h, clip})   the man and his n blocks (each w x h); clip: what hides a block that has fallen in
 *        .paint(t, {x, y, d, p, T, a, o})    x: the hatch, y: the floor, d: the side of the hatch he stands on (1: right of it, he looks to the left); p: how many blocks have reached the hatch (-0.5: the first one is half a block away), T(k): when block k falls; a: 0 he stands, 1 he walks */
(function () {
  "use strict";
  var S = V4.S, op = V4.op;
  FOLK.icer = function (p, h, who) { var f = FOLK.legged(p, h, { body: [["icer-" + (who || "a"), [0.1454, 0.6494]]], top: 528, leg: 484, l1: "icer-leg1", l2: "icer-leg2", a1: [0.3819, 0.1941], b1: [0.7743, 0.7993], a2: [0.4188, 0.176], b2: [0.3194, 0.8152], heel: [0.0576, 0.9765], toe: [0.9581, 0.9736], an: { r: 0, shin: [[1.2, 0.8123], [-0.2, 0.8123]], shoe: [[-0.2, 0.7801], [1.2, 0.7801]], under: true }, step: 0.62, sh: 0.27, shx: 0.02, tall: 0.998, legsFront: true, fwd: 0.06 }); f.hook = h * (0.06 + 762 / 1012); return f; };
  FOLK.icing = function (parent, h, who, o) {
    var g = S("g", null, parent), q = S("g", o.clip ? { "clip-path": o.clip } : null, g), L = [], i, man, P = o.w + 3; for (i = 0; i < o.n; i++) L.push(POND.cube(q, o.w, o.h, { dx: o.w * 0.2, dy: o.h * 0.16 })); man = FOLK.icer(g, h, who);
    return { g: g, man: man, pitch: P, paint: function (t, k) {
      if (k.o != null) op(g, k.o); L.forEach(function (b, i) { var v = k.p >= i ? t - k.T(i) : -1; b.at(k.x + k.d * (v > 0 ? 0 : P * (i - k.p)), k.y + (v > 0 ? 1500 * v * v : 0), { o: v < 0.4 ? 1 : 0, r: -k.d * 60 * Math.max(0, v) }); });
      man.walk(k.x + k.d * (P * (o.n - 1 - k.p) + o.w * 0.47 + man.hook), k.y, P * k.p, { a: k.a, dir: -k.d, dip: h * 0.018 }); return this; } };
  };
})();
