/* ep-008 "The Helicopter": turning blades, the machines, Leonardo's screw and his page, the air as dots. window.H8, load after v7/cold.js and h8/sizes.js.
 * Everything is a pure function of the time that is given to it, so any frame can be drawn on its own.
 *   H8.turns([[t, turns per second], ...])        -> f(t) = turns so far, f.v(t) = turns per second (linear between the keys)
 *   H8.rotor(parent, {R, n, k, w, shape, pitch, color, under, back}).paint(turn, {v, cone, o})   k: 0 = seen from the side .. 1 = from above; back: the group for the blades behind the shaft
 *   H8.machine(parent, "vs300", {w, ax, ay, flip}).at(x, y, q).paint(turn, {v, cone})            a picture without blades and the blades that turn on its shafts; .pt([u, v]) a place of the picture (parts of its size) from its anchor
 *   H8.toy(parent, h).at().paint(turn, {v, wind})      the bat: cork, bamboo, a rubber band, two paper screws
 *   H8.screw(parent, {R, R1, pitch, N, k}).paint(turn)  the paper screw; 0, 0 = the foot of the sail on its wire, .H its height
 *   H8.page(parent)                                    the page: .paint(t, {ink, note, q: [{c, txt, ic, ok, hot}]})
 *   H8.box(parent, w, h, n, {seed, r}).paint(t, count) a box of air; H8.air(...) the tall column that gets thinner
 *   H8.walk(parent, [a, b], {h, step, foot: [[u, v], [u, v]]}).at(x, y, way)    two walking pictures: the body leans over the foot that stands, then the other picture comes
 *   H8.poses(parent, [names], {h | w | k, a: [[ax, ay], ...]}).show(i).at(x, y, q)     one person, one drawing for each pose */
