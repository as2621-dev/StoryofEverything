/* ep-008: Mars and what comes after it. window.FAR, load after h8/peak.js. Everything is a pure function of the time that is given to it.
 *   FAR.disc(parent, R, colour)               a round window in a paper rim: .in (0, 0 = its middle), .at(x, y, q)
 *   FAR.suck(parent, {n, keep, cx, cy, rx, ry, floor, out: [x, y], r, seed}).paint(t, p, a)    dots of air in a room; p 0..1: one after the other is pumped out at out, keep of them stay
 *   FAR.dots(parent, {n, x0, x1, y0, y1, r, seed, color}).paint(t, count, a)                   a few dots of air that float
 *   FAR.bits(parent, {n, seed, w}).paint(t - t0, x, y, ground)                                 pieces of blades that fly off and lie down
 *   FAR.rover(parent, W).at(x, y).paint(way)  the robot car on turning wheels; 0, 0 = the middle of its wheels on the ground
 *   FAR.ghost(parent, W, colour)              the Mars helicopter in dashes; 0, 0 = its feet
 *   FAR.lying(x, y, W, a)                     the place and tilt of a machine that falls over on its right foot: a = 0..1 -> [x, y, r]
 *   FAR.sheet(parent, w, h, n).paint(u)       a sheet of paper, n lines of writing appear 0..1; .g
 *   FAR.scraps(parent, n, seed).paint(t - t0, x, y, ground)    torn paper that falls
 *   FAR.stick(parent, w).at(x, y).paint(deg)  two hands with the joystick
 *   FAR.sat(...)                              Saturn: .at(x, y, {s, r}) */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, seg = V4.seg, E = V4.E, paper = H8.paper, lift = H8.lift, D2 = Math.PI / 180, NO = 0;
  function uid(parent, k) { return "far-" + k + "-" + V4.stageOf(parent).ctx.id + "-" + (++NO); }

  function disc(parent, R, color, o) {
    o = o || {}; var g = S("g", null, parent), st = V4.stageOf(parent), id = uid(parent, "d"); S("circle", { r: f2(R + (o.b || 11)), fill: paper(parent, "#FBF6E8"), filter: lift(parent) }, g); S("circle", { r: f2(R) }, S("clipPath", { id: id }, st.ctx.defs));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g); S("rect", { x: -R - 4, y: -R - 4, width: 2 * R + 8, height: 2 * R + 8, fill: paper(parent, color || "#D3E3EA") }, c); return { g: g, in: S("g", null, c), R: R, at: function (x, y, q) { this.x = x; this.y = y; xf(g, x, y, q); return this; } };
  }

  function suck(parent, o) {
    o = Object.assign({ n: 120, keep: 2, r: 8, seed: "suck", color: "#A9D3EA" }, o); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent), i, j;
    for (i = 0; i < o.n; i++) { var b = null, bd = -1; for (j = 0; j < 9; j++) { var a = r() * 6.283, q = Math.sqrt(r()), c = [o.cx + o.rx * q * Math.cos(a), o.cy + o.ry * q * Math.sin(a)], m = 1e9; if (o.floor && c[1] > o.floor) c[1] = o.floor - (c[1] - o.floor); P.forEach(function (p) { m = Math.min(m, Math.hypot(p[0] - c[0], p[1] - c[1])); }); if (m > bd) { bd = m; b = c; } } P.push([b[0], b[1], r() * 6.28, r() * 6.28, 0.7 + r(), Math.hypot(b[0] - o.out[0], b[1] - o.out[1]) + 260 * r()]); }
    P.sort(function (a, b) { return a[5] - b[5]; }); if (o.stay) o.stay.forEach(function (s, k) { P[o.n - 1 - k][0] = s[0]; P[o.n - 1 - k][1] = s[1]; });
    P.forEach(function (p) { p.e = S("circle", { r: o.r, fill: o.color }, g); }); var last = o.n - o.keep;
    return { g: g, paint: function (t, p, a) { op(g, a == null ? 1 : a); P.forEach(function (d, i) { var u = i < last ? clamp((p - 0.78 * i / last) / 0.22, 0, 1) : 0, v = Math.pow(u, 2.1), x = d[0] + o.r * Math.sin(t * d[4] * 1.4 + d[2]), y = d[1] + o.r * Math.sin(t * d[4] * 1.1 + d[3]); d.e.setAttribute("cx", f2(mix(x, o.out[0], v))); d.e.setAttribute("cy", f2(mix(y, o.out[1], v) + 26 * Math.sin(Math.PI * v) * Math.sin(d[2]))); op(d.e, u >= 1 ? 0 : 1 - 0.8 * clamp((u - 0.86) / 0.14, 0, 1)); }); return this; } };
  }

  function dots(parent, o) {
    o = Object.assign({ n: 40, r: 9, seed: "dots", color: "#3B7FB2" }, o); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent), i, j;
    for (i = 0; i < o.n; i++) { var b = null, bd = -1; for (j = 0; j < 8; j++) { var c = [mix(o.x0, o.x1, r()), mix(o.y0, o.y1, r())], m = 1e9; P.forEach(function (p) { m = Math.min(m, Math.hypot(p[0] - c[0], p[1] - c[1])); }); if (m > bd) { bd = m; b = c; } } P.push([b[0], b[1], r() * 6.28, r() * 6.28, 0.7 + r(), S("circle", { r: o.r, fill: o.color }, g)]); }
    return { g: g, paint: function (t, cnt, a) { op(g, a == null ? 1 : a); P.forEach(function (d, i) { d[5].setAttribute("cx", f2(d[0] + o.r * 0.9 * Math.sin(t * d[4] * 1.4 + d[2]))); d[5].setAttribute("cy", f2(d[1] + o.r * 0.9 * Math.sin(t * d[4] * 1.1 + d[3]))); op(d[5], clamp((cnt == null ? o.n : cnt) - i, 0, 1)); }); return this; } };
  }

  function bits(parent, o) {
    o = Object.assign({ n: 8, seed: "bits", w: 130, g: 560, color: "#39434A" }, o || {}); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent), i;
    for (i = 0; i < o.n; i++) { var w = o.w * (0.55 + 0.75 * r()), h = o.w * 0.115 * (0.8 + 0.4 * r()), e = S("path", { d: "M" + f2(-w / 2) + "," + f2(-h * 0.2) + " L" + f2(-w * 0.36) + "," + f2(-h / 2) + " L" + f2(w * 0.4) + "," + f2(-h * 0.46) + " L" + f2(w / 2) + "," + f2(h * 0.1) + " L" + f2(w * 0.34) + "," + f2(h / 2) + " L" + f2(-w * 0.42) + "," + f2(h * 0.44) + " Z", fill: paper(parent, i % 3 ? o.color : "#5B656C"), filter: lift(parent) }, g); P.push({ e: e, vx: (i % 2 ? 1 : -1) * (130 + 420 * r()) + (o.vx || 0), vy: -(230 + 300 * r()), sp: (i % 2 ? 1 : -1) * (240 + 420 * r()), end: -9 + 18 * r(), dy: -26 + 70 * r() }); }
    return { g: g, paint: function (u, x, y, ground) { op(g, u > 0 ? 1 : 0); if (u <= 0) return this; P.forEach(function (p) { var yg = ground + p.dy, T = (-p.vy + Math.sqrt(p.vy * p.vy + 2 * o.g * Math.max(1, yg - y))) / o.g, s = Math.min(u, T), X = x + p.vx * s, Y = y + p.vy * s + o.g / 2 * s * s; if (o.x0 != null) { X = clamp(X, o.x0 + 40, o.x1 - 40); } xf(p.e, X, Y, { r: p.end - p.sp * (1 - s / T) }); }); return this; } };
  }

  // the wheels: the round middle of each near wheel is a piece of the same picture that turns. front (a group): the three near wheels are drawn once more in it, so that something can stand between the car and its near wheels
  function rover(parent, W, front) {
    var z = window.V4_SIZES.rover, k = W / z[1], H = z[2] * k, g = S("g", null, parent), st = V4.stageOf(parent), AX = 0.4, AY = 0.985, im = V4.pic(g, "rover", { w: W, ax: AX, ay: AY, shadow: true }), top = front ? S("g", null, front) : g, IMG = { href: "assets/" + z[0], width: f2(W), height: f2(H), preserveAspectRatio: "none" };
    if (front) { var wid = uid(parent, "nw"), cp = S("clipPath", { id: wid }, st.ctx.defs); [[57.5, 528, 54, 62.5, 88, 526, 63, 66], [312, 543.5, 59, 67, 345, 541, 63, 71], [620, 551, 62, 68.5, 653, 548, 63, 71]].forEach(function (q) { [0, 4].forEach(function (j) { S("ellipse", { cx: f2(q[j] * k), cy: f2(q[j + 1] * k), rx: f2(q[j + 2] * k), ry: f2(q[j + 3] * k) }, cp); }); }); S("image", Object.assign({ x: 0, y: 0 }, IMG), S("g", { "clip-path": "url(#" + wid + ")" }, S("g", { transform: "translate(" + f2(-AX * W) + "," + f2(-AY * H) + ")" }, top))); }
    var Q = [[61, 528, 45, 52], [316, 542.5, 48, 55], [623, 550, 51, 56]].map(function (q) {
      var id = uid(parent, "w"), cx = (q[0] - AX * z[1]) * k, cy = (q[1] - AY * z[2]) * k, a = S("g", { transform: "translate(" + f2(cx) + "," + f2(cy) + ") scale(" + q[2] / q[3] + ",1)" }, top); S("circle", { r: f2(q[3] * k) }, S("clipPath", { id: id }, st.ctx.defs)); var b = S("g", null, a), c = S("g", { "clip-path": "url(#" + id + ")" }, b);
      S("image", Object.assign({ x: 0, y: 0, transform: "scale(" + q[3] / q[2] + ",1) translate(" + f2(-q[0] * k) + "," + f2(-q[1] * k) + ")" }, IMG), c); return b; });
    return { g: g, W: W, H: H, k: k, pt: function (u) { return [(u[0] - AX) * W, (u[1] - AY) * H]; }, at: function (x, y, q) { this.x = x; this.y = y; xf(g, x, y, q); if (front) xf(top, x, y, q); return this; }, on: function (u) { var p = this.pt(u); return [this.x + p[0], this.y + p[1]]; }, paint: function (way) { Q.forEach(function (b, i) { b.setAttribute("transform", "rotate(" + f2(way / (62.5 * k) / D2 + 11 * i) + ")"); }); return this; } };
  }

  function ghost(parent, W, color, o) {
    o = o || {}; var g = S("g", null, parent), u = W / 100, d = "M-14,-36 H14 V-19 H-14 Z M0,-36 V-66 M-20,-68 H20 M-67,-63 H67 M-67,-50 H67 M-13,-34 L-47,0 M13,-34 L47,0 M-8,-20 L-25,-3 M8,-20 L25,-3".replace(/-?\d+(\.\d+)?/g, function (n) { return f2(+n * u); });
    S("path", { d: d, stroke: color || H8.RED, "stroke-width": f2(o.w || Math.max(4, 2.5 * u)), "stroke-dasharray": f2(4.2 * u) + " " + f2(4.6 * u), "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" }, g); return { g: g, W: W, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  function lying(x, y, W, a) { var r = 67.5 * a, c = Math.cos(r * D2), s = Math.sin(r * D2), F = 0.46 * W; return [x + F - F * c, y - F * s, r]; }

  // without its blades it falls on: right foot and edge of the panel lie on the floor (109.6 degrees). u 0..1 from the end of lying()
  function slump(x, y, W, u) {
    var a = lying(x, y, W, 1), T = [[0.477, -0.102], [0.276, -0.668], [0.2, -0.638], [0.2, -0.499]], rot = function (p, r) { var c = Math.cos(r * D2), s = Math.sin(r * D2); return [W * (p[0] * c - p[1] * s), W * (p[0] * s + p[1] * c)]; }, r = mix(67.5, 109.6, u), f = a[0] + rot(T[0], 67.5)[0], low = -1e9;
    T.forEach(function (p) { low = Math.max(low, rot(p, r)[1]); }); return [f - rot(T[0], r)[0], mix(a[1], y - low, clamp(u * 4, 0, 1)), r];
  }

  function sheet(parent, w, h, n, o) {
    o = o || {}; var g = S("g", null, parent), r = Kit.rng(o.seed || "speech"), L = [], i, x; S("path", { d: V4.rr(-w / 2, -h / 2, w, h, 5), fill: paper(parent, "#FDFBF3"), filter: lift(parent) }, g);
    for (i = 0; i < n; i++) { var y = -h / 2 + h * (0.13 + 0.8 * i / n), e = i % 4 === 3 ? 0.55 : 0.82 + 0.06 * r(), P = []; for (x = 0; x <= 60; x++) P.push([-w * 0.4 + w * e * x / 60, y + h * 0.008 * Math.sin(x * 1.9 + i) * (0.6 + r())]); L.push([S("path", { stroke: o.ink || "#3A4A66", "stroke-width": f2(w * 0.011), fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g), V4.path(P)]); }
    return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (u) { L.forEach(function (l, i) { var v = clamp(u * n - i, 0, 1); l[0].setAttribute("d", v > 0.02 ? l[1].part(0, l[1].L * v) : "M-9999,0"); }); return this; } };
  }

  function scraps(parent, n, seed, color) {
    var r = Kit.rng(seed || "scraps"), g = S("g", null, parent), P = [], i, j; for (i = 0; i < n; i++) { var q = [], s = 17 + 26 * r(); for (j = 0; j < 5; j++) { var a = (j * 72 + 34 * r()) * D2, k = s * (0.65 + 0.5 * r()); q.push(f2(k * Math.cos(a)) + "," + f2(k * Math.sin(a))); } P.push({ e: S("path", { d: "M" + q.join(" L") + " Z", fill: paper(parent, color || "#FDFBF3"), filter: lift(parent) }, g), vx: -230 + 460 * r(), vy: -(90 + 330 * r()), w: r() * 6.28, sp: -200 + 400 * r(), d: 0.35 * r() }); }
    return { g: g, paint: function (u, x, y) { op(g, u > 0 ? 1 : 0); if (u <= 0) return this; P.forEach(function (p) { var s = Math.max(0, u - p.d); op(p.e, s > 0 ? 1 : 0); var fall = p.vy * s * Math.exp(-1.6 * s) + 190 * s * s / (1 + 0.5 * s); xf(p.e, x + p.vx * (1 - Math.exp(-1.5 * s)) + 26 * Math.sin(s * 5 + p.w), y + fall, { r: p.sp * s, sy: 0.45 + 0.55 * Math.abs(Math.cos(s * 4.5 + p.w)) }); }); return this; } };
  }

  function stick(parent, w) { var a = V4.pic(parent, "joystick", { w: w, ax: 0.02, ay: 0.86, shadow: true }); return { g: a.g, w: w, at: function (x, y) { this.x = x; this.y = y; return this; }, paint: function (deg) { a.at(this.x, this.y, { r: deg }); return this; } }; }

  // a sound that everybody can see: rings that leave a point to one side, for the radio signal
  function beam(parent, color) { var L = [0, 1, 2, 3].map(function () { return S("path", { stroke: color || "#F4C95D", "stroke-width": 9, fill: "none", "stroke-linecap": "round" }, parent); }); return { paint: function (x, y, deg, a) { L.forEach(function (p, i) { var r = 26 + 26 * i; p.setAttribute("d", "M" + H8.arc(x, y, r, deg - 38, deg + 38).map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L")); op(p, a * (1 - 0.2 * i)); }); return this; } }; }

  function saturn(parent, R, kk) { // kk = how wide the rings are open: 0.27 from outside, almost a line from Titan
    kk = kk || 0.27;
    var g = S("g", null, parent), st = V4.stageOf(parent), id = uid(parent, "s"), ring = function (y) { var q = S("g", null, g); [[2.32, 0.2, "#D9C08A"], [1.98, 0.17, "#C4A468"], [1.62, 0.13, "#EAD7A8"]].forEach(function (k) { var a = k[0] * R, b = k[0] * R * kk, a2 = (k[0] - k[1]) * R, b2 = a2 * kk, s = y > 0 ? 0 : 1; S("path", { d: "M" + -a + ",0 A" + a + "," + b + " 0 0 " + s + " " + a + ",0 L" + a2 + ",0 A" + a2 + "," + b2 + " 0 0 " + (1 - s) + " " + -a2 + ",0 Z", fill: paper(parent, k[2]) }, q); }); return q; };
    ring(-1); S("circle", { r: R }, S("clipPath", { id: id }, st.ctx.defs)); S("circle", { r: R, fill: paper(parent, "#E9C98B"), filter: lift(parent) }, g); var c = S("g", { "clip-path": "url(#" + id + ")" }, g); [[-0.62, 0.2, "#D8B071"], [-0.2, 0.16, "#F2DBA6"], [0.14, 0.2, "#CFA264"], [0.55, 0.26, "#DDB87C"]].forEach(function (b) { S("path", { d: "M" + -R + "," + b[0] * R + " Q0," + (b[0] + 0.12) * R + " " + R + "," + b[0] * R + " V" + (b[0] + b[1]) * R + " Q0," + (b[0] + b[1] + 0.12) * R + " " + -R + "," + (b[0] + b[1]) * R + " Z", fill: paper(parent, b[2]) }, c); }); S("path", { d: "M" + 0.1 * R + "," + -R + " C" + 0.75 * R + "," + -0.6 * R + " " + 0.75 * R + "," + 0.6 * R + " " + 0.1 * R + "," + R + " H" + R + " V" + -R + " Z", fill: "#5C3F22", opacity: 0.2 }, c); ring(1);
    return { g: g, R: R, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  window.FAR = { disc: disc, suck: suck, dots: dots, bits: bits, rover: rover, ghost: ghost, lying: lying, slump: slump, sheet: sheet, scraps: scraps, stick: stick, beam: beam, saturn: saturn };
})();
