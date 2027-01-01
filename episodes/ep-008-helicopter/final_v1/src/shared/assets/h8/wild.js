/* ep-008, chapter three, second half. window.WILD, load after h8/storm.js.
 *   WILD.car(parent, w, { color })      a small car, nose to the right; 0, 0 = the ground under its middle
 *   WILD.clock(parent, R).at().paint(minutes)   a clock; the minutes that have passed are filled
 *   WILD.flag(parent, h).at().paint(t, wind)    a flag; wind 0 = it hangs down
 *   WILD.bush(parent, x, y, s, seed)    a low thorn bush     WILD.stones(parent, x, y, w, seed)   rocks on the ground
 *   WILD.sling(parent, W)      the blue helicopter with the rhino on its line. .at(x, y, q).paint(turn, q).rhino(x, y, q)  x, y = the knot over the feet */
(function () {
  "use strict";
  var C = V4.C, S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, paper = H8.paper, lift = H8.lift, D2 = Math.PI / 180;
  function car(parent, w, o) {
    o = Object.assign({ color: "#D9A441", dark: "#B98530" }, o || {}); var g = S("g", null, parent), k = S("g", { transform: "translate(" + f2(-w / 2) + ",0) scale(" + f2(w) / 100 + ")" }, g), b = S("g", { filter: lift(parent) }, k), P = function (d, f, p, x) { return S("path", Object.assign({ d: d, fill: f }, x || {}), p || k); };
    P("M3,-8 C2,-20 6,-24 15,-26 C23,-37 31,-42.5 47,-42.5 C62,-42.5 70,-37 79,-27 C91,-25 98,-21 98,-11 V-8 Z", paper(parent, o.color), b); P("M3.4,-13 H97.8 V-8 H3 Z", o.dark);
    P("M22.5,-26.5 C28,-34.5 34,-38.6 45,-38.8 V-26.5 Z", "#CFE2EA"); P("M48.5,-38.8 C60,-38.6 66,-34.5 73.5,-26.5 H48.5 Z", "#CFE2EA"); P("M46.7,-26 V-10 M74,-26 C75,-20 73,-14 70,-12", "none", k, { stroke: o.dark, "stroke-width": 0.9 }); P("M51,-22.5 H56.5", "none", k, { stroke: "#7D5A22", "stroke-width": 1.4, "stroke-linecap": "round" });
    P("M91,-22.6 C95,-21.6 97,-19.6 97.6,-17 H92 Z", "#FBF0C4"); P("M4,-22.5 L8.5,-23.6 V-17.5 H3.4 Z", "#A5402C");
    [21, 78].forEach(function (x) { P("M" + (x - 11) + ",-8 A11,11 0 0 1 " + (x + 11) + ",-8 Z", "#4A3C28"); S("circle", { cx: x, cy: -8.6, r: 8.6, fill: "#2F3437" }, k); S("circle", { cx: x, cy: -8.6, r: 4.8, fill: "#C9CFD2" }, k); S("circle", { cx: x, cy: -8.6, r: 1.6, fill: "#6D777E" }, k); });
    return { g: g, w: w, h: w * 0.425, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  function clock(parent, R) {
    var g = S("g", null, parent), i, d = ""; S("circle", { r: R + R * 0.09, fill: paper(parent, "#4B565E"), filter: lift(parent) }, g); S("circle", { r: R, fill: paper(parent, "#FBF6E8") }, g); var sec = S("path", { fill: C.red, opacity: 0.3 }, g);
    for (i = 0; i < 12; i++) { var a = i * 30 * D2, r = i % 3 ? 0.86 : 0.78; d += "M" + f2(R * 0.93 * Math.sin(a)) + "," + f2(-R * 0.93 * Math.cos(a)) + " L" + f2(R * r * Math.sin(a)) + "," + f2(-R * r * Math.cos(a)) + " "; } S("path", { d: d, stroke: "#3B3F42", "stroke-width": f2(R * 0.05), "stroke-linecap": "round" }, g);
    var hh = S("path", { d: "M0," + f2(R * 0.08) + " V" + f2(-R * 0.5), stroke: "#3B3F42", "stroke-width": f2(R * 0.085), "stroke-linecap": "round" }, g), mh = S("path", { d: "M0," + f2(R * 0.1) + " V" + f2(-R * 0.76), stroke: C.red, "stroke-width": f2(R * 0.06), "stroke-linecap": "round" }, g); S("circle", { r: f2(R * 0.07), fill: "#3B3F42" }, g);
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (m, h0) { var a = m * 6 * D2, r = R * 0.74; mh.setAttribute("transform", "rotate(" + f2(m * 6) + ")"); hh.setAttribute("transform", "rotate(" + f2((h0 == null ? 270 : h0) + m / 2) + ")"); sec.setAttribute("d", m > 0.05 ? "M0,0 V" + f2(-r) + " A" + f2(r) + "," + f2(r) + " 0 " + (m > 30 ? 1 : 0) + " 1 " + f2(r * Math.sin(a)) + "," + f2(-r * Math.cos(a)) + " Z" : "M0,0"); return this; } };
  }
  function flag(parent, h) {
    var g = S("g", null, parent); S("path", { d: "M0,0 V" + -h, stroke: "#8A6A4A", "stroke-width": f2(h * 0.026), "stroke-linecap": "round" }, g); S("circle", { cy: -h, r: f2(h * 0.022), fill: "#C9A25C" }, g); var c = S("path", { fill: paper(parent, "#C9583C"), filter: lift(parent) }, g), e = S("path", { fill: "none", stroke: "#A8442C", "stroke-width": f2(h * 0.008), opacity: 0.6 }, g);
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (t, w) { // the cloth: a strip that hangs down (wind 0) or flies out (wind 1)
      var A = [], B = [], F = [], L = h * 0.4, H = h * 0.23, i, n = 12; w = w || 0; for (i = 0; i <= n; i++) { var u = i / n, x = L * u * mix(0.2, 0.98, w) + h * 0.014 * Math.sin(u * 9 + t * 1.3) * (1 - w), y = -h * 0.96 + L * u * mix(0.62, 0.06, w) + h * 0.03 * w * Math.sin(u * 7 - t * 9) * u; A.push([x, y]); B.unshift([x * mix(0.72, 1, w) + h * 0.01 * Math.sin(u * 6 + t), y + H * mix(1 - 0.12 * u, 1, w)]); if (i % 3 === 1) F.push("M" + f2(x) + "," + f2(y + H * 0.08) + " L" + f2(x * mix(0.72, 1, w)) + "," + f2(y + H * 0.85)); }
      c.setAttribute("d", V4.toD(A) + " L" + B.map(function (p) { return f2(p[0]) + "," + f2(p[1]); }).join(" L") + " Z"); e.setAttribute("d", F.join(" ")); return this; } };
  }
  function bush(parent, x, y, s, seed) { var r = Kit.rng("bush" + (seed == null ? x : seed)), g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")", filter: lift(parent) }, parent), i; for (i = 0; i < 5; i++) { var u = (i - 2) / 2; S("ellipse", { cx: f2(u * s * 0.42), cy: f2(-s * (0.2 + 0.1 * (1 - Math.abs(u))) - s * 0.06 * r()), rx: f2(s * (0.2 + 0.07 * r())), ry: f2(s * (0.19 + 0.08 * r())), fill: paper(parent, i % 2 ? "#8A9A5B" : "#76874C") }, g); } return g; }
  function stones(parent, x, y, w, seed) { var r = Kit.rng("st" + (seed == null ? x : seed)), g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")", filter: lift(parent) }, parent), i, n = 4; for (i = 0; i < n; i++) { var a = w * (0.18 + 0.14 * r()), X = (i / (n - 1) - 0.5) * w * 0.8, H = a * (0.8 + 0.7 * r()); S("path", { d: "M" + f2(X - a) + ",0 L" + f2(X - a * 0.72) + "," + f2(-H * 0.62) + " L" + f2(X - a * 0.1) + "," + f2(-H) + " L" + f2(X + a * 0.6) + "," + f2(-H * 0.7) + " L" + f2(X + a) + ",0 Z", fill: paper(parent, i % 2 ? "#A88B6A" : "#94775A") }, g); } return g; }
  function sling(parent, W, o) {
    o = Object.assign({ rw: 0.4 }, o || {}); var ln = S("path", { stroke: "#2F3437", "stroke-width": f2(Math.max(3, W * 0.005)), fill: "none", "stroke-linecap": "round" }, parent), m = H8.machine(parent, "huey", { w: W, ax: 0.662, ay: 0.5 }), P0 = [0.662, 0.86], rh = V4.pic(parent, "rhino-hang", { w: W * o.rw, ax: 0.412, ay: 0.03, shadow: true });
    return { m: m, W: W, ln: ln, rh: rh, start: function () { return m.on(P0); }, at: function (x, y, q) { m.at(x, y, q); return this; }, paint: function (turn, q) { m.paint(turn, q); return this; }, line: function (x, y, q) { q = q || {}; var a = this.start(); op(ln, q.o == null ? 1 : q.o); ln.setAttribute("d", "M" + f2(a[0]) + "," + f2(a[1]) + " Q" + f2((a[0] + x) / 2 + (q.b || 0)) + "," + f2((a[1] + y) / 2) + " " + f2(x) + "," + f2(y)); return this; }, rhino: function (x, y, q) { rh.at(x, y, q || {}); return this; } };
  }
  window.WILD = { car: car, clock: clock, flag: flag, bush: bush, stones: stones, sling: sling };
})();