(function () {
  "use strict";
  var C = V4.C, E = V4.E, S = V4.S, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land, xf = V4.xf, op = V4.op, TAU = Math.PI * 2, D2 = Math.PI / 180;
  var paper = function (el, c) { return Kit.paperFill(V4.stageOf(el).svg, c); }, lift = function (el) { return Kit.filter(V4.stageOf(el).svg, "lift"); };
  var RED = "#C9452B", BLUE = "#2A73C2", GREEN = "#2F7D50", INK = "#5C3A20";

  function turns(k) {
    var f = function (t) {
      if (t <= k[0][0]) return (t - k[0][0]) * k[0][1]; var a = 0;
      for (var i = 1; i < k.length; i++) { var t0 = k[i - 1][0], t1 = k[i][0], v0 = k[i - 1][1], v1 = k[i][1]; if (t >= t1) a += (v0 + v1) / 2 * (t1 - t0); else { var d = t - t0; return a + (v0 + mix(v0, v1, d / (t1 - t0))) / 2 * d; } }
      return a + (t - k[k.length - 1][0]) * k[k.length - 1][1];
    };
    f.v = function (t) { for (var i = 1; i < k.length; i++) if (t < k[i][0]) return t <= k[0][0] ? k[0][1] : mix(k[i - 1][1], k[i][1], (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])); return k[k.length - 1][1]; };
    return f;
  }

  // ------------------------------------------------------------------ blades
  var SHAPE = { // half widths along the blade (u, part of w)
    blade: [[0, 0.3], [0.05, 0.3], [0.12, 0.5], [0.97, 0.46], [1, 0.4]],
    paddle: [[0, 0.1], [0.14, 0.2], [0.34, 0.4], [0.6, 0.5], [0.84, 0.5], [0.95, 0.4], [1, 0.22]],
    leaf: [[0, 0.16], [0.08, 0.2], [0.24, 0.5], [0.45, 0.48], [0.8, 0.3], [1, 0.16]],
    cloth: [[0, 0.12], [0.16, 0.12], [0.2, 0.5], [1, 0.5]]
  };
  function rotor(parent, o) {
    o = Object.assign({ R: 300, n: 3, k: 0.15, w: 18, shape: "blade", pitch: 11, twist: 0, color: "#5B656C", under: "#3E474E", r0: 0, dir: 1, disk: 0.2, diskColor: "#9FACB3", th0: 0, hub: 0, hubColor: "#6D777E" }, o || {});
    var bk = S("g", null, o.back || parent), g = S("g", null, parent), kz = Math.sqrt(Math.max(0, 1 - o.k * o.k)), U = SHAPE[o.shape], i;
    var dk = S("path", { fill: o.diskColor }, bk), rim = S("path", { fill: "none", stroke: o.diskColor, "stroke-width": Math.max(1.5, o.w * 0.1) }, bk), B = [];
    for (i = 0; i < o.n; i++) B.push([S("path", { "stroke-width": 1.4, "stroke-linejoin": "round" }, bk), S("path", { "stroke-width": 1.4, "stroke-linejoin": "round" }, g), S("path", { fill: o.color }, bk)]);
    if (o.hub) S("ellipse", { rx: o.hub, ry: f2(o.hub * Math.max(0.55, o.k)), fill: paper(parent, o.hubColor) }, g);
    var P = function (c, s, r, w, u, cone, droop) { var p = (o.pitch + o.twist * (1 - u)) * D2, a = w * Math.cos(p), h = w * Math.sin(p) * o.dir + r * cone - droop * u * u * o.R; return [r * c - a * s, o.k * (r * s + a * c) - kz * h]; };
    return { g: g, back: bk, o: o, paint: function (turn, q) {
      q = q || {}; var v = Math.abs(q.v || 0), cone = q.cone == null ? 0.035 * clamp(v / 1.5, 0, 1) : q.cone, droop = (q.droop == null ? 0.03 : q.droop) * (1 - clamp(v / 0.8, 0, 1)), al = q.o == null ? 1 : q.o, fast = clamp((v - 0.5) / 2, 0, 1), sw = Math.min(1.15, v * TAU * 0.042);
      op(bk, al); op(g, al); if (al <= 0.004) return this;
      var ell = function (e) { return "M" + f2(-o.R * e) + "," + f2(-kz * o.R * cone * 0.7) + " a" + f2(o.R * e) + "," + f2(Math.max(0.5, o.R * o.k * e)) + " 0 1 0 " + f2(2 * o.R * e) + ",0 a" + f2(o.R * e) + "," + f2(Math.max(0.5, o.R * o.k * e)) + " 0 1 0 " + f2(-2 * o.R * e) + ",0 Z"; };
      dk.setAttribute("d", ell(1)); rim.setAttribute("d", ell(1)); op(dk, fast * o.disk); op(rim, fast * o.disk * 1.3);
      for (i = 0; i < o.n; i++) {
        var th = o.dir * (turn * TAU + i * TAU / o.n) + o.th0, c = Math.cos(th), s = Math.sin(th), a = [], b = [], ar = 0, L, d = "";
        U.forEach(function (e) { var r = o.r0 + (o.R - o.r0) * e[0]; a.push(P(c, s, r, -e[1] * o.w, e[0], cone, droop)); b.push(P(c, s, r, e[1] * o.w, e[0], cone, droop)); });
        L = a.concat(b.reverse()); L.forEach(function (p, j) { var n = L[(j + 1) % L.length]; ar += p[0] * n[1] - n[0] * p[1]; d += (j ? " L" : "M") + f2(p[0]) + "," + f2(p[1]); });
        var F = ar * (o.k < 0 ? -1 : 1) > 0 ? o.color : o.under, near = s > 0 || o.k > 0.9, e = B[i][near ? 1 : 0]; e.setAttribute("d", d + " Z"); e.setAttribute("fill", F); e.setAttribute("stroke", F); op(e, 1 - 0.22 * fast); op(B[i][near ? 0 : 1], 0);
        if (sw > 0.05) { d = "M0,0"; for (var m = 0; m <= 6; m++) { var t2 = th - o.dir * sw * m / 6, q2 = P(Math.cos(t2), Math.sin(t2), o.R * 0.99, 0, 1, cone, droop); d += " L" + f2(q2[0]) + "," + f2(q2[1]); } B[i][2].setAttribute("d", d + " Z"); op(B[i][2], 0.13 + 0.1 * fast); } else op(B[i][2], 0);
      }
      return this;
    } };
  }

  // ------------------------------------------------------------------ the machines: where their shafts are (parts of the picture) and what turns on them (parts of its width)
  var STEEL = { color: "#98A2A8", under: "#6F7A81" }, DARK = { color: "#56606A", under: "#39424B" }, CARB = { color: "#3E4A52", under: "#29333A" }, LIN = { color: "#EBDDB8", under: "#CDB98A" };
  var M = {
    vs300: [Object.assign({ at: [0.392, 0.02], R: 0.6, n: 3, k: 0.12, w: 0.021, hub: 0.011 }, STEEL), Object.assign({ at: [0.988, 0.425], R: 0.088, n: 2, k: 1, w: 0.02, hub: 0.008, rate: 1.4, tail: 1, th0: 0.7 }, STEEL)],
    r5: [Object.assign({ at: [0.686, 0.035], R: 0.52, n: 3, k: 0.13, w: 0.03, hub: 0.013 }, DARK), Object.assign({ at: [0.012, 0.352], R: 0.1, n: 3, k: 1, w: 0.024, hub: 0.01, rate: 1.4, tail: 1 }, DARK)],
    huey: [Object.assign({ at: [0.662, 0.03], R: 0.55, n: 2, k: 0.13, w: 0.044, hub: 0.014 }, STEEL), Object.assign({ at: [0.02, 0.21], R: 0.105, n: 2, k: 1, w: 0.03, hub: 0.011, rate: 1.4, tail: 1, th0: 0.5 }, STEEL)],
    lama: [Object.assign({ at: [0.305, 0.068], R: 0.56, n: 3, k: 0.12, w: 0.026, hub: 0.012 }, DARK), Object.assign({ at: [0.905, 0.33], R: 0.075, n: 3, k: 1, w: 0.02, hub: 0.008, rate: 1.4, tail: 1 }, DARK)],
    as350: [Object.assign({ at: [0.357, 0.068], R: 0.52, n: 3, k: 0.12, w: 0.028, hub: 0.012 }, DARK), Object.assign({ at: [0.952, 0.45], R: 0.085, n: 2, k: 1, w: 0.022, hub: 0.009, rate: 1.4, tail: 1 }, DARK)],
    ecopter: [Object.assign({ at: [0.357, 0.065], R: 0.62, n: 3, k: 0.12, w: 0.044, hub: 0.013 }, DARK)],
    igor1909: [Object.assign({ at: [0.535, 0.065], R: 1.02, n: 2, k: 0.13, w: 0.09, shape: "cloth", pitch: 14 }, LIN), Object.assign({ at: [0.535, 0.24], R: 1.02, n: 2, k: 0.13, w: 0.09, shape: "cloth", pitch: 14, dir: -1, th0: 1.1 }, LIN)],
    breguet: [].concat.apply([], [[0.127, 0.1, 0.3, 0.13, 1], [0.808, 0.095, 0.3, 0.13, -1], [0.031, 0.565, 0.8, 0.17, -1], [0.967, 0.545, 0.79, 0.17, 1]].map(function (q, i) { return [q[1], q[2]].map(function (y) { return Object.assign({ at: [q[0], y], R: q[3], n: 4, k: 0.16, w: q[3] * 0.24, shape: "cloth", pitch: 12, dir: q[4], th0: i * 0.5, disk: 0.14 }, LIN); }); })),
    drone: [[0.045, 0.03, 0.235, 1], [0.045, 0.3, 0.235, -1], [0.953, 0.03, 0.235, -1], [0.953, 0.3, 0.235, 1], [0.121, 0.43, 0.165, -1, 1], [0.121, 0.61, 0.165, 1, 1], [0.88, 0.43, 0.165, 1, 1], [0.88, 0.61, 0.165, -1, 1]].map(function (q, i) { return Object.assign({ at: [q[0], q[1]], R: q[2], n: 2, k: 0.13, w: q[2] * 0.17, shape: "leaf", pitch: 12, twist: 14, dir: q[3], th0: i * 0.7, rate: 1 + 0.03 * i, disk: 0.24, far: q[4] }, CARB); }),
    marsheli: [Object.assign({ at: [0.518, 0.092], R: 0.67, n: 2, k: 0.1, w: 0.075, shape: "leaf", pitch: 10, twist: 16, disk: 0.24 }, CARB), Object.assign({ at: [0.518, 0.285], R: 0.67, n: 2, k: 0.1, w: 0.075, shape: "leaf", pitch: 10, twist: 16, dir: -1, th0: 0.9, disk: 0.24 }, CARB)],
    dragonfly: [[0.37, 0.375, 0.2, 1, 1], [0.808, 0.365, 0.2, -1, 1], [0.475, 0.525, 0.23, -1], [0.475, 0.735, 0.23, 1], [0.886, 0.505, 0.23, 1], [0.886, 0.695, 0.23, -1]].map(function (q, i) { return Object.assign({ at: [q[0], q[1]], R: q[2], n: 2, k: 0.13, w: q[2] * 0.17, shape: "leaf", pitch: 12, twist: 14, dir: q[3], th0: i * 0.8, disk: 0.22, far: q[4] }, CARB); })
  };
  function machine(parent, name, o) {
    o = Object.assign({ ax: 0.5, ay: 0.5 }, o || {}); var z = window.V4_SIZES[name], W = o.w || o.h * z[1] / z[2], H = W * z[2] / z[1], g = S("g", null, parent), f = S("g", o.flip ? { transform: "scale(-1,1)" } : null, g), bk = S("g", null, f), md = S("g", null, f), fr = S("g", null, f);
    var P = function (u) { return [(u[0] - o.ax) * W, (u[1] - o.ay) * H]; }, im = V4.pic(md, name, { w: W, ax: o.ax, ay: o.ay, shadow: o.shadow !== false });
    var R = M[name].map(function (r) { var p = P(r.at), at = { transform: "translate(" + f2(p[0]) + "," + f2(p[1]) + ")" }, b = S("g", at, bk), h = S("g", at, r.far ? bk : fr); return [rotor(h, Object.assign({}, r, { R: r.R * W * (o.blades || 1), w: r.w * W, hub: (r.hub || 0) * W, back: b })), r]; });
    return { g: g, x: 0, y: 0, q: {}, f: f, back: bk, mid: md, front: fr, im: im, W: W, H: H, R: R, pt: function (u) { var p = P(u); return [o.flip ? -p[0] : p[0], p[1]]; }, at: function (x, y, q) { this.x = x; this.y = y; this.q = q || {}; xf(g, x, y, q); return this; },
      on: function (u) { var p = this.pt(u), s = this.q.s == null ? 1 : this.q.s, a = (this.q.r || 0) * D2; return [this.x + s * (p[0] * Math.cos(a) - p[1] * Math.sin(a)), this.y + s * (p[0] * Math.sin(a) + p[1] * Math.cos(a))]; }, // where that place of the picture is now
      paint: function (turn, q) { q = q || {}; R.forEach(function (e) { e[0].paint(turn * (e[1].rate || 1) * (e[1].tail && q.tail != null ? q.tail : 1), e[1].tail ? Object.assign({}, q, { v: (q.v || 0) * 1.6 * (q.tail != null ? q.tail : 1), cone: 0, droop: 0 }) : q); }); return this; } };
  }

  // ------------------------------------------------------------------ the bat, h high (hub to hub 0.86 h); its middle is 0, 0
  function toy(parent, h, o) {
    o = Object.assign({ color: "#EBCF93", under: "#D6B272" }, o || {}); var g = S("g", null, parent), a = h * 0.43, w = h * 0.055, bk = S("g", null, g), bd = S("g", { filter: lift(parent) }, g), fr = S("g", null, g), b2 = S("g", null, g);
    S("path", { d: "M0," + f2(-a) + " V" + f2(-a * 0.76) + " M0," + f2(a * 0.76) + " V" + f2(a), stroke: "#7D878D", "stroke-width": f2(h * 0.016), fill: "none" }, bd);
    [-1, 1].forEach(function (s) { S("path", { d: "M" + f2(s * w * 0.62) + "," + f2(-a * 0.7) + " V" + f2(a * 0.7), stroke: "#C9A25C", "stroke-width": f2(h * 0.017), fill: "none" }, bd); });
    var band = S("path", { stroke: "#93402F", "stroke-width": f2(h * 0.016), fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, bd);
    [-1, 1].forEach(function (s) { S("path", { d: V4.rr(-w, s * a * 0.73 - h * 0.027, 2 * w, h * 0.054, h * 0.008), fill: paper(parent, "#C08E5C") }, bd); });
    var up = S("g", { transform: "translate(0," + f2(-a) + ")" }, fr), lo = S("g", { transform: "translate(0," + f2(a) + ")" }, fr), ub = S("g", { transform: "translate(0," + f2(-a) + ")" }, bk), lb = S("g", { transform: "translate(0," + f2(a) + ")" }, bk);
    var q = { R: h * (o.R || 0.4), n: 2, k: o.k || 0.16, w: h * 0.17, shape: "paddle", pitch: 13, twist: 22, color: o.color, under: o.under, disk: 0.26, diskColor: "#F3DFAE" }, r1 = rotor(up, Object.assign({}, q, { back: ub })), r2 = rotor(lo, Object.assign({}, q, { dir: -1, th0: 0.5, back: lb }));
    return { g: g, h: h, up: r1, lo: r2, body: bd, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (turn, p) {
      p = p || {}; r1.paint(turn, Object.assign({ cone: 0, droop: 0 }, p)); r2.paint(turn * (p.rate || 1), Object.assign({ cone: 0, droop: 0 }, p)); var n = 5 + 5 * (p.wind == null ? 0.6 : p.wind), d = "", m = Math.round(n * 8); for (var i = 0; i <= m; i++) { var u = i / m; d += (i ? " L" : "M") + f2(w * 0.34 * Math.sin(u * n * TAU / 2 + turn * TAU)) + "," + f2(mix(-a * 0.68, a * 0.68, u)); } band.setAttribute("d", d); return this; } };
  }

  // ------------------------------------------------------------------ Leonardo's screw, cut from paper: a sail that winds up round a wire. 0, 0 = where the sail begins below; it is H high
  function screw(parent, o) {
    o = Object.assign({ R: 200, R1: 0.68, pitch: 0.5, N: 1.9, k: 0.25, r0: 0.2, color: "#F6F0E0", under: "#D3C5A8", edge: "#EBE3CF", lead: 0.2, wire: "#59646B", w: 8, y0: 60, y1: null }, o || {}); var H = o.R * o.pitch * o.N; if (o.y1 == null) o.y1 = -H - o.R * 0.3;
    var g = S("g", null, parent), bk = S("g", { filter: lift(parent) }, g), wr = S("path", { stroke: o.wire, "stroke-width": o.w, "stroke-linecap": "round", d: "M0," + o.y0 + " V" + o.y1 }, g), fr = S("g", { filter: lift(parent) }, g), i, n = Math.round(o.N * 44), F = [], K = 14;
    for (i = 0; i < K; i++) F.push([S("path", { "stroke-width": 1, "stroke-linejoin": "round" }, bk), S("path", { "stroke-width": 1, "stroke-linejoin": "round" }, fr)]);
    // seen from above it turns against the clock; its turns run down the wire, so the air goes down and the screw goes up
    var ph = 1, hb = S("path", { fill: o.head || "#D8A55B", stroke: "#B98440", "stroke-width": 2, "stroke-linejoin": "round" }, bk), hf = S("path", { fill: o.head || "#D8A55B", stroke: "#B98440", "stroke-width": 2, "stroke-linejoin": "round" }, fr); op(hb, 0); op(hf, 0);
    var pt = function (u, turn, r) { var a = -(u * o.N + turn) * TAU, R = o.R * mix(1, o.R1, u), q = Math.min(1, Math.sqrt(u / o.lead), Math.sqrt(Math.max(0, 1 - u) / o.lead)), rr = r ? mix(o.r0 * R, R, q) : o.r0 * R; return [rr * Math.cos(a), -u * H * ph + o.k * rr * Math.sin(a), Math.sin(a)]; };
    // q: { pitch: 0 (flat sheet) .. 1, upto: how much of it is there (0..1), head: true = the tilted strip that goes round is seen at its end }
    return { g: g, wire: wr, H: H, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (turn, q) {
      q = q || {}; ph = q.pitch == null ? 1 : q.pitch; var n1 = Math.round(n * (q.upto == null ? 1 : q.upto)); op(hb, 0); op(hf, 0);
      if (q.head) { // a flat strip, as long as the sail is wide, its front edge higher than its back edge
        var hu = clamp(q.upto, 0, 1), ha = -(hu * o.N + turn) * TAU, hR = o.R * mix(1, o.R1, hu), hw = o.R * 0.13, hz = hw * 0.62, hc = Math.cos(ha), hs = Math.sin(ha), HP = function (r, e) { return f2(r * hc + e * hw * hs) + "," + f2(-hu * H * ph - e * hz + o.k * (r * hs - e * hw * hc)); }, he = hs > 0 ? hf : hb;
        he.setAttribute("d", "M" + HP(0, 1) + " L" + HP(hR, 1) + " L" + HP(hR, -1) + " L" + HP(0, -1) + " Z"); op(he, 1); he.parentNode.appendChild(he); }
      var runs = [], cur = null; for (var j = 0; j < n1; j++) { var u0 = j / n, u1 = (j + 1) / n, a = pt(u0, turn, 0), b = pt(u0, turn, 1), c = pt(u1, turn, 1), d = pt(u1, turn, 0), ar = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]) + (c[0] - a[0]) * (d[1] - a[1]) - (d[0] - a[0]) * (c[1] - a[1]), top = ar < 0, near = (b[2] + c[2]) > 0, key = (top ? 1 : 0) + (near ? 2 : 0);
        if (!cur || cur.key !== key) { cur = { key: key, top: top, near: near, a: [a, d], b: [b, c] }; runs.push(cur); } else { cur.a.push(d); cur.b.push(c); } }
      F.forEach(function (e) { op(e[0], 0); op(e[1], 0); }); runs.forEach(function (r, m) { if (m >= K) return; var e = F[m][r.near ? 1 : 0], L = r.a.concat(r.b.slice().reverse()), col = r.top ? (r.near ? o.color : o.edge) : o.under; e.setAttribute("d", L.map(function (p, q) { return (q ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join(" ") + " Z"); e.setAttribute("fill", col); e.setAttribute("stroke", col); op(e, 1); });
      return this; } };
  }
  // the wooden foot that holds the wire: six struts on a round board; its top is 0, 0, it is h high
  function foot(parent, h) {
    var g = S("g", null, parent), w = h * 0.72, d = ""; S("ellipse", { cx: 0, cy: h * 1.02, rx: w * 1.05, ry: w * 0.22, fill: "#22303A", opacity: 0.18 }, g);
    S("path", { d: "M" + -w + "," + h * 0.9 + " V" + h + " A" + w + "," + w * 0.2 + " 0 0 0 " + w + "," + h + " V" + h * 0.9 + " Z", fill: "#5E3E27" }, g); S("ellipse", { cx: 0, cy: h * 0.9, rx: w, ry: w * 0.2, fill: paper(parent, "#8A5F3E") }, g);
    [-0.78, -0.5, -0.18, 0.18, 0.5, 0.78].forEach(function (x, i) { d += "M" + f2(x * h * 0.2) + ",6 L" + f2(x * w * 0.92) + "," + f2(h * (0.9 + 0.1 * (0.8 - Math.abs(x)))) + " "; }); S("path", { d: d, stroke: "#9A6B45", "stroke-width": f2(h * 0.06), "stroke-linecap": "round", fill: "none" }, g);
    S("path", { d: "M" + -h * 0.2 + ",0 V" + h * 0.09 + " A" + h * 0.2 + "," + h * 0.05 + " 0 0 0 " + h * 0.2 + "," + h * 0.09 + " V0 Z", fill: "#6B4630" }, g); S("ellipse", { cx: 0, cy: 0, rx: h * 0.2, ry: h * 0.05, fill: paper(parent, "#A9774C") }, g);
    return { g: g, at: function (x, y, p) { xf(g, x, y, p); return this; } };
  }

  // ------------------------------------------------------------------ the five chapters: icons (box -56..56)
  var ICON = {
    toy: function () { return [{ d: "M0,-38 C-14,-54 -42,-56 -54,-44 C-46,-30 -18,-28 0,-38 Z", fill: "#F0DDA6" }, { d: "M0,-38 C14,-48 44,-46 54,-32 C42,-22 16,-24 0,-38 Z", fill: "#DDC48A" }, { d: "M0,40 C-14,30 -44,32 -54,46 C-42,56 -16,54 0,40 Z", fill: "#DDC48A" }, { d: "M0,40 C14,24 42,22 54,34 C46,48 18,50 0,40 Z", fill: "#F0DDA6" }, { d: "M-8,-22 V24 M8,-22 V24", stroke: "#B98A45", sw: 5, flat: true }, { d: "M0,-22 C8,-14 -8,-6 0,2 C8,10 -8,16 0,24", stroke: "#93402F", sw: 5, flat: true }, { d: "M-13,-34 H13 V-20 H-13 Z M-13,22 H13 V36 H-13 Z", fill: "#B9824F" }]; },
    builder: function () { return [{ d: "M-56,8 C-40,-2 40,-2 56,8 C44,20 -44,20 -56,8 Z", fill: "#3F474E" }, { d: "M-33,6 C-34,-22 -30,-44 -20,-46 C-10,-48 -6,-40 0,-40 C6,-40 10,-48 20,-46 C30,-44 34,-22 33,6 C16,12 -16,12 -33,6 Z", fill: "#59636B" }, { d: "M-34,-8 C-16,-2 16,-2 34,-8 L33,5 C16,11 -16,11 -33,5 Z", fill: "#23292F", flat: true, solid: true }, { d: "M-28,34 C-20,24 -6,24 0,32 C6,24 20,24 28,34 C20,42 6,42 0,38 C-6,42 -20,42 -28,34 Z", fill: "#3A2A20" }]; },
    rope: function () { return [{ d: "M0,-56 V-4", stroke: "#B98A52", sw: 9, flat: true }, { d: "M0,-56 V-4", stroke: "#E3C58C", sw: 3, flat: true }, { circle: [0, 2, 10], fill: "#7D888F" }, { d: "M0,10 C2,20 24,18 24,34 C24,56 -22,56 -22,32", stroke: "#5C6870", sw: 11, flat: true }, { d: "M-30,34 L-22,16 L-12,34 Z", fill: "#5C6870", flat: true }]; },
    drone: function () { return [{ d: "M-18,2 L-42,-10 M18,2 L42,-10", stroke: "#4B565F", sw: 7, flat: true }, { d: "M-12,14 L-20,36 H-30 M12,14 L20,36 H30", stroke: "#3E4850", sw: 6, flat: true }, { d: "M-18,-10 H18 L26,4 L14,18 H-14 L-26,4 Z", fill: "#5A6670" }, { d: "M-42,-6 V-22 M42,-6 V-22", stroke: "#2E373E", sw: 8, flat: true }, { ellipse: [-42, -24, 22, 5], fill: "#8E9BA3", flat: true, solid: true }, { ellipse: [42, -24, 22, 5], fill: "#8E9BA3", flat: true, solid: true }, { circle: [0, 4, 5], fill: "#F4C95D", flat: true, solid: true }]; },
    mars: function () { return [{ circle: [0, 0, 48], fill: "#C4593A" }, { d: "M-44,-14 C-22,-26 6,-22 30,-12 C10,-4 -20,-2 -44,-14 Z M-30,20 C-8,10 22,12 42,20 C24,32 -8,32 -30,20 Z", fill: "#A2432B", flat: true, solid: true }, { d: "M-20,-43 C-8,-50 8,-50 20,-43 C10,-37 -10,-37 -20,-43 Z", fill: "#F7EBDD", flat: true, solid: true }]; }
  }, ICONS = [ICON.toy, ICON.builder, ICON.rope, ICON.drone, ICON.mars];
  V4.icons = ICON; V4.reasons = [{ icon: ICON.toy, label: "The toy" }, { icon: ICON.builder, label: "The builder" }, { icon: ICON.rope, label: "The rope" }, { icon: ICON.drone, label: "The drone" }, { icon: ICON.mars, label: "Mars" }];

  // ------------------------------------------------------------------ the page: Leonardo's sheet on the desk. Its middle is 0, 0; the sheet is 1660 x 960
  var ASK = [[-655, -270, ["Can it", "fly at all?"]], [-655, 10, ["Can it", "carry us?"]], [-655, 290, ["Can it", "help us?"]], [398, -80, ["Can it fly", "without us?"]], [398, 220, ["Can it fly on", "another planet?"]]], QR = 88;
  function desk(parent) { var g = S("g", null, parent), d = ""; S("rect", { x: -1500, y: -1000, width: 3000, height: 2000, fill: paper(parent, "#8E6545") }, g); [-760, -420, -80, 260, 600].forEach(function (y) { d += "M-1500," + y + " H1500 "; }); S("path", { d: d, stroke: "#74502F", "stroke-width": 5, fill: "none" }, g); return g; }
  function sheet(parent, w, h, seed) { // a sheet of old paper with an uneven edge
    var r = Kit.rng(seed || "leo"), P = [], g = S("g", null, parent), n = 14, i, ed = function (x0, y0, x1, y1, m) { for (var j = 0; j < m; j++) { var u = j / m; P.push([mix(x0, x1, u) + (r() - 0.5) * 9, mix(y0, y1, u) + (r() - 0.5) * 9]); } }; ed(-w / 2, -h / 2, w / 2, -h / 2, n); ed(w / 2, -h / 2, w / 2, h / 2, 9); ed(w / 2, h / 2, -w / 2, h / 2, n); ed(-w / 2, h / 2, -w / 2, -h / 2, 9);
    S("path", { d: V4.path(P).d + " Z", fill: paper(parent, "#F1E0B8"), filter: lift(parent) }, g); S("path", { d: V4.path(P).d + " Z", fill: "none", stroke: "#D9BF8A", "stroke-width": 16, "stroke-opacity": 0.45, transform: "scale(0.985)" }, g);
    [[-0.36, 0.3, 0.12, 0.09], [0.4, -0.38, 0.1, 0.07], [0.12, 0.42, 0.2, 0.05]].forEach(function (q) { S("ellipse", { cx: f2(q[0] * w), cy: f2(q[1] * h), rx: f2(q[2] * w), ry: f2(q[3] * h), fill: "#D8B777", opacity: 0.16 }, g); }); return g;
  }
  function scribble(parent, x, y, w, rows, dy, seed) { // his mirror writing, seen from too far to read
    var r = Kit.rng(seed || "wr"), d = ""; for (var i = 0; i < rows; i++) { var X = x + w, y0 = y + i * dy, end = x + (i === rows - 1 ? w * 0.35 : r() * w * 0.06); while (X > end + 26) { var L = 26 + r() * 54, k = Math.max(2, Math.round(L / 11)); d += "M" + f2(X) + "," + f2(y0); for (var j = 0; j < k; j++) { var h = (r() < 0.22 ? 13 : 7) * (r() < 0.5 ? 1 : 0.8); d += " q" + f2(-L / k * 0.3) + "," + f2(-h * 1.6) + " " + f2(-L / k * 0.5) + "," + f2(-h * 0.2) + " t" + f2(-L / k * 0.5) + "," + f2(h * 0.2); } X -= L + 13; } }
    return S("path", { d: d, stroke: INK, "stroke-width": 3, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0.75, pathLength: 1 }, parent);
  }
  function ring(parent, r, o) { // a circle drawn by hand with a red pencil; .draw(0..1)
    o = o || {}; var P = [], n = 44, a0 = o.a0 == null ? -2.4 : o.a0; for (var i = 0; i <= n; i++) { var u = i / n, a = a0 + u * TAU * 1.12; P.push([r * (1 + 0.05 * Math.sin(a * 2 + 1) + 0.06 * (u - 0.5)) * Math.cos(a), r * (0.96 + 0.05 * Math.sin(a * 2 + 1) + 0.06 * (u - 0.5)) * Math.sin(a)]); }
    var L = V4.path(P), g = S("g", null, parent), e = S("path", { stroke: o.color || RED, "stroke-width": o.w || 9, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g); return { g: g, draw: function (u) { op(g, u > 0.004 ? 1 : 0); e.setAttribute("d", u >= 1 ? L.d : L.part(0, u * L.L) || "M-9999,0"); return this; }, tip: function (u) { return L.at(clamp(u, 0, 1)); }, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  function tick(parent, r) { var g = S("g", null, parent), P = V4.path([[-r, 0], [-r * 0.3, r * 0.7], [r, -r * 0.9]]), s = S("path", { stroke: "#FBF4E0", "stroke-width": r * 0.62, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g), e = S("path", { stroke: GREEN, "stroke-width": r * 0.4, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g); return { g: g, draw: function (u) { op(g, u > 0.004 ? 1 : 0); var d = u >= 1 ? P.d : P.part(0, u * P.L) || "M-9999,0"; s.setAttribute("d", d); e.setAttribute("d", d); return this; }, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
  function page(parent, o) {
    o = o || {}; var g = S("g", null, parent), st = V4.stageOf(parent), W = 1660, H = 960; if (o.desk !== false) desk(g); var sh = S("g", null, g); sheet(sh, W, H);
    var dr = S("g", { transform: "translate(-28,26)" }, sh), h = 780, w = h * window.V4_SIZES["ink-screw"][1] / window.V4_SIZES["ink-screw"][2], id = "h8m-" + st.ctx.id + "-" + (page.n = (page.n || 0) + 1), mk = null, zig = [], i;
    for (i = 0; i <= 17; i++) { var y = -h / 2 + 22 + i * (h - 44) / 17; zig.push([(i % 2 ? 1 : -1) * w * 0.52, y - 22], [(i % 2 ? -1 : 1) * w * 0.52, y + 14]); } var Z = V4.path(zig);
    if (o.pen) { mk = S("path", { stroke: "#FFFFFF", "stroke-width": 78, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, S("mask", { id: id, maskUnits: "userSpaceOnUse", x: -W, y: -H, width: 2 * W, height: 2 * H }, st.ctx.defs)); }
    var inkg = S("g", mk ? { mask: "url(#" + id + ")" } : null, dr); V4.pic(inkg, "ink-screw", { h: h }); var pr = [scribble(sh, 330, -350, 380, 3, 40, "w1"), scribble(sh, 420, 372, 300, 2, 38, "w2")], over = S("g", null, sh);
    var qs = ASK.map(function (a, k) {
      var c = S("g", null, over), rg, no = S("g", null, c), t = a[2].map(function (s, j) { return V4.txt(c, s, { x: a[0] + QR + 22, y: a[1] - 8 + j * 50, size: k < 3 ? 50 : 42, a: "start", fill: "#8E2A17" }); }), hot = S("circle", { cx: a[0], cy: a[1], r: QR * 1.02, fill: "#F9D978" }, c), ic = S("g", null, c), qm = V4.txt(c, "?", { size: 118, fill: RED }); V4.draw(ic, ICONS[k]());
      rg = ring(c, QR, { a0: -2.2 - k * 0.5 }).at(a[0], a[1]); S("circle", { cx: a[0] - QR * 0.72, cy: a[1] - QR * 0.78, r: 27, fill: RED }, no); V4.txt(no, String(k + 1), { x: a[0] - QR * 0.72, y: a[1] - QR * 0.78 + 13, size: 38, fill: "#FFF6E4" }); var tk = tick(c, 40).at(a[0] + QR * 0.74, a[1] + QR * 0.62);
      return { g: c, ring: rg, no: no, t: t, ic: ic, qm: qm, hot: hot, tick: tk, x: a[0], y: a[1] }; });
    // a question that sticks out of the picture goes away as a whole, instead of leaving half a word at the edge
    var P = [960, 540, 1], LW = [212, 216, 192, 240, 322], vis = function (k) { var a = ASK[k], s = P[2], x0 = P[0] + s * (a[0] + QR + 22), y0 = P[1] + s * (a[1] - 48), y1 = P[1] + s * (a[1] + 56); return 1 - clamp(Math.max(18 - x0, x0 + s * LW[k] - 1902, 18 - y0, y1 - 1062) / 60, 0, 1); };
    return { g: g, sheet: sh, draw: dr, over: over, qs: qs, pen: function (u) { var p = Z.at(clamp(u, 0, 1)); return [p[0] - 28, p[1] + 26]; }, at: function (x, y, q) { P = [x, y, q && q.s != null ? q.s : 1]; xf(g, x, y, q); return this; }, paint: function (t, q) {
      q = q || {}; if (mk) { var u = q.ink == null ? 1 : q.ink; mk.setAttribute("d", u >= 1 ? Z.d : Z.part(0, u * Z.L) || "M-9999,0"); } pr.forEach(function (p, i) { var n = q.note == null ? 1 : Array.isArray(q.note) ? q.note[i] : q.note; op(p, n > 0.004 ? 0.75 : 0); p.setAttribute("stroke-dasharray", "1 1"); p.setAttribute("stroke-dashoffset", f2(1000 * (1 - n)) / 1000); });
      qs.forEach(function (e, k) { var a = (q.q && q.q[k]) || {}, c = a.c || 0, l = a.ic || { s: 1, o: 0 }, hot = a.hot || 0; op(e.g, c > 0.001 || a.txt > 0.001 ? 1 : 0); e.ring.draw(c); op(e.no, clamp(c * 3, 0, 1)); var see = vis(k); e.t.forEach(function (x) { x.o(a.txt == null ? 0 : a.txt * see); }); op(e.hot, hot * 0.75); var m = a.qm == null ? { s: 1, o: 0 } : a.qm.s == null ? { s: 1, o: a.qm } : a.qm; e.qm.at(e.x, e.y + 38 * m.s, { s: m.s, o: m.o }); xf(e.ic, e.x, e.y, { s: 1.12 * l.s, o: l.o }); e.tick.draw(a.ok || 0); }); return this; } };
  }
  // the state of the page after n answered questions; the next one is lit
  function answered(n, o) { o = o || {}; return ASK.map(function (_, k) { return { c: 1, txt: 1, ic: { s: 1, o: k < n ? 1 : 0 }, qm: k < n ? 0 : 1, ok: k < n ? 1 : 0, hot: 0 }; }); }

  // ------------------------------------------------------------------ air: every dot is the same share of air
  function box(parent, w, h, n, o) {
    o = Object.assign({ r: 9, seed: "box", fill: "#DCEAEE", color: "#3B7FB2", rim: "#FBF6E8" }, o || {}); var g = S("g", null, parent), st = V4.stageOf(parent), r = Kit.rng(o.seed), P = [], e = [], i, j; S("path", { d: V4.rr(-w / 2, -h / 2, w, h, 10), fill: paper(parent, o.fill), stroke: o.rim, "stroke-width": 12, filter: lift(parent) }, g);
    for (i = 0; i < n; i++) { var b = null, bd = -1; for (j = 0; j < 8; j++) { var c = [(r() - 0.5) * (w - 4 * o.r), (r() - 0.5) * (h - 4 * o.r)], m = 1e9; P.forEach(function (p) { m = Math.min(m, Math.hypot(p[0] - c[0], p[1] - c[1])); }); if (m > bd) { bd = m; b = c; } } P.push(b.concat(r() * 6.28, r() * 6.28, 0.7 + r())); e.push(S("circle", { r: o.r, fill: o.color }, g)); }
    return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (t, cnt) { cnt = cnt == null ? n : cnt; for (var i = 0; i < n; i++) { var p = P[i]; e[i].setAttribute("cx", f2(p[0] + o.r * 0.8 * Math.sin(t * p[4] * 1.5 + p[2]))); e[i].setAttribute("cy", f2(p[1] + o.r * 0.8 * Math.sin(t * p[4] * 1.2 + p[3]))); op(e[i], clamp(cnt - i, 0, 1)); } return this; } };
  }
  // the tall column: y0 = the ground, y1 = the top; km: how high the top is. dens(y) = share of the air on the ground
  function air(parent, o) {
    o = Object.assign({ x: 960, w: 300, y0: 1000, y1: 100, km: 13, n: 190, r: 8, seed: "air", color: "#3B7FB2", panel: true }, o || {}); var g = S("g", null, parent), r = Kit.rng(o.seed), P = [], e = [], T = 1 - Math.exp(-o.km / 7.7), i, j;
    if (o.panel) S("path", { d: V4.rr(o.x - o.w / 2, o.y1, o.w, o.y0 - o.y1, 10), fill: paper(parent, "#DCEAEE"), stroke: "#FBF6E8", "stroke-width": 12, filter: lift(parent) }, g);
    for (i = 0; i < o.n; i++) { var b = null, bd = -1; for (j = 0; j < 7; j++) { var u = -Math.log(1 - ((i + r()) / o.n) * T) * 7.7 / o.km, c = [o.x + (r() - 0.5) * (o.w - 4 * o.r), mix(o.y0 - 2 * o.r, o.y1 + 2 * o.r, u)], m = 1e9; P.forEach(function (p) { m = Math.min(m, Math.hypot(p[0] - c[0], p[1] - c[1])); }); if (m > bd) { bd = m; b = c; } } P.push(b.concat(r() * 6.28, r() * 6.28, 0.7 + r())); e.push(S("circle", { r: o.r, fill: o.color }, g)); }
    return { g: g, y: function (km) { return mix(o.y0, o.y1, km / o.km); }, paint: function (t, up) { P.forEach(function (p, i) { e[i].setAttribute("cx", f2(p[0] + o.r * 0.8 * Math.sin(t * p[4] * 1.5 + p[2]))); e[i].setAttribute("cy", f2(p[1] + o.r * 0.8 * Math.sin(t * p[4] * 1.2 + p[3]))); if (up != null) op(e[i], clamp((up * 1.15 - (o.y0 - p[1]) / (o.y0 - o.y1)) * 9, 0, 1)); }); return this; } };
  }

  // ------------------------------------------------------------------ people
  function poses(parent, names, o) {
    var g = S("g", null, parent), z = window.V4_SIZES, k = o.k || (o.h ? o.h / z[names[0]][2] : o.w / z[names[0]][1]), P = names.map(function (n, i) { var a = (o.a && o.a[i]) || [0.5, 1]; return V4.pic(g, n, { w: z[n][1] * k, ax: a[0], ay: a[1], flip: o.flip, shadow: o.shadow }); });
    return { g: g, k: k, P: P, show: function (i) { P.forEach(function (p, j) { op(p.g, j === i ? 1 : 0); }); return this; }, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // way: px walked so far; the foot that stands does not slide
  function walk(parent, names, o) {
    o = Object.assign({ step: 0.42, lean: 2.4 }, o); var W = poses(parent, names, { h: o.h, a: o.foot, flip: o.flip, shadow: o.shadow }), st = o.step * o.h;
    return { g: W.g, h: o.h, step: st, at: function (x, y, way, q) { q = q || {}; var n = Math.floor(way / st), u = way / st - n, d = o.flip ? -1 : 1; W.show(((n % names.length) + names.length) % names.length); W.at(x + d * (n + 0.5) * st, y - o.h * 0.006 * Math.sin(Math.PI * u), { r: d * mix(-o.lean, o.lean, u) + (q.r || 0), s: q.s, o: q.o }); return this; }, stand: function (x, y, i, q) { W.show(i || 0); W.at(x, y, q); return this; } };
  }
  // a soft shadow on the ground
  function shade(parent, o) { o = o || {}; var e = S("ellipse", { fill: o.color || "#22303A", opacity: 0.2 }, parent); return { at: function (x, y, rx, a, ry) { e.setAttribute("cx", f2(x)); e.setAttribute("cy", f2(y)); e.setAttribute("rx", f2(Math.max(1, rx))); e.setAttribute("ry", f2(ry || Math.max(1, rx * 0.13))); op(e, a == null ? 0.2 : a); return this; } }; }
  // the wind under the blades: short strokes that run down and out. paint(t, x, y, w, fall, a)
  function wash(parent, o) { o = Object.assign({ n: 14, color: "#FFFFFF", w: 5, len: 60, seed: "wash" }, o || {}); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent); for (var i = 0; i < o.n; i++) P.push([S("path", { stroke: o.color, "stroke-width": o.w, "stroke-linecap": "round", fill: "none" }, g), (i + 0.5) / o.n * 2 - 1, r(), 0.8 + 0.5 * r()]); return { g: g, paint: function (t, x, y, w, fall, a) { op(g, a); if (a <= 0.004) return this; P.forEach(function (p) { var u = ((t * 0.9 * p[3] + p[2]) % 1 + 1) % 1, X = x + p[1] * w * (0.92 + 0.16 * u), Y = y + fall * u, l = o.len * Math.sin(Math.PI * clamp(u * 1.1, 0, 1)); p[0].setAttribute("d", "M" + f2(X) + "," + f2(Y) + " l" + f2(p[1] * l * 0.12) + "," + f2(l)); op(p[0], Math.sin(Math.PI * u) * 0.9); }); return this; } }; }
  // dust, leaves or snow that the wind blows away to both sides over the ground
  function dust(parent, o) { o = Object.assign({ n: 18, color: "#D79A72", r: 8, seed: "dust", up: 60 }, o || {}); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent); for (var i = 0; i < o.n; i++) P.push([o.leaf ? S("path", { d: "M-9,0 C-5,-6 5,-6 9,0 C5,5 -5,5 -9,0 Z", fill: Array.isArray(o.color) ? o.color[i % o.color.length] : o.color }, g) : S("circle", { r: f2(o.r * (0.5 + 0.8 * r())), fill: Array.isArray(o.color) ? o.color[i % o.color.length] : o.color }, g), i % 2 ? 1 : -1, r(), 0.7 + 0.6 * r(), r()]); return { g: g, paint: function (t, x, y, reach, a) { op(g, a); if (a <= 0.004) return this; P.forEach(function (p) { var u = ((t * 0.7 * p[3] + p[2]) % 1 + 1) % 1; xf(p[0], x + p[1] * reach * (0.12 + 0.88 * E.out2(u)), y - o.up * p[4] * Math.sin(Math.PI * u) - 6 * p[4], { r: o.leaf ? 360 * u * p[1] : 0, s: 1 + 0.6 * u }); op(p[0], Math.min(1, u * 6) * (1 - u) * 0.95); }); return this; } }; }
  function arc(cx, cy, r, a0, a1, k) { var P = [], n = Math.max(8, Math.round(Math.abs(a1 - a0) / 5)); for (var i = 0; i <= n; i++) { var a = mix(a0, a1, i / n) * D2; P.push([cx + r * Math.cos(a), cy + (k == null ? 1 : k) * r * Math.sin(a)]); } return P; }
  // an arrow along any line of points; .draw(0..1)
  function bow(parent, pts, o) { o = Object.assign({ color: RED, w: 11 }, o || {}); var P = V4.path(pts), g = S("g", null, parent), e = S("path", { stroke: o.color, "stroke-width": o.w, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g), h = S("path", { d: "M" + -o.w * 1.6 + "," + -o.w * 1.75 + " L" + o.w * 1.9 + ",0 L" + -o.w * 1.6 + "," + o.w * 1.75 + " Z", fill: o.color, "stroke-linejoin": "round", stroke: o.color, "stroke-width": 3 }, g); return { g: g, P: P, draw: function (u, a) { op(g, u > 0.01 ? (a == null ? 1 : a) : 0); if (u <= 0.01) return this; var L = P.L * Math.min(1, u), q = P.atL(L), b = P.atL(Math.max(0, L - o.w * 1.2)); e.setAttribute("d", P.part(0, Math.max(1, L - o.w * 1.1)) || "M-9999,0"); h.setAttribute("transform", "translate(" + f2(q[0]) + "," + f2(q[1]) + ") rotate(" + f2(Math.atan2(q[1] - b[1], q[0] - b[0]) / D2) + ")"); return this; } }; }

  // ------------------------------------------------------------------ why a tilted strip is pushed up: the strip seen from its end, in moving air
  // paint(t, {tilt: degrees, up: px, v: px per second, push: 0..1 the arrow on the strip, down: 0..1 the arrow of the air, o})
  function wing(parent, o) {
    o = Object.assign({ w: 860, h: 540, L: 250, th: 26, color: "#D8A55B", bg: "#DCEAEE", rows: 4, gap: 50, card: true }, o || {}); var g = S("g", null, parent), st = V4.stageOf(parent), id = "h8w-" + st.ctx.id + "-" + (wing.n = (wing.n || 0) + 1), i, j, Y = [], L = [];
    if (o.card) { S("path", { d: V4.rr(-o.w / 2, -o.h / 2, o.w, o.h, 10), fill: paper(parent, o.bg), stroke: "#FBF6E8", "stroke-width": 16, filter: lift(parent) }, g); S("path", { d: V4.rr(-o.w / 2 + 8, -o.h / 2 + 8, o.w - 16, o.h - 16, 6) }, S("clipPath", { id: id }, st.ctx.defs)); }
    var c = S("g", o.card ? { "clip-path": "url(#" + id + ")" } : null, g); for (i = 0; i < o.rows; i++) Y.push(-34 - i * o.gap, 34 + i * o.gap); Y.forEach(function () { L.push(S("path", { stroke: "#5F9CC4", "stroke-width": 7, "stroke-linecap": "round", fill: "none", "stroke-dasharray": "52 34" }, c)); });
    var b = S("g", null, c); S("path", { d: V4.rr(-o.L / 2, -o.th / 2, o.L, o.th, 6), fill: paper(parent, o.color), filter: lift(parent) }, b); var up = bow(c, [[0, -30], [0, -170]], { w: 15 }), dn = bow(c, [[-o.w * 0.33, 60], [-o.w * 0.36, 205]], { w: 15, color: BLUE });
    return { g: g, strip: b, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (t, q) { q = q || {}; var tilt = q.tilt || 0, y1 = -(q.up || 0), D = 330 * Math.sin(tilt * D2); xf(b, 0, y1, { r: -tilt }); up.g.setAttribute("transform", "translate(0," + f2(y1) + ")"); up.draw(q.push || 0); dn.draw(q.down || 0);
      L.forEach(function (e, i) { var y0 = Y[i], s = y0 < 0 ? -1 : 1, P = [], x, n = 26; for (j = 0; j <= n; j++) { x = mix(o.w / 2 + 40, -o.w / 2 - 40, j / n); var near = Math.exp(-Math.abs(y0 - y1) / 130), u = clamp((o.L * 0.45 - x) / (o.L * 1.5), 0, 1); u = u * u * (3 - 2 * u); P.push([x, y0 + s * 22 * Math.exp(-Math.pow(x / (o.L * 0.55), 2)) * near + D * u * near]); } e.setAttribute("d", V4.toD(P)); e.setAttribute("stroke-dashoffset", f2(-((t * (q.v || 420)) % 86))); op(e, q.air == null ? 1 : q.air); }); return this; } };
  }
  // ------------------------------------------------------------------ a screw that goes into wood; 0, 0 = the top of the wood; h = its length. paint(turn): it goes in by one thread with each turn
  function woodscrew(parent, h, o) {
    o = Object.assign({ w: 760, d: 380, steel: "#A7B1B6", dark: "#77848B" }, o || {}); var g = S("g", null, parent), p = h * 0.115, R = h * 0.115, r = h * 0.078, i, d = ""; S("path", { d: V4.rr(-o.w / 2, 0, o.w, o.d, 8), fill: paper(parent, "#C98F58"), filter: lift(parent) }, g); S("path", { d: V4.rr(-o.w / 2, 0, o.w, 26, 8), fill: paper(parent, "#DDAA70") }, g);
    for (i = 1; i < 6; i++) d += "M" + (-o.w / 2 + 14) + "," + f2(o.d * i / 6 + 10) + " q" + f2(o.w * 0.2) + "," + (i % 2 ? 16 : -12) + " " + f2(o.w * 0.45) + ",0 t" + f2(o.w * 0.5) + "," + (i % 2 ? -8 : 10) + " "; S("path", { d: d, stroke: "#A9713F", "stroke-width": 4, fill: "none", opacity: 0.7 }, g);
    var hole = S("path", { fill: "#7E5230" }, g), sc = S("g", null, g), body = S("path", { fill: paper(parent, o.steel), filter: lift(parent) }, sc), th = S("path", { stroke: o.dark, "stroke-width": f2(h * 0.018), fill: "none", "stroke-linecap": "round" }, sc), hd = S("path", { d: "M" + f2(-R * 1.9) + ",0 Q" + f2(-R * 1.7) + "," + f2(-R * 1.05) + " 0," + f2(-R * 1.1) + " Q" + f2(R * 1.7) + "," + f2(-R * 1.05) + " " + f2(R * 1.9) + ",0 Z", fill: paper(parent, o.steel), filter: lift(parent) }, sc), sl = S("rect", { y: f2(-R * 1.12), height: f2(R * 0.5), fill: "#5E6A71" }, sc);
    return { g: g, p: p, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (turn) { var y0 = -h + turn * p, fr = ((-turn % 1) + 1) % 1, A = [], B = [], T = "", j, y, k = function (y) { return y > h * 0.72 ? clamp((h - y) / (h * 0.28), 0, 1) : 1; };
      A.push([-r, 0]); B.push([r, 0]); for (j = 0; j < 10; j++) { y = (j + fr + 0.25) * p; if (y < h) A.push([-r * k(y - p * 0.22), y - p * 0.22], [-R * k(y), y], [-r * k(y + p * 0.22), y + p * 0.22]); y += p / 2; if (y < h) B.push([r * k(y - p * 0.22), y - p * 0.22], [R * k(y), y], [r * k(y + p * 0.22), y + p * 0.22]); if (y < h * 0.93) T += "M" + f2(-R * k(y - p / 2) * 0.9) + "," + f2(y - p / 2) + " L" + f2(R * k(y) * 0.9) + "," + f2(y) + " "; }
      body.setAttribute("d", "M" + A.concat([[0, h]], B.reverse()).map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L") + " Z"); th.setAttribute("d", T); var c = Math.cos(turn * TAU); sl.setAttribute("x", f2(-R * 1.5 * Math.abs(c) - 5)); sl.setAttribute("width", f2(R * 3 * Math.abs(c) + 10)); xf(sc, 0, y0); var e = y0 + h; hole.setAttribute("d", e > 4 ? "M" + f2(-R * 1.02) + ",0 L" + f2(-R * 1.02) + "," + f2(Math.max(2, e - h * 0.26)) + " L0," + f2(e + 5) + " L" + f2(R * 1.02) + "," + f2(Math.max(2, e - h * 0.26)) + " L" + f2(R * 1.02) + ",0 Z" : "M0,0"); return this; } };
  }

  // the hand with the quill and the whole arm below it; its place is the tip of the pen
  function penhand(parent, w) { var g = S("g", null, parent), h = w * window.V4_SIZES["quill-leo"][2] / window.V4_SIZES["quill-leo"][1], P = function (u, v, t) { return f2(u * w + 0.96 * t) + "," + f2((v - 0.36) * h + t); }; S("path", { d: "M" + P(0.592, 0.96, 0) + " L" + P(0.985, 0.96, 0) + " L" + P(0.985, 0.96, 1600) + " L" + P(0.592, 0.96, 1600) + " Z", fill: paper(parent, "#AE605C"), filter: lift(parent) }, g); V4.pic(g, "quill-leo", { w: w, ax: 0.002, ay: 0.36, shadow: true }); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }

  // a hand and its whole sleeve: the pictures end soon behind the cuff, the sleeve goes on out of the frame. ARM: the two ends of the cut (parts of the picture), the way of the arm, its colour
  var ARM = { "hand-wire": [[[0.95, 0.488], [0.91, 0.985], [1, 0.2]], "#B4625E"], "hand-let": [[[0.95, 0.3], [0.95, 0.985], [1, 0.17]], "#B4625E"], "glove-wire": [[[0.95, 0.47], [0.93, 0.985], [1, 0.2]], "#F2E5CA"], "glove-let": [[[0.95, 0.275], [0.95, 0.985], [1, 0.17]], "#F2E5CA"], joystick: [[[0.04, 0.135], [0.04, 0.512], [-1, 0.02]], "#9CB1C0", [[0.04, 0.6], [0.04, 0.975], [-1, 0.04]]], "hand-block": [[[0.75, 0.03], [0.96, 0.262], [1, -0.52]], "#E2BB53"] };
  function hand(parent, name, o) {
    o = Object.assign({ ax: 0.5, ay: 0.5 }, o || {}); var g = S("g", null, parent), z = window.V4_SIZES[name], W = o.w || o.h * z[1] / z[2], H = W * z[2] / z[1], A = ARM[name]; [A[0], A[2]].forEach(function (e) { if (!e) return; var P = function (q, t) { return f2((q[0] - o.ax) * W + e[2][0] * t) + "," + f2((q[1] - o.ay) * H + e[2][1] * t); }; S("path", { d: "M" + P(e[0], 0) + " L" + P(e[0], 2000) + " L" + P(e[1], 2000) + " L" + P(e[1], 0) + " Z", fill: paper(parent, A[1]) }, g); });
    var im = V4.pic(g, name, { w: W, ax: o.ax, ay: o.ay }); return { g: g, im: im, W: W, H: H, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  window.V4_SIZES["ban/toy-hang"] = window.V4_SIZES["toy-hang"]; // today's thing for the channel intro
  window.H8 = { turns: turns, rotor: rotor, machine: machine, MACH: M, toy: toy, screw: screw, foot: foot, page: page, answered: answered, desk: desk, sheet: sheet, scribble: scribble, ring: ring, tick: tick, box: box, air: air, poses: poses, walk: walk, shade: shade, wash: wash, dust: dust, arc: arc, bow: bow, wing: wing, woodscrew: woodscrew, penhand: penhand, hand: hand, ICON: ICON, ICONS: ICONS, ASK: ASK, RED: RED, BLUE: BLUE, GREEN: GREEN, INK: INK, paper: paper, lift: lift };
})();
