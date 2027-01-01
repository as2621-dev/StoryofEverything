/* Story of Everything ep-004 "The Cable", cuts v4 and v5: the shared scene library.
 *
 * Every v4 scene is a pure function of its own clock. V4.scene(id, LEN, opts) makes the stage and one clock tween;
 * sc.on(fn, from, to) registers a painter that gets the local time t; sc.world(from, to) makes a group that exists only in
 * that span; sc.done() registers the timeline. Nothing keeps state between frames, so any frame can be seeked on its own.
 * Kit calls (titles, dates, labels) can be mixed in on sc.tl.
 * Load after kit.js, c1/icons.js, c1/signal.js and v4/sizes.js (globes also need the d3 and topojson vendor files).
 */
(function () {
  "use strict";
  var S = SIG.S, f2 = SIG.f2, rr = SIG.rr, toD = SIG.toD, CI = SIG.colors;
  var C = {
    ink: "#242018", cream: "#F4EFE2", paper: "#E7DEC8", red: "#C03F27", navy: "#14222E", night: "#101C28", gold: "#E2AF51",
    copper: CI.copper, copperLight: "#F0A25E", copperDark: CI.copperDark, gum: CI.gum, gumDark: CI.gumDark, gumSheen: CI.gumSheen,
    hemp: CI.hemp, armour: CI.armour, armourDark: CI.armourDark, teal: CI.teal, tealLight: CI.tealLight, glass: CI.glass, glassEdge: CI.glassEdge,
    sea: ["#A6BFCB", "#8BADBA", "#7A9CAC", "#557789", "#445D6E", "#2E465B", "#21324C", "#16243C", "#111D34"],
    soil: ["#8B6850", "#71583C", "#5C4630"], green: "#A9B587", greenDark: "#7E9460"
  };

  // ------------------------------------------------------------------ numbers
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function mix(a, b, u) { return Array.isArray(a) ? a.map(function (v, i) { return v + (b[i] - v) * u; }) : a + (b - a) * u; }
  var E = {
    lin: function (u) { return u; }, sine: function (u) { return 0.5 - 0.5 * Math.cos(Math.PI * u); },
    in2: function (u) { return u * u; }, out2: function (u) { return 1 - (1 - u) * (1 - u); }, io2: function (u) { return u < 0.5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u); },
    in3: function (u) { return u * u * u; }, out3: function (u) { return 1 - Math.pow(1 - u, 3); }, io3: function (u) { return u < 0.5 ? 4 * u * u * u : 1 - 4 * Math.pow(1 - u, 3); },
    out5: function (u) { return 1 - Math.pow(1 - u, 5); },
    back: function (u) { var s = 1.6, v = u - 1; return 1 + (s + 1) * v * v * v + s * v * v; }
  };
  // progress 0..1 between two times
  function seg(t, a, b, e) { return (e || E.sine)(clamp((t - a) / (b - a), 0, 1)); }
  // 1 inside [a, b], fading in over fi after a and out over fo before b
  function win(t, a, b, fi, fo) { return Math.min(seg(t, a, a + (fi || 0.3)), 1 - seg(t, b - (fo || 0.3), b)); }
  // piecewise value: keys [[t, value, ease into this key], ...]; values are numbers or arrays
  function track(t, k) {
    if (t <= k[0][0]) return k[0][1];
    for (var i = 1; i < k.length; i++) if (t < k[i][0]) return mix(k[i - 1][1], k[i][1], (k[i][2] || E.sine)((t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])));
    return k[k.length - 1][1];
  }
  // smooth value through keys [[t, value], ...]: the camera never stops at a key (Hermite, flat at both ends)
  function spline(t, k) {
    var n = k.length;
    if (t <= k[0][0]) return k[0][1];
    if (t >= k[n - 1][0]) return k[n - 1][1];
    var i = 1; while (t >= k[i][0]) i++;
    var one = function (g) {
      var m = function (j) {
        if (j === 0 || j === n - 1) return 0;
        var d0 = (g(j) - g(j - 1)) / (k[j][0] - k[j - 1][0]), d1 = (g(j + 1) - g(j)) / (k[j + 1][0] - k[j][0]);
        return d0 * d1 <= 0 ? 0 : 3 * d0 * d1 / (Math.max(d0, d1) + 2 * Math.min(d0, d1)) * (d0 < 0 ? 1 : 1);
      };
      var h = k[i][0] - k[i - 1][0], u = (t - k[i - 1][0]) / h, u2 = u * u, u3 = u2 * u;
      return (2 * u3 - 3 * u2 + 1) * g(i - 1) + (u3 - 2 * u2 + u) * h * m(i - 1) + (-2 * u3 + 3 * u2) * g(i) + (u3 - u2) * h * m(i);
    };
    return Array.isArray(k[0][1]) ? k[0][1].map(function (_, a) { return one(function (j) { return k[j][1][a]; }); }) : one(function (j) { return k[j][1]; });
  }
  // a hand-placed landing at time a: scale with a small overshoot, and a fast fade
  function land(t, a, d) { var u = clamp((t - a) / (d || 0.4), 0, 1); return { s: 0.55 + 0.45 * E.back(u), o: clamp((t - a) / 0.1, 0, 1) }; }

  // ------------------------------------------------------------------ svg pieces
  function xf(g, x, y, q) {
    q = q || {};
    var sx = (q.s == null ? 1 : q.s) * (q.sx == null ? 1 : q.sx), sy = (q.s == null ? 1 : q.s) * (q.sy == null ? 1 : q.sy);
    g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")" + (q.r ? " rotate(" + f2(q.r) + ")" : "") + (sx !== 1 || sy !== 1 ? " scale(" + f2(sx * 100) / 100 + "," + f2(sy * 100) / 100 + ")" : ""));
    if (q.o != null) op(g, q.o);
  }
  function op(g, o) {
    if (o <= 0.004) { if (g.__off !== 1) { g.setAttribute("display", "none"); g.__off = 1; } return; }
    if (g.__off !== 0) { g.removeAttribute("display"); g.__off = 0; }
    g.setAttribute("opacity", o >= 0.996 ? 1 : f2(o));
  }
  var stageOf = function (el) { while (el) { if (el.__stage) return el.__stage; el = el.parentNode; } return null; };
  // one of the paper pictures; o: { w | h, ax, ay (anchor 0..1, default centre), flip, shadow }
  function pic(parent, name, o) {
    o = o || {};
    var z = window.V4_SIZES[name]; if (!z) throw new Error("V4.pic: no picture " + name);
    var w = o.w || o.h * z[1] / z[2], h = w * z[2] / z[1], ax = o.ax == null ? 0.5 : o.ax, ay = o.ay == null ? 0.5 : o.ay;
    var g = S("g", o.shadow ? { filter: Kit.filter(stageOf(parent).svg, "lift") } : null, parent);
    var im = S("image", { href: "assets/" + z[0], x: f2(-ax * w), y: f2(-ay * h), width: f2(w), height: f2(h), preserveAspectRatio: "none", transform: o.flip ? "scale(-1,1)" : null }, g);
    return { g: g, im: im, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, o: function (v) { op(g, v); } };
  }
  // ends a landscape picture in the slope of a hill, not in a straight cut. side: -1 its left end, 1 its right end; o: { w: how much of its width, g: the ground, t: the top of the slope, u: how far from that end the slope starts, b: where the picture is cut below } (parts of the picture)
  function hillEnd(im, side, o) {
    var n = function (a) { return +im.getAttribute(a); }, x = n("x"), y = n("y"), w = n("width"), h = n("height"), st = stageOf(im), id = "v4h-" + st.ctx.id + "-" + (st.__he = (st.__he || 0) + 1);
    var X = function (u) { u += o.u || 0; return f2(side < 0 ? x + u * w : x + w - u * w); }, Y = function (v) { return f2(y + v * h); };
    S("path", { d: "M" + X(0) + "," + Y(o.g) + " C" + X(o.w * 0.45) + "," + Y(o.g) + " " + X(o.w * 0.5) + "," + Y(o.t) + " " + X(o.w) + "," + Y(o.t) + " V" + Y(-0.1) + " H" + X(1.01) + " V" + Y(o.b || 1.1) + " H" + X(0) + " Z" }, S("clipPath", { id: id }, st.ctx.defs));
    im.setAttribute("clip-path", "url(#" + id + ")");
  }
  var GR = {
    teal: [[0, "#F2FFFC", 1], [0.2, "#8FE3D4", 0.95], [0.45, "#3FB3A2", 0.45], [1, "#3FB3A2", 0]],
    copper: [[0, "#FFF6E2", 1], [0.2, "#FFC98A", 0.95], [0.45, "#E08A45", 0.45], [1, "#D9772F", 0]],
    warm: [[0, "#FFF3CF", 0.9], [0.4, "#F2C766", 0.4], [1, "#F2C766", 0]],
    white: [[0, "#FFFFFF", 0.9], [0.4, "#FFFFFF", 0.35], [1, "#FFFFFF", 0]],
    red: [[0, "#FFD9CC", 1], [0.25, "#E8604A", 0.85], [1, "#C03F27", 0]],
    dark: [[0, "#0B1118", 0.7], [0.6, "#0B1118", 0.35], [1, "#0B1118", 0]]
  };
  function grad(el, kind) {
    var st = stageOf(el); st.__gr = st.__gr || {};
    if (!st.__gr[kind]) {
      var id = "v4g-" + st.ctx.id + "-" + kind, g = S("radialGradient", { id: id }, st.ctx.defs);
      GR[kind].forEach(function (s) { S("stop", { offset: s[0], "stop-color": s[1], "stop-opacity": s[2] }, g); });
      st.__gr[kind] = "url(#" + id + ")";
    }
    return st.__gr[kind];
  }
  // a soft light (radial gradient disc)
  function glow(parent, kind, r) {
    var c = S("circle", { r: r, fill: grad(parent, kind || "teal") }, parent);
    return { g: c, at: function (x, y, o, s) { c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); if (s != null) c.setAttribute("r", f2(Math.max(0, r * s))); op(c, o == null ? 1 : o); return this; } };
  }
  // letter widths of Newsreader (1000 units): weight 500 and 700
  var W5 = { " ": 221, "!": 266, "%": 798, "'": 193, "’": 236, "(": 277, ")": 277, "+": 530, ",": 240, "-": 338, ".": 234, "/": 392, ":": 260, "?": 452, "→": 900, "·": 248, "×": 530, A: 723, B: 660, C: 703, D: 769, E: 655, F: 602, G: 756, H: 815, I: 350, J: 430, K: 750, L: 614, M: 1002, N: 765, O: 784, P: 628, Q: 784, R: 676, S: 560, T: 692, U: 773, V: 702, W: 996, X: 727, Y: 696, Z: 645, a: 478, b: 558, c: 449, d: 568, e: 470, f: 354, g: 501, h: 572, i: 282, j: 256, k: 555, l: 274, m: 848, n: 580, o: 538, p: 572, q: 557, r: 406, s: 393, t: 358, u: 554, v: 537, w: 764, x: 524, y: 535, z: 448 };
  function textW(s, size, font, ls) {
    s = String(s);
    if (font === "mono") return s.length * size * 0.6 + (s.length - 1) * (ls || 0) * size;
    var w = 0; for (var i = 0; i < s.length; i++) w += W5[s[i]] || 590;
    return w * size / 1000 * 1.05 + (s.length - 1) * (ls || 0) * size;
  }
  // svg text; o: { x, y, size, font: serif|mono, w (weight), fill, a (anchor), ls (em), halo, hw, italic }
  function txt(parent, s, o) {
    o = o || {};
    var g = S("g", null, parent), mono = o.font === "mono";
    var t = S("text", { x: o.x || 0, y: o.y || 0, "text-anchor": o.a || "middle", "font-family": mono ? "IBM Plex Mono" : "Newsreader", "font-size": o.size || 40, "font-weight": o.w || 700, fill: o.fill || C.ink, "font-style": o.italic ? "italic" : null,
      "letter-spacing": o.ls ? f2(o.ls * (o.size || 40)) : null }, g);
    if (o.halo) { t.setAttribute("stroke", o.halo); t.setAttribute("stroke-width", o.hw || 10); t.setAttribute("stroke-linejoin", "round"); t.setAttribute("paint-order", "stroke"); }
    t.textContent = s;
    return { g: g, el: t, at: function (x, y, q) { xf(g, x, y, q); return this; }, o: function (v) { op(g, v); return this; }, set: function (v) { if (t.textContent !== v) t.textContent = v; return this; } };
  }
  // a line of words that land one by one in their final places; list [[word, time, colour?], ...]; returns a painter
  function words(parent, list, o) {
    var h = txt(parent, "", o), sp = list.map(function (w, i) { var e = S("tspan", { fill: w[2] || null, "fill-opacity": 0, "font-style": w[3] ? "italic" : null }, h.el); e.textContent = (i ? " " : "") + w[0]; return e; });
    h.paint = function (t) { list.forEach(function (w, i) { var u = f2(clamp((t - w[1] + 0.04) / 0.16, 0, 1)); sp[i].setAttribute("fill-opacity", u); if (o.halo) sp[i].setAttribute("stroke-opacity", u); }); return h; };
    return h;
  }
  // a paper tag with one or two lines; o: { size, font, fill, color, sub, pad, point: "down"|"up"|null, w }
  function tag(parent, s, o) {
    o = o || {};
    var st = stageOf(parent), size = o.size || 44, pad = o.pad == null ? size * 0.5 : o.pad, font = o.font || "serif", ls = font === "mono" ? 0.06 : 0;
    var w = o.w || Math.max(textW(s, size, font, ls), o.sub ? textW(o.sub, size * 0.5, "mono", 0.1) : 0) + pad * 2, h = size * 1.24 + pad * 0.7 + (o.sub ? size * 0.66 : 0);
    var g = S("g", null, parent), d = rr(-w / 2, -h / 2, w, h, 7);
    if (o.point === "down") d += " M-16," + f2(h / 2 - 1) + " L0," + f2(h / 2 + 20) + " L16," + f2(h / 2 - 1) + "Z";
    if (o.point === "up") d += " M-16," + f2(-h / 2 + 1) + " L0," + f2(-h / 2 - 20) + " L16," + f2(-h / 2 + 1) + "Z";
    S("path", { d: d, fill: Kit.paperFill(st.svg, o.fill || C.cream), filter: Kit.filter(st.svg, "lift") }, g);
    var y0 = -h / 2 + pad * 0.35 + size * 0.98;
    var t = txt(g, s, { y: f2(y0), size: size, font: font, w: o.weight || (font === "mono" ? 600 : 700), fill: o.color || C.ink, ls: ls });
    if (o.sub) txt(g, o.sub, { y: f2(y0 + size * 0.62), size: size * 0.5, font: "mono", w: 600, fill: o.subColor || "#6A5F4A", ls: 0.1 });
    return { g: g, w: w, h: h, text: t, at: function (x, y, q) { xf(g, x, y, q); return this; }, o: function (v) { op(g, v); return this; } };
  }

  // ------------------------------------------------------------------ lines and things that run along them
  function cum(pts) { var a = [0]; for (var i = 1; i < pts.length; i++) a.push(a[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); return a; }
  function along(pts, acc, d) {
    d = clamp(d, 0, acc[acc.length - 1]);
    var lo = 0, hi = acc.length - 1; while (lo < hi - 1) { var m = (lo + hi) >> 1; if (acc[m] <= d) lo = m; else hi = m; }
    var k = (d - acc[lo]) / ((acc[hi] - acc[lo]) || 1);
    return [pts[lo][0] + (pts[hi][0] - pts[lo][0]) * k, pts[lo][1] + (pts[hi][1] - pts[lo][1]) * k, Math.atan2(pts[hi][1] - pts[lo][1], pts[hi][0] - pts[lo][0]) * 180 / Math.PI];
  }
  function part(pts, acc, a, b) { // the piece of a polyline between two lengths
    if (b - a < 0.5) return null;
    var out = [along(pts, acc, a)];
    for (var i = 0; i < pts.length; i++) if (acc[i] > a && acc[i] < b) out.push(pts[i]);
    out.push(along(pts, acc, b));
    return out;
  }
  function path(pts) {
    var acc = cum(pts), L = acc[acc.length - 1];
    return { pts: pts, acc: acc, L: L, d: toD(pts), at: function (u) { return along(pts, acc, u * L); }, atL: function (d) { return along(pts, acc, d); }, part: function (a, b) { var p = part(pts, acc, clamp(a, 0, L), clamp(b, 0, L)); return p ? toD(p) : ""; } };
  }
  // a run of dots (electricity) or dashes (light) along a path P made by V4.path
  // o: { color, r (dot radius), gap, dash (0 = dots), halo (0..1) }; paint(t, a, b, alpha): shown from length a to b, moved by `shift` px
  function flow(parent, P, o) {
    o = o || {};
    var r = o.r || 5, gap = o.gap || r * 5, dash = o.dash || 0.01, g = S("g", null, parent), col = o.color || C.copperLight;
    var at = { fill: "none", stroke: col, "stroke-linecap": "round", "stroke-linejoin": "round", "stroke-dasharray": dash + " " + f2(gap) };
    var halo = o.halo === 0 ? null : S("path", Object.assign({ "stroke-width": r * 5, opacity: o.halo || 0.28 }, at), g);
    var line = S("path", Object.assign({ "stroke-width": r * 2 }, at), g);
    return { g: g, paint: function (shift, a, b, alpha) {
      var A = clamp(a == null ? 0 : a, 0, P.L), B = clamp(b == null ? P.L : b, 0, P.L), al = alpha == null ? 1 : alpha;
      if (B - A < 1 || al <= 0.004) { op(g, 0); return; }
      var d = P.part(A, B), off = f2(((A - shift) % (gap + dash) + gap + dash) % (gap + dash));
      line.setAttribute("d", d); line.setAttribute("stroke-dashoffset", off);
      if (halo) { halo.setAttribute("d", d); halo.setAttribute("stroke-dashoffset", off); }
      op(g, al);
    } };
  }
  // a wire or cable drawn as stacked strokes: layers [[color, width], ...]; draw(a, b) shows only that length
  function wire(parent, P, layers) {
    var g = S("g", null, parent), ps = layers.map(function (l) { return S("path", { d: P.d, fill: "none", stroke: l[0], "stroke-width": l[1], "stroke-linecap": "round", "stroke-linejoin": "round", opacity: l[2] == null ? null : l[2] }, g); });
    return { g: g, ps: ps, draw: function (a, b) { var d = P.part(a, b); ps.forEach(function (p) { p.setAttribute("d", d || "M0,0"); p.setAttribute("visibility", d ? "visible" : "hidden"); }); return this; }, o: function (v) { op(g, v); } };
  }
  function sag(a, b, k, n) { var o = []; n = n || 14; for (var i = 0; i <= n; i++) { var u = i / n; o.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + k * 4 * u * (1 - u)]); } return o; }
  // telegraph poles with one sagging wire; xs = pole positions, y = ground, h = pole height
  function poleLine(parent, o) {
    var gw = S("g", null, parent), gp = S("g", null, parent), h = o.h, w = h * 384 / 973, pts = [], tops = [], k = o.sag == null ? h * 0.12 : o.sag;
    var y = typeof o.y === "function" ? o.y : function () { return o.y; };
    var ps = o.xs.map(function (x, i) {
      var p = pic(gp, "pole", { h: h, ay: 0.985 }), top = y(x) - h * 0.94; p.at(x, y(x));
      tops.push([x, top]);
      if (i) pts = pts.concat(sag([o.xs[i - 1] + w * 0.385, y(o.xs[i - 1]) - h * 0.94], [x - w * 0.385, top], k).slice(0));
      return p;
    });
    if (o.lead) pts = sag([o.lead[0], o.lead[1]], [o.xs[0] - w * 0.385, tops[0][1]], k).concat(pts);
    if (o.tail) pts = pts.concat(sag([o.xs[o.xs.length - 1] + w * 0.385, tops[tops.length - 1][1]], [o.tail[0], o.tail[1]], k));
    var P = path(pts), wr = wire(gw, P, [["#3A2B1C", h * 0.013], [C.copper, h * 0.007]]);
    return { P: P, wire: wr, poles: ps, tops: tops, gp: gp, gw: gw, w: w, lenAt: function (x) { for (var i = 0; i < pts.length; i++) if (pts[i][0] >= x) return P.acc[i]; return P.L; },
      rise: function (i, u) { var q = E.back(clamp(u, 0, 1)); ps[i].at(o.xs[i], y(o.xs[i]) + (1 - q) * h * 0.25, { sy: Math.max(0.02, q), o: u > 0.02 ? 1 : 0 }); } };
  }
  // expanding rings where something lands
  function rings(parent, color, n) {
    var cs = []; for (var i = 0; i < (n || 3); i++) cs.push(S("circle", { fill: "none", stroke: color || C.teal, "stroke-width": 6 }, parent));
    return function (t, t0, x, y, r) { cs.forEach(function (c, i) { var u = (t - t0 - i * 0.14) / 0.85; if (u <= 0 || u >= 1) { op(c, 0); return; } c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); c.setAttribute("r", f2(8 + (r - 8) * E.out2(u))); op(c, 0.95 * (1 - u)); }); };
  }
  // radio: wave fronts leaving a point towards another; paint(t, x0, y0, x1, y1, alpha)
  function radio(parent, o) {
    o = o || {}; var n = o.n || 7, ps = [], g = S("g", null, parent); for (var i = 0; i < n; i++) ps.push(S("path", { fill: "none", stroke: o.color || C.teal, "stroke-width": o.w || 7, "stroke-linecap": "round" }, g));
    return { g: g, paint: function (t, x0, y0, x1, y1, alpha, front) {
      var D = Math.hypot(x1 - x0, y1 - y0), a0 = Math.atan2(y1 - y0, x1 - x0), sp = o.speed || 700, gap = o.gap || 90, reach = front == null ? D : D * front;
      op(g, alpha == null ? 1 : alpha);
      ps.forEach(function (p, i) {
        var d = ((t * sp + i * gap) % (n * gap)), h = (o.spread || 0.3) * (1 - 0.6 * d / D);
        if (d < 14 || d > reach) { p.setAttribute("opacity", 0); return; }
        p.setAttribute("d", "M" + f2(x0 + d * Math.cos(a0 - h)) + "," + f2(y0 + d * Math.sin(a0 - h)) + " A" + f2(d) + "," + f2(d) + " 0 0 1 " + f2(x0 + d * Math.cos(a0 + h)) + "," + f2(y0 + d * Math.sin(a0 + h)));
        p.setAttribute("opacity", f2(Math.min(1, d / 70) * Math.min(1, (reach - d) / 60 + 0.25)));
      });
    } };
  }

  // ------------------------------------------------------------------ scenes, worlds, camera
  function scene(id, LEN, o) {
    var root = document.querySelector('[data-composition-id="' + id + '"]'), tl = gsap.timeline({ paused: true });
    var st = Kit.stage(root, Object.assign({ theme: "cream", channel: "STORY OF EVERYTHING INTERESTING", reasons: V4.reasons, active: -1 }, o || {}));
    // the chapter's name under its icon, large enough to read on a phone, kept inside the row of icons
    ((st.reasons && st.reasons.items) || []).forEach(function (it, i) {
      var tx = it.label.textContent, w = tx.length * 17 + 16, e = it.label.style, p = document.createElement("span"); it.label.textContent = ""; it.label.appendChild(p); p.textContent = tx; p.setAttribute("data-layout-allow-overlap", "");
      e.fontSize = "25px"; e.letterSpacing = "0.08em"; e.width = w + "px"; e.left = f2(Math.max(0, Math.min(398 - w, i * 82 + 35 - w / 2))) + "px"; e.top = "-4px";
      p.style.cssText = "display:block;color:#242018;background:#F4EFE2;border-radius:3px;padding:5px 0 5px 2px;box-shadow:0 2px 4px rgba(20,16,8,0.25)";
    });
    var fns = [], clk = { t: 0 }, T0 = (o && o.t0) || 0; // t0: every time given to and by this scene counts from the chapter's start
    // A painter that is left (its time is over, or a jump back before its start) is called once more at that edge, before the others paint: a render worker sees
    // only every sixth frame, and without this a thing that leaves in the last moments of its painter's time stayed on that worker's frames.
    function paint() {
      var t = clk.t + T0, i, f;
      for (i = 0; i < fns.length; i++) { f = fns[i]; if (f[3] && (t < f[1] - 1e-6 || t > f[2] + 1e-6)) { f[3] = false; f[0](t < f[1] ? f[1] : f[2]); } }
      for (i = 0; i < fns.length; i++) { f = fns[i]; if (t >= f[1] - 1e-6 && t <= f[2] + 1e-6) { f[3] = true; f[0](t); } }
    }
    var sc = { id: id, st: st, tl: tl, LEN: LEN, top: st.top, svg: st.svg, T: function (t) { return t - T0; } };
    sc.on = function (fn, a, b) { fns.push([fn, a == null ? -1 : a, b == null ? 1e9 : b]); return sc; };
    // a group that exists only for a <= t < b (fades: fi after a, fo before b)
    sc.world = function (a, b, o2) {
      o2 = o2 || {}; var g = S("g", null, o2.parent || st.top); g.__from = a;
      sc.on(function (t) { op(g, t < a || t >= b ? 0 : Math.min(o2.fi ? seg(t, a, a + o2.fi) : 1, o2.fo ? 1 - seg(t, b - o2.fo, b) : 1)); });
      return g;
    };
    sc.date = function (t, s) { (st.date || Kit.dateLabel(st, "")).set(tl, Math.max(0, t - T0 - 0.12), s, 0.26); return sc; };
    sc.theme = function (t, to, dur) { Kit.themeFlip(tl, t - T0, { to: to, stage: st, dur: dur || 0.4 }); return sc; };
    // window.V4MAPS[id] = { k: [[new time on this scene's own span, old time], ... every 0.1 s], L: length, wipe: seconds } (lib5.py): the scene was
    // drawn in the times of the v4 narration; the film's clock drives its clock through k, so every word still meets its picture.
    sc.done = function () {
      paint(); tl.fromTo(clk, { t: 0 }, { t: LEN, duration: LEN, ease: "none", immediateRender: false, lazy: false, onUpdate: paint }, 0);
      var out = tl, M = (window.V4MAPS || {})[id];
      if (M && (M.k || M.wipe)) {
        var k = M.k, L2 = k ? M.L : LEN, c2 = { t: 0 }, at = function (x) { if (!k) return x; var i = Math.min(k.length - 2, Math.max(0, Math.floor(x * 10))); while (i > 0 && k[i][0] > x) i--; while (i < k.length - 2 && k[i + 1][0] < x) i++; var p = k[i], q = k[i + 1]; return p[1] + (q[1] - p[1]) * clamp((x - p[0]) / ((q[0] - p[0]) || 1), 0, 1) - T0; };
        var go = function () { tl.time(Math.min(LEN, Math.max(0.0005, at(c2.t)))); }; go();
        out = gsap.timeline({ paused: true });
        out.fromTo(c2, { t: 0 }, { t: L2, duration: L2, ease: "none", immediateRender: false, lazy: false, onUpdate: go }, 0);
        if (M.wipe) wipe({ st: st, tl: out }, M.wipe);
      }
      (window.__timelines = window.__timelines || {})[id] = out; return out; };
    return sc;
  }
  // camera over layers [[group, factor], ...]: world point (x, y) sits at the frame centre at scale s; ref = where all layers line up
  function cam(layers, ref) {
    ref = ref || [960, 540];
    return function (c) {
      layers.forEach(function (L) {
        var f = L[1], s = 1 + (c.s - 1) * (L[2] == null ? f : L[2]), x = ref[0] + (c.x - ref[0]) * f, y = ref[1] + (c.y - ref[1]) * (L[3] == null ? f : L[3]);
        L[0].setAttribute("transform", "translate(960,540)" + (c.r ? " rotate(" + f2(c.r) + ")" : "") + " scale(" + Math.round(s * 1e5) / 1e5 + ") translate(" + f2(-x) + "," + f2(-y) + ")");
      });
      return c;
    };
  }
  // the next sheet of paper pushes the last one off; returns a painter. dir: 1 = to the left, -1 = to the right; axis "x" | "y"
  function slide(sc, out, inn, t0, dur, axis, dir) {
    var st = sc.st, id = "v4s-" + st.ctx.id, ax = axis || "x", D = ax === "x" ? 1940 : 1100, dd = dir || 1;
    if (!document.getElementById(id)) { var cp = S("clipPath", { id: id }, st.ctx.defs); S("rect", { x: 0, y: 0, width: 1920, height: 1080 }, cp); }
    var wrap = function (g) { var w = S("g", { "clip-path": "url(#" + id + ")" }); g.parentNode.insertBefore(w, g); w.appendChild(g); return w; };
    var under = !inn.__wrap, o = out.__wrap || (out.__wrap = wrap(out)), i = inn.__wrap || (inn.__wrap = wrap(inn));
    var edge = S("rect", ax === "x" ? { x: -13, y: -20, width: 26, height: 1120, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") } : { x: -20, y: -13, width: 1960, height: 26, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") }, st.top);
    var first = out.__slid, fresh = inn.__from != null && (inn.__from > t0 - 0.3 || inn.__from < 0); inn.__slid = true; // fresh: a sheet that was not on stage yet waits outside the frame
    var T = function (g, v) { g.setAttribute("transform", ax === "x" ? "translate(" + f2(v) + ",0)" : "translate(0," + f2(v) + ")"); };
    sc.on(function (t) {
      if (t < t0) { if (!first) T(o, 0); if (fresh) T(i, dd * D); else if (under) T(i, 0); op(edge, 0); return; } // a sheet that itself slid in is placed by that earlier slide
      if (t > t0 + dur) { T(i, 0); T(o, -dd * D); op(edge, 0); return; } // every state is set for every t: the frames are rendered in several runs at once
      var d = D * seg(t, t0, t0 + dur, E.io2) * dd; T(o, -d); T(i, dd * D - d); T(edge, (dd > 0 ? D - 10 : -(D - (ax === "x" ? 1930 : 1090))) - d + (dd > 0 ? 0 : 0)); op(edge, 1);
    });
  }

  // the whole scene comes in behind the edge of a paper sheet, over the scene before it (the icon bar and the wordmark stay put,
  // because both scenes draw them in the same place). Use it instead of st.fadeIn. axis "x" | "y"
  function wipe(sc, dur, axis) {
    var st = sc.st, y = axis === "y", hid = y ? "inset(1080px 0px 0px 0px)" : "inset(0px 0px 0px 1920px)", d = dur || 0.42, svg = S("svg", { viewBox: "0 0 1920 1080", width: 1920, height: 1080, style: "position:absolute;left:0;top:0;pointer-events:none" }, st.el);
    if (st.chrome && st.chrome.parentNode === st.el) st.el.insertBefore(svg, st.chrome);
    var e = S("rect", y ? { x: -20, y: -4, width: 1960, height: 17, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") } : { x: -4, y: -20, width: 17, height: 1120, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") }, svg);
    sc.tl.fromTo(st.el, { clipPath: hid }, { clipPath: "inset(0px 0px 0px 0px)", duration: d, ease: "power1.inOut", immediateRender: true }, 0.02);
    sc.tl.fromTo(e, { x: y ? 0 : 1920, y: y ? 1080 : 0 }, { x: 0, y: 0, duration: d, ease: "power1.inOut", immediateRender: true }, 0.02);
    sc.tl.set(svg, { opacity: 0 }, 0.02 + d);
  }
  // a round hole opens in the picture and the next place is behind it (a map pin that opens into the place itself).
  // x, y: numbers or functions of t; o: { close: true } = the picture itself shrinks into a round hole and is gone
  function iris(sc, g, t0, dur, x, y, o) {
    o = o || {}; var st = sc.st, id = "v4i-" + st.ctx.id + "-" + (iris.n = (iris.n || 0) + 1), cp = S("clipPath", { id: id }, st.ctx.defs), c = S("circle", { r: 1 }, cp);
    var w = S("g"); var top = g.__wrap || g; top.parentNode.insertBefore(w, top); w.appendChild(top);
    var ring = S("circle", { fill: "none", stroke: o.ring || "#F4EFE2", "stroke-width": 24, filter: Kit.filter(st.svg, "lift") }); w.parentNode.insertBefore(ring, w.nextSibling);
    var fx = typeof x === "function" ? x : function () { return x; }, fy = typeof y === "function" ? y : function () { return y; };
    sc.on(function (t) {
      var u = clamp((t - t0) / dur, 0, 1), in_ = u > 0 && u < 1; if (o.close) { op(w, u >= 1 ? 0 : 1); } else op(w, u <= 0 ? 0 : 1);
      if (!in_) { w.removeAttribute("clip-path"); op(ring, 0); return; }
      var X = fx(t), Y = fy(t), R = Math.hypot(Math.max(X, 1920 - X), Math.max(Y, 1080 - Y)) + 40, r = R * (o.close ? 1 - E.out2(u) : E.in2(u) * 0.75 + u * 0.25);
      w.setAttribute("clip-path", "url(#" + id + ")"); [c, ring].forEach(function (q) { q.setAttribute("cx", f2(X)); q.setAttribute("cy", f2(Y)); q.setAttribute("r", f2(Math.max(0.5, r))); }); op(ring, 1);
    });
  }

  // ------------------------------------------------------------------ places
  // a wide picture repeated to both sides (every second one mirrored), so no camera move finds an edge
  function strip(parent, name, o) {
    var z = window.V4_SIZES[name], w = o.w || 2208, h = w * z[2] / z[1], g = S("g", null, parent);
    (o.tiles || [0]).forEach(function (i) { S("image", { href: "assets/" + z[0], x: -2, y: 0, width: w + 4, height: h, preserveAspectRatio: "none", transform: i % 2 ? "translate(" + f2((o.x || 0) + (i + 1) * w) + "," + (o.y || 0) + ") scale(-1,1)" : "translate(" + f2((o.x || 0) + i * w) + "," + (o.y || 0) + ")" }, g); });
    return { g: g, w: w, h: h };
  }
  // the far half of a tunnel mouth, seen a little from its open side: the slope it is cut into, a stone face, the dark arch and its rim.
  // It goes behind the train; the near pier and the near hill (drawn by the scene) go in front. x: the near pier's right edge, y: the foot of the wall
  function tunnel(parent, x, y) {
    var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")" }, parent), arch = "M8,0 V-112 C8,-150 28,-168 54,-168 C82,-168 100,-148 100,-112 V0";
    V4.draw(g, [
      { d: "M-230,-258 C-150,-280 -10,-282 74,-262 C160,-238 218,-126 268,-74 C304,-36 336,-10 378,0 H-230 Z", fill: "#AEBB8E", flat: true }, { d: "M-120,-190 C-10,-170 110,-132 178,-78 C222,-42 250,-16 292,0 H-120 Z", fill: "#93A571", flat: true },
      { d: "M-20,-214 H124 V0 H-20 Z", fill: "#A89C85" }, { d: "M-20,-172 H124 M-20,-130 H124 M-20,-88 H124 M-20,-46 H124 M112,-172 V-130 M112,-88 V-46", stroke: "#8D8069", sw: 2.5, flat: true },
      { d: arch + " Z", fill: "#211A16", flat: true }, { d: "M100,0 V-112 C100,-134 92,-150 78,-159 C84,-146 86,-130 86,-112 V0 Z", fill: "#4C4136", flat: true }, { d: arch, stroke: "#CDC2AB", sw: 13, flat: true, cap: "butt" },
      { d: "M-20,-228 H136 V-202 H-20 Z", fill: "#C6BCA5" }
    ]);
    return g;
  }
  // the paper map: a sea sheet, pale lines along the coast, land with a soft shadow. o: { center, scale, r: [half width, half height], k (coast line step), res }
  // P([lon, lat]) -> [x, y] with the map's centre at 0, 0
  function map(parent, o) {
    var R = o.r || [2600, 1700], st = stageOf(parent), proj = (o.rot != null ? d3.geoMercator().rotate([-o.rot, 0]) : d3.geoMercator()).center(o.center).scale(o.scale).translate([0, 0]).clipExtent([[-R[0], -R[1]], [R[0], R[1]]]), d = d3.geoPath(proj)(landOf(o.res || "50m")), k = o.k || 20, ve = o.fixed ? "non-scaling-stroke" : null;
    S("rect", { x: -R[0] - 400, y: -R[1] - 400, width: 2 * R[0] + 800, height: 2 * R[1] + 800, fill: o.fixed ? "#8FAFBB" : Kit.paperFill(st.svg, "#8FAFBB") }, parent); // fixed: a map that is zoomed far; its grain is laid over it at screen size (V4.grain)
    for (var i = 3; i > 0; i--) S("path", { d: d, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * k, "stroke-linejoin": "round", "vector-effect": ve }, parent);
    S("path", { d: d, fill: "#1B2A33", opacity: 0.25, transform: "translate(" + f2(o.fixed ? 0 : k * 0.25) + "," + f2(o.fixed ? 0 : k * 0.4) + ")" }, parent);
    S("path", { d: d, fill: o.fixed ? "#E3D8B6" : Kit.paperFill(st.svg, "#E3D8B6"), stroke: "#FFFDF4", "stroke-width": o.edge || 3, "stroke-linejoin": "round", "vector-effect": ve }, parent);
    return { proj: proj, P: function (ll) { return proj(ll); }, d: d };
  }
  function grain(parent) { return S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: Kit.paperFill(stageOf(parent).svg, "#FFFFFF"), style: "mix-blend-mode:multiply" }, parent); }
  // drifting clouds; list [[n, x, y, width, speed, opacity], ...]
  function clouds(parent, list) {
    var cs = list.map(function (c) { return [pic(parent, "cloud" + c[0], { w: c[3] }), c]; });
    return function (t) { cs.forEach(function (q) { q[0].at(q[1][1] + (q[1][4] || 0) * t, q[1][2], { o: q[1][5] == null ? 1 : q[1][5] }); }); };
  }
  // rows of paper waves; o: { x0, x1, y, rows, step (px between rows), wl, amp, colors, to (bottom) }
  // each row is a group: the paper shape without an outline, and the pale line on its wavy top edge only. The last row ends in a slow
  // wave of its own (never above `to`), so no straight line shows where the surface water meets the deep water.
  function sea(parent, o) {
    var n = o.rows || 3, cols = o.colors || C.sea, st = stageOf(parent), rows = [];
    for (var i = 0; i < n; i++) { var g = S("g", null, parent); g.__f = S("path", { fill: Kit.paperFill(st.svg, cols[i]) }, g); g.__e = S("path", { fill: "none", stroke: "#FFFFFF", "stroke-opacity": i ? 0.1 : 0.45, "stroke-width": i ? 2 : 3 }, g); rows.push(g); }
    var wl = o.wl || 120, amp = o.amp || 9, bottom = o.to || (o.y + 400);
    return { rows: rows, paint: function (t) {
      rows.forEach(function (p, i) {
        var y = o.y + i * (o.step || 46), ph = Math.sin(t * (0.9 - i * 0.12) + i * 1.9) * wl * 0.22 + i * wl * 0.37, up = Math.sin(t * 1.1 + i * 1.3) * amp * 0.35, w = wl * (1 + i * 0.16);
        var xa = o.x0 - w * 2, x = xa + ph, d = "M" + f2(x) + "," + f2(y + up), low = "";
        while (x < o.x1 + w) { d += " Q" + f2(x + w / 2) + "," + f2(y + up + amp * 1.7) + " " + f2(x + w) + "," + f2(y + up); x += w; }
        if (i === n - 1) for (var q = Math.floor(x / 80) * 80; q > xa; q -= 80) low += " L" + q + "," + f2(bottom + 18 + 13 * Math.sin(q / 210 + 1.3 + t * 0.35) + 5 * Math.sin(q / 97));
        p.__e.setAttribute("d", d); p.__f.setAttribute("d", d + " V" + bottom + low + " H" + f2(xa) + " Z");
      });
    }, y: function (t) { return o.y + Math.sin(t * 1.1) * amp * 0.35 + amp * 0.5; } };
  }
  // water below the surface: flat paper bands getting darker, each with a slow wavy top edge
  function deep(parent, o) {
    var cols = o.colors || C.sea.slice(3), st = stageOf(parent), n = cols.length, ps = cols.map(function (c) { return S("path", { fill: Kit.paperFill(st.svg, c) }, parent); });
    return { paint: function (t) { ps.forEach(function (p, i) {
      var y = o.y + (o.at ? o.at[i] : (o.to - o.y) * i / n), d = "M" + o.x0 + "," + f2(y);
      if (i) for (var x = o.x0; x <= o.x1; x += 80) d += " L" + x + "," + f2(y + Math.sin(x / 210 + i * 2.1 + t * 0.35) * 13 + Math.sin(x / 97 + i) * 5); else d += " H" + o.x1;
      p.setAttribute("d", d + " V" + o.to + " H" + o.x0 + " Z");
    }); } };
  }
  function stars(parent, seed, n, box, col) {
    var r = Kit.rng(seed || "v4-stars"), d = ["", "", ""], b = box || [0, 0, 1920, 1080];
    for (var i = 0; i < (n || 160); i++) d[i % 3] += "M" + f2(b[0] + r() * (b[2] - b[0])) + "," + f2(b[1] + r() * (b[3] - b[1])) + "h0.01";
    var ps = d.map(function (q, i) { return S("path", { d: q, stroke: col || "#F4EFE2", "stroke-width": [2.2, 3.2, 4.6][i], "stroke-linecap": "round", fill: "none" }, parent); });
    return function (t) { ps.forEach(function (p, i) { p.setAttribute("opacity", f2([0.5, 0.65, 0.85][i] + 0.12 * Math.sin(t * (1.3 + i * 0.7) + i * 2))); }); };
  }
  // an orthographic globe; o: { r, x, y, sea, land, rim, grat, shade, res }; api.look(lon, lat, r, x, y), api.xy([lon, lat]) -> [x, y, visible]
  var LANDF = {};
  function landOf(res) { if (res === "channel") return window.LAND_CHANNEL; if (!LANDF[res]) { var T = res === "50m" ? window.LAND_50m : window.LAND_110m; LANDF[res] = topojson.feature(T, T.objects.land); } return LANDF[res]; }
  function globe(parent, o) {
    o = o || {};
    var st = stageOf(parent), g = S("g", null, parent), proj = d3.geoOrthographic().clipAngle(90).precision(0.6), gp = d3.geoPath(proj), F = landOf(o.res || "110m"), GF = d3.geoGraticule().step([20, 20])();
    var halo = o.halo === false ? null : S("circle", { fill: "none", stroke: o.haloColor || "#8FC7D6", "stroke-opacity": 0.22 }, g);
    var seaC = S("circle", { fill: Kit.paperFill(st.svg, o.sea || "#3E6E84"), filter: o.flat ? null : Kit.filter(st.svg, "lift") }, g);
    var gr = S("path", { fill: "none", stroke: o.grat || "#FFFFFF", "stroke-width": 1.4, opacity: 0.13 }, g);
    var ld = S("path", { fill: Kit.paperFill(st.svg, o.land || "#D9CDA8"), stroke: o.edge || "#FFFDF6", "stroke-opacity": 0.45, "stroke-width": 1.6, "stroke-linejoin": "round" }, g);
    var sh = S("path", { fill: "#0B1822", opacity: o.shade == null ? 0.2 : o.shade }, g);
    var rim = S("circle", { fill: "none", stroke: o.rim || "#CFE3E6", "stroke-opacity": 0.55, "stroke-width": 2.5 }, g);
    var on = S("g", null, g), api = { g: g, on: on, proj: proj, path: gp, r: o.r || 400, x: o.x || 960, y: o.y || 540 };
    api.look = function (lon, lat, r, x, y) {
      if (r != null) api.r = r; if (x != null) api.x = x; if (y != null) api.y = y;
      proj.scale(api.r).translate([api.x, api.y]).rotate([-lon, -lat, 0]);
      [seaC, rim].forEach(function (c) { c.setAttribute("cx", f2(api.x)); c.setAttribute("cy", f2(api.y)); c.setAttribute("r", f2(api.r)); });
      if (halo) { halo.setAttribute("cx", f2(api.x)); halo.setAttribute("cy", f2(api.y)); halo.setAttribute("r", f2(api.r * 1.022)); halo.setAttribute("stroke-width", f2(api.r * 0.044)); }
      ld.setAttribute("d", gp(F) || "M0,0"); gr.setAttribute("d", gp(GF) || "M0,0");
      var R = api.r, k = R * 0.34; // the night side: a flat crescent on the right
      sh.setAttribute("d", "M" + f2(api.x) + "," + f2(api.y - R) + " A" + f2(R) + "," + f2(R) + " 0 0 1 " + f2(api.x) + "," + f2(api.y + R) + " A" + f2(R * 1.35) + "," + f2(R * 1.35) + " 0 0 0 " + f2(api.x) + "," + f2(api.y - R) + "Z");
      api.c = [lon, lat]; return api;
    };
    api.xy = function (ll) { var p = proj(ll), v = d3.geoDistance(ll, api.c) < Math.PI / 2 - 0.01; if (!p) { var q = d3.geoOrthographicRaw; return [0, 0, false]; } return [p[0], p[1], v]; };
    // a line over the surface through lon/lat points, shown from fraction a to b
    api.line = function (lls, layers) {
      var pts = []; for (var i = 0; i < lls.length - 1; i++) { var ip = d3.geoInterpolate(lls[i], lls[i + 1]), n = Math.max(3, Math.ceil(d3.geoDistance(lls[i], lls[i + 1]) * 40)); for (var k = 0; k < n; k++) pts.push(ip(k / n)); } pts.push(lls[lls.length - 1]);
      var dist = [0]; for (i = 1; i < pts.length; i++) dist.push(dist[i - 1] + d3.geoDistance(pts[i - 1], pts[i]));
      var G = S("g", null, on), ps = layers.map(function (l) { return S("path", { fill: "none", stroke: l[0], "stroke-width": l[1], "stroke-opacity": l[2] == null ? 1 : l[2], "stroke-linecap": "round", "stroke-linejoin": "round", "stroke-dasharray": l[3] || null }, G); });
      var L = dist[dist.length - 1], at = function (u) { var d = clamp(u, 0, 1) * L, i = 1; while (i < dist.length - 1 && dist[i] < d) i++; return d3.geoInterpolate(pts[i - 1], pts[i])((d - dist[i - 1]) / ((dist[i] - dist[i - 1]) || 1)); };
      return { g: G, at: at, paint: function (a, b, off) {
        var ll = []; if (b > a) { ll.push(at(a)); for (var i = 0; i < pts.length; i++) if (dist[i] > a * L && dist[i] < b * L) ll.push(pts[i]); ll.push(at(b)); }
        var d = ll.length > 1 ? gp({ type: "LineString", coordinates: ll }) : null;
        ps.forEach(function (p) { p.setAttribute("d", d || "M0,0"); p.setAttribute("visibility", d ? "visible" : "hidden"); if (off != null) p.setAttribute("stroke-dashoffset", f2(-off)); });
      } };
    };
    api.look(o.lon || 0, o.lat || 0);
    return api;
  }

  // ------------------------------------------------------------------ the bird: a paper puppet with two wings
  // o: { w (body width) }; paint({ x, y, s, r, p (wing beats so far), k (wing openness override), note, o })
  function bird(parent, o) {
    var W = o.w || 380, H = W * 514 / 1704, wh = W * 0.8, ww = wh * 514 / 949, g = S("g", null, parent), sx = (0.6 - 0.5) * W, sy = (0.4 - 0.5) * H;
    var img = function (p, n, x, y, w, h, t) { return S("image", { href: "assets/v4/" + n + ".webp", x: f2(x), y: f2(y), width: f2(w), height: f2(h), preserveAspectRatio: "none", transform: t || null }, p); };
    var far = S("g", null, g); img(far, "pigeon-wing-far", -0.22 * ww, -0.965 * wh, ww, wh, "scale(-1,1)");
    var note = S("g", { transform: "translate(" + f2(-0.235 * W) + "," + f2(0.36 * H) + ") rotate(8)" }, g);
    S("path", { d: rr(-W * 0.034, -W * 0.013, W * 0.068, W * 0.026, W * 0.012), fill: "#FBF6E8", stroke: "#B8AA88", "stroke-width": W * 0.003 }, note);
    S("path", { d: "M0," + f2(-W * 0.014) + " V" + f2(W * 0.014), stroke: C.red, "stroke-width": W * 0.007 }, note);
    var body = S("g", null, g); img(body, "pigeon-body", -W / 2, -H / 2, W, H);
    g.insertBefore(note, body.nextSibling);
    var near = S("g", null, g); img(near, "pigeon-wing", -0.22 * ww, -0.965 * wh, ww, wh, "scale(-1,1)");
    var beat = function (p) { var a = p * Math.PI * 2, c = Math.cos(a), k = 0.13 + 0.87 * c; return { k: Math.abs(k) < 0.07 ? (k < 0 ? -0.07 : 0.07) : k, r: -7 * Math.sin(a) - 6 }; };
    return { g: g, W: W, H: H, far: far, near: near, body: body, note: note, paint: function (q) {
      var a = beat(q.p || 0), b = beat((q.p || 0) - 0.045), k = q.k == null ? 1 : q.k, bob = -Math.cos((q.p || 0) * Math.PI * 2 - 0.5) * W * 0.018 * (q.bob == null ? 1 : q.bob);
      xf(g, q.x, q.y - bob * (q.s || 1), { s: q.s, r: q.r, sx: q.flip ? -1 : 1, o: q.o });
      near.setAttribute("transform", "translate(" + f2(sx) + "," + f2(sy) + ") rotate(" + f2(a.r) + ") scale(1," + f2(a.k * k * 100) / 100 + ")");
      far.setAttribute("transform", "translate(" + f2(sx + W * 0.055) + "," + f2(sy - H * 0.05) + ") rotate(" + f2(b.r + 5) + ") scale(0.96," + f2(b.k * k * 96) / 100 + ")");
      op(note, q.note === false ? 0 : 1);
    } };
  }
  // wing beats counted from keys of beat rate: beats(t) = integral of rate, keys [[t, beats per second], ...] linear between keys
  function beats(keys) {
    return function (t) { var n = 0; for (var i = 0; i < keys.length; i++) { var a = keys[i], b = keys[i + 1]; if (!b || t <= a[0]) { if (!b && t > a[0]) n += a[1] * (t - a[0]); break; } var u = Math.min(t, b[0]) - a[0], D = b[0] - a[0]; n += a[1] * u + (b[1] - a[1]) * u * u / (2 * D); if (t < b[0]) break; } return n; };
  }
  // many tiny satellites as one path; a deterministic shell of orbits around a centre; paint(t, n, cx, cy, R)
  function swarm(parent, o) {
    o = o || {}; var N = o.n || 900, r = Kit.rng(o.seed || "v4-swarm"), S0 = [], back = S("path", { fill: "none", stroke: o.back || "#7FA9B8", "stroke-width": (o.r || 3) * 1.5, "stroke-linecap": "round", opacity: 0.5 }, o.behind || parent), front = S("path", { fill: "none", stroke: o.color || "#EAF7F4", "stroke-width": (o.r || 3) * 2, "stroke-linecap": "round" }, parent);
    for (var i = 0; i < N; i++) S0.push([Math.floor(r() * 36) / 36 * Math.PI * 2, (r() < 0.8 ? 53 : 80) * Math.PI / 180, r() * Math.PI * 2, 1.045 + r() * 0.02, r()]);
    return { front: front, back: back, paint: function (t, share, cx, cy, R, tilt, spin) {
      var f = "", b = "", ct = Math.cos(tilt || 0.35), s2 = Math.sin(tilt || 0.35), n = 0;
      for (var i = 0; i < N; i++) {
        var q = S0[i]; if (q[4] > share) continue; n++;
        var u = q[2] + t * (o.speed || 0.12), O = q[0] + (spin || 0), cu = Math.cos(u), su = Math.sin(u), ci = Math.cos(q[1]), si = Math.sin(q[1]);
        var x = cu * Math.cos(O) - su * ci * Math.sin(O), y = cu * Math.sin(O) + su * ci * Math.cos(O), z = su * si; // z = north
        var X = x, Y = z * ct - y * s2, Z = z * s2 + y * ct, rr2 = R * q[3], px = cx + X * rr2, py = cy - Y * rr2;
        if (px < -30 || px > 1950 || py < -30 || py > 1110) continue;
        if (Z > 0) f += "M" + f2(px) + "," + f2(py) + "h0.01"; else if (X * X + Y * Y > 0.91) b += "M" + f2(px) + "," + f2(py) + "h0.01";
      }
      front.setAttribute("d", f || "M-99,-99"); back.setAttribute("d", b || "M-99,-99");
    } };
  }

  // ------------------------------------------------------------------ the five chapter icons (kit pieces, box -56..56)
  var ICON = {
    pigeon: function () { return [
      { d: "M-50,12 L-22,0 L-20,14 L-46,26 Z", fill: "#4B5C6B" },
      { d: "M-6,-2 C-22,-26 -20,-44 -8,-54 C10,-46 24,-24 22,0 Z", fill: "#5A6E7F" },
      { d: "M-30,4 C-16,-12 14,-14 26,-8 C34,-22 50,-18 50,-8 L58,-3 L49,0 C44,18 20,32 -4,28 C-20,26 -30,14 -30,4 Z", fill: "#7C97AC" },
      { d: "M-12,4 C-34,-16 -36,-38 -28,-50 C-6,-44 12,-22 12,2 Z", fill: "#A9BCCB" },
      { d: "M-24,-40 L-4,-6 M-31,-28 L-12,-2", stroke: "#6E889C", sw: 3, flat: true },
      { circle: [41, -9, 3.2], fill: "#242018", solid: true, flat: true },
      { d: "M-8,30 l16,2 l-1,9 l-16,-2 Z", fill: "#FBF6E8" }, { d: "M-1,31 l-1,9", stroke: "#C03F27", sw: 3, flat: true }
    ]; },
    telegraph: function () { return [
      { d: "M-56,-24 Q-42,-14 -30,-26 M30,-26 Q44,-14 56,-24", stroke: "#8E4A22", sw: 4, flat: true },
      { d: "M-6,-50 H6 V52 H-6 Z", fill: "#8A6238" },
      { d: "M-38,-26 H38 V-15 H-38 Z", fill: "#A2774A" },
      { d: "M-6,8 L-24,-15 M6,8 L24,-15", stroke: "#7A5530", sw: 4, flat: true },
      { d: "M-35,-27 V-39 H-24 V-27 Z M24,-27 V-39 H35 V-27 Z", fill: "#EFE9D9" },
      { d: "M46,-46 L38,-30 L45,-30 L40,-14 L55,-34 L47,-34 L53,-46 Z", fill: "#E39A5C" }
    ]; },
    cable: function () { return [
      { d: "M-56,-32 H-8 V32 H-56 Z", fill: "#8B9196" }, { d: "M-52,-32 L-38,32 M-36,-32 L-22,32 M-20,-32 L-8,24", stroke: "#5E656B", sw: 3, flat: true },
      { ellipse: [-8, 0, 9, 32], fill: "#5E656B", flat: true },
      { d: "M-8,-23 H14 V23 H-8 Z", fill: "#5A3E26", flat: true }, { ellipse: [14, 0, 7, 23], fill: "#452E1B", flat: true },
      { d: "M14,-15 H34 V15 H14 Z", fill: "#A8742E", flat: true }, { ellipse: [34, 0, 5, 15], fill: "#6E4A20", flat: true },
      { d: "M34,-6 H54 V6 H34 Z", fill: "#C8743A", flat: true }, { ellipse: [54, 0, 2.5, 6], fill: "#E39A5C", flat: true }
    ]; },
    glass: function () { return [
      { circle: [0, 0, 50], fill: "#1D3145" },
      { d: "M-40,30 C-16,30 -8,8 26,-24 M-34,38 C-6,38 8,16 36,-8 M-22,44 C2,42 20,28 41,9", stroke: "#8FB4B4", sw: 8, flat: true },
      { d: "M-40,30 C-16,30 -8,8 26,-24 M-34,38 C-6,38 8,16 36,-8 M-22,44 C2,42 20,28 41,9", stroke: "#EEF6F4", sw: 5, flat: true },
      { circle: [27, -25, 9], fill: "#6FD8C8", solid: true, flat: true }, { circle: [37, -8, 8], fill: "#6FD8C8", solid: true, flat: true }, { circle: [41, 9, 7], fill: "#6FD8C8", solid: true, flat: true },
      { circle: [27, -25, 4], fill: "#F4FFFD", solid: true, flat: true }, { circle: [37, -8, 3.4], fill: "#F4FFFD", solid: true, flat: true }, { circle: [41, 9, 3], fill: "#F4FFFD", solid: true, flat: true }
    ]; },
    satellite: function () { return [
      { d: "M-54,-14 H-18 V16 H-54 Z M18,-14 H54 V16 H18 Z", fill: "#3A6890" },
      { d: "M-42,-14 V16 M-30,-14 V16 M-54,1 H-18 M30,-14 V16 M42,-14 V16 M18,1 H54", stroke: "#A9C6DA", sw: 2, flat: true },
      { d: "M-15,-24 H15 V24 H-15 Z", fill: "#D9B25C" }, { d: "M-15,-6 H15 M-15,10 H15", stroke: "#A47E34", sw: 2.5, flat: true },
      { d: "M-17,28 Q0,48 17,28 Z", fill: "#EFE9D9" }, { d: "M0,36 V46", stroke: "#5E656B", sw: 3, flat: true },
      { d: "M0,-24 V-40", stroke: "#5E656B", sw: 3, flat: true }, { circle: [0, -43, 4.5], fill: "#C03F27", solid: true, flat: true }
    ]; }
  };
  var REASONS = [{ icon: ICON.pigeon, label: "The pigeon" }, { icon: ICON.telegraph, label: "The telegraph" }, { icon: ICON.cable, label: "The cable" }, { icon: ICON.glass, label: "The glass" }, { icon: ICON.satellite, label: "The satellite" }];

  var V4 = window.V4 = {
    C: C, E: E, S: S, f2: f2, rr: rr, toD: toD, clamp: clamp, mix: mix, seg: seg, win: win, track: track, spline: spline, land: land, xf: xf, op: op, stageOf: stageOf,
    pic: pic, hillEnd: hillEnd, grad: grad, glow: glow, txt: txt, words: words, textW: textW, tag: tag, path: path, flow: flow, wire: wire, sag: sag, poleLine: poleLine, rings: rings, radio: radio, curve: SIG.catmull,
    scene: scene, cam: cam, slide: slide, iris: iris, wipe: wipe, strip: strip, tunnel: tunnel, map: map, grain: grain, clouds: clouds, sea: sea, deep: deep, stars: stars, globe: globe, landOf: landOf,
    bird: bird, beats: beats, swarm: swarm, icons: ICON, reasons: REASONS,
    draw: function (parent, pieces) { return SIG.draw(stageOf(parent), parent, pieces); }
  };
})();
