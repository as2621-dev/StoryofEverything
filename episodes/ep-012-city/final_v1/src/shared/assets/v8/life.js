/* ep-007 cut v2: people and horses at work. window.LIFE, load after v8/puppet.js. Pure functions of time, like the rest of the library.
 *   LIFE.sawyer(parent, h, {who, head, saw, clip})  .at(x, y, t, {dir, a, rate})   saws up and down with both hands; clip: the blade is hidden below the ice. .cut: where the saw goes in, in front of the feet
 *   LIFE.axeman(parent, h, {who, head})             .at(x, y, t, {dir, a, T})      lifts the axe, lets it fall; .blow(t) = seconds since the last blow, .hit = where it lands
 *   LIFE.puller(parent, h, {who, head})             .at(x, y, way, {dir, hold: [x, y], lean})   pulls: both hands on a rope that ends at hold (seen from the group it lies in)
 *   LIFE.walker(parent, h, {who, head, tool, len})  .at(x, y, way, {dir})          walks with a tool on the shoulder
 *   LIFE.team(parent, hh, {grey, ice, man})         .at(x, y, way, {dir})          a horse (hh at the withers) before a wagon, the driver leads it
 *   LIFE.catchBlock(parent, w, h, {seed})  .paint(t, u, {edge, y, side, far, to: [x, y]})   a block that is pulled out of the water with tongs; returns where the rope is tied
 *   LIFE.chips(parent, n)      .paint(s, x, y, {dir})   splinters, s seconds after a blow       LIFE.breath(parent) .paint(t, x, y, dir)
 *   LIFE.par("first words")    the number of the paragraph that begins so; W and WE take these words instead of a number, too                                                                       */
(function () {
  "use strict";
  var S = V4.S, E = V4.E, C = V4.C, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, D2 = Math.PI / 180, TAU = Math.PI * 2;
  var fr = PUP.fr, Z = window.V4_SIZES;

  // paragraphs by their first words: scenes do not need the numbers of a script that may still change
  var tok = function (s) { return s.toLowerCase().replace(/’/g, "'").replace(/-/g, " ").replace(/,/g, "").match(/[a-z0-9']+/g) || []; };
  function par(p) { if (typeof p !== "string") return p; var q = tok(p).join(" ") + " ", k, L; for (k in window.EPW) { L = window.EPW[k].slice(0, 14).map(function (x) { return x[0]; }).join(" ") + " "; if (L.indexOf(q) === 0) return +k; } throw new Error("no paragraph begins with: " + p); }
  function first() { for (var i = 0; i < arguments.length; i++) try { par(arguments[i]); return arguments[i]; } catch (e) { /* the next one */ } throw new Error('none of these paragraphs: ' + [].join.call(arguments, ' | ')); } // the first of these beginnings that the script has
  var w0 = GPS.W, w1 = GPS.WE; GPS.W = function (p, s, n) { return w0(par(p), s, n); }; GPS.WE = function (p, s, n) { return w1(par(p), s, n); };

  var man = function (parent, h, o) { o = o || {}; return (o.who === "u" ? PUP.tudor : PUP.man)(parent, h, { who: o.who || "a", head: o.head, shadow: o.shadow }); };
  // a tool held at one point of its picture; a: the point, r = 0: as it is drawn (upright)
  function hold(parent, name, len, a, flip) { var z = Z[name]; return PUP.piece(parent, name, a, [a[0], 1], len / z[2], flip); }

  // ------------------------------------------------------------------ the saw
  function sawyer(parent, h, o) {
    o = o || {}; var m = man(parent, h, o), id = "lf-" + V4.stageOf(parent).ctx.id + "-" + (sawyer.n = (sawyer.n || 0) + 1), box = S("g", o.clip === false ? null : { "clip-path": "url(#" + id + ")" }, m.held); if (o.clip !== false) S("rect", { x: f2(-2 * h), y: f2(-3 * h), width: f2(4 * h), height: f2(3 * h) }, S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs));
    var L = h * (o.saw || 0.94), sw = hold(box, "t-saw", L, [0.5, 0.045]), X = h * 0.37, api = { g: m.g, m: m, h: h, cut: X, L: L, stroke: 0,
      at: function (x, y, t, q) {
        q = q || {}; var a = q.a == null ? 1 : q.a, p = t * (q.rate || 0.92) + (q.ph || 0), s = Math.sin(TAU * p) * a, hy = h * (0.575 + 0.1 * s), hx = X - h * 0.012 * s; api.stroke = s; api.top = hy;
        m.pose(x, y, { dir: q.dir, o: q.o, feet: [[-h * 0.075, 0], [h * 0.115, 0]], lean: 13 - 7.5 * s, dip: h * (0.028 - 0.018 * s), nod: 9 - 3 * s, hands: [[hx - h * 0.075, -hy + h * 0.004], [hx + h * 0.06, -hy + h * 0.004]] });
        sw.at(hx, -hy, 1.2 * Math.cos(TAU * p) * a); return api; } };
    return api;
  }
  // ------------------------------------------------------------------ the axe
  function axeman(parent, h, o) {
    o = o || {}; var m = man(parent, h, o), L = h * 0.6, ax = hold(m.held, "t-axe", L, [0.66, 0.95], true), T0 = 1.75, api = { g: m.g, m: m, h: h, hit: h * 0.7, T: T0,
      blow: function (t, ph) { return fr(t / T0 + (ph || 0) - 0.62) * T0; },
      at: function (x, y, t, q) {
        q = q || {}; var u = fr(t / T0 + (q.ph || 0)), a = q.a == null ? 1 : q.a, k = (u < 0.44 ? E.io2(u / 0.44) : u < 0.52 ? 1 : u < 0.62 ? 1 - E.in2((u - 0.52) / 0.1) : 0) * a; // k 1: raised, 0: in the ice
        var th = mix(52, -138, k), hx = mix(0.35, 0.1, k) * h + 0.07 * h * Math.sin(Math.PI * k), hy = -mix(0.47, 0.97, k) * h, c = Math.cos(th * D2), s = Math.sin(th * D2), jolt = u >= 0.62 && u < 0.74 ? Math.sin((u - 0.62) / 0.12 * Math.PI) * 2.2 : 0;
        m.pose(x, y, { dir: q.dir, o: q.o, feet: [[-h * 0.1, 0], [h * 0.13, 0]], lean: mix(24, -7, k) - jolt, dip: h * mix(0.05, 0.004, k), nod: mix(8, -6, k), hands: [[hx, hy], [hx + c * L * 0.27, hy + s * L * 0.27]] });
        ax.at(hx, hy, th + 90); return api; } };
    return api;
  }
  // ------------------------------------------------------------------ pulling on a rope
  function puller(parent, h, o) {
    o = o || {}; var rope = S("path", { stroke: "#8D6A3E", "stroke-width": f2(h * 0.017), "stroke-linecap": "round", fill: "none" }, parent), hi = S("path", { stroke: "#C9A26A", "stroke-width": f2(h * 0.007), "stroke-linecap": "round", fill: "none" }, parent), m = man(parent, h, o), api = { g: m.g, m: m, h: h, rope: rope,
      at: function (x, y, way, q) {
        q = q || {}; var d = q.dir < 0 ? -1 : 1, le = q.lean == null ? -11 : q.lean, by = 0.012 * h * Math.sin(way / m.stride * TAU * 2), H1 = [h * 0.2, -h * 0.555 + by], H2 = [h * 0.33, -h * 0.525 + by];
        m.walk(x, y, way, { dir: q.dir, lean: le, hands: [H1, H2], nod: 5, a: q.a == null ? 0.72 : q.a, o: q.o });
        var a = [x + d * H1[0], y + H1[1]], b = [x + d * H2[0], y + H2[1]], e = q.hold || [b[0] + d * h * 0.6, b[1] + h * 0.4], tail = [a[0] - d * h * 0.1, a[1] + h * 0.24], sag = q.sag == null ? h * 0.012 : q.sag, p = "M" + f2(tail[0]) + "," + f2(tail[1]) + " Q" + f2(a[0] - d * h * 0.09) + "," + f2(a[1] + h * 0.05) + " " + f2(a[0]) + "," + f2(a[1]) + " L" + f2(b[0]) + "," + f2(b[1]) + " Q" + f2((b[0] + e[0]) / 2) + "," + f2((b[1] + e[1]) / 2 + sag) + " " + f2(e[0]) + "," + f2(e[1]);
        rope.setAttribute("d", p); hi.setAttribute("d", p); if (q.o != null) { op(rope, q.o); op(hi, q.o); } return api; } };
    return api;
  }
  // ------------------------------------------------------------------ walking with a tool on the shoulder
  var SHOULDER = { "t-axe": [[0.66, 0.9], 0.58, -147, true], "t-saw": [[0.5, 0.045], 0.8, 28, true, 1], "t-pole": [[0.5, 0.82], 1.45, -152, false, 1], "t-tongs": [[0.5, 0.05], 0.42, -90, false] };
  function walker(parent, h, o) {
    o = o || {}; var m = man(parent, h, o), T = o.tool ? SHOULDER[o.tool] : null, tl = T ? hold(T[4] ? m.back : m.held, o.tool, h * (o.len || T[1]), T[0], T[3]) : null;
    return { g: m.g, m: m, h: h, stride: m.stride, at: function (x, y, way, q) {
      q = q || {}; var c = Math.cos(2 * TAU * way / m.stride), Hx = h * 0.17, Hy = -h * 0.665 + h * 0.008 * c; if (o.tool === "t-tongs") { Hx = h * 0.06; Hy = -h * 0.47 + h * 0.008 * c; }
      m.walk(x, y, way, { dir: q.dir, o: q.o, a: q.a, hands: tl ? (T[4] ? [null, [Hx, Hy]] : [[Hx, Hy], null]) : null, lean: q.lean }); if (tl) tl.at(Hx, Hy, T[2] + 90 + 1.5 * c); return this; } };
  }
  // ------------------------------------------------------------------ horse and wagon
  function team(parent, hh, o) {
    o = Object.assign({ man: true, who: "b", head: "head-4" }, o || {}); var g = S("g", null, parent), pole = function (dark) { return [[dark ? "#33231A" : "#4A3020", 0.052], [dark ? "#7A5433" : "#A9743F", 0.034]].map(function (z) { return S("path", { fill: "none", stroke: z[0], "stroke-width": f2(z[1] * hh), "stroke-linecap": "round", "stroke-linejoin": "round" }, g); }); }, farS = pole(true), ho = PUP.horse(g, hh, { grey: o.grey }), nearS = pole(false), loop = S("path", { fill: "none", stroke: "#22282E", "stroke-width": f2(hh * 0.02), "stroke-linejoin": "round" }, g), w = hh * 2.5, wa = PUP.wagon(g, w, { ice: o.ice !== false, pole: false }), rein = o.man ? S("path", { stroke: "#4A3626", "stroke-width": f2(hh * 0.014), fill: "none", "stroke-linecap": "round" }, g) : null, dr = o.man ? man(g, hh * 1.1, { who: o.who, head: o.head }) : null, dx = w * 0.5, mh = hh * 1.1;
    return { g: g, ho: ho, wa: wa, dr: dr, w: w, dx: dx, front: dx + ho.W * 0.62 + (dr ? hh * 0.5 : 0), back: -w * 0.5, at: function (x, y, way, q) {
      q = q || {}; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")" + (q.dir < 0 ? " scale(-1,1)" : "")); if (q.o != null) op(g, q.o); wa.roll(0, 0, way, { ice: q.ice }); ho.walk(dx, 0, way, { load: 1, a: q.a });
      // two shafts hold the horse: from the front axle along its flanks to the shoulder, through a loop of the harness
      var P = ho.pt([0.463, 0.728]), Q = ho.pt([0.7, 0.655]), h0 = [w * 0.17, -w * 0.088], sf = function (L, ox, oy) { var d = "M" + f2(h0[0] + ox) + "," + f2(h0[1] + oy) + " Q" + f2(mix(h0[0], dx + P[0], 0.4) + ox) + "," + f2(P[1] + hh * 0.05 + oy) + " " + f2(dx + P[0] + ox) + "," + f2(P[1] + oy) + " L" + f2(dx + Q[0] + ox) + "," + f2(Q[1] + oy); L.forEach(function (e) { e.setAttribute("d", d); }); }; sf(nearS, 0, 0); sf(farS, hh * 0.03, -hh * 0.035); loop.setAttribute("d", V4.rr(dx + P[0] - hh * 0.026, P[1] - hh * 0.042, hh * 0.052, hh * 0.084, hh * 0.018));
      if (dr) { var X = dx + ho.W * 0.78, H = [-mh * 0.15, -mh * 0.49]; dr.walk(X, hh * 0.03, way, { hands: [H, null], a: q.a, lean: 4 }); var a = [X + H[0], hh * 0.03 + H[1]], b = [dx + ho.mouth[0], ho.mouth[1]]; rein.setAttribute("d", "M" + f2(b[0]) + "," + f2(b[1]) + " Q" + f2((a[0] + b[0]) / 2) + "," + f2(Math.max(a[1], b[1]) + hh * 0.05) + " " + f2(a[0]) + "," + f2(a[1])); }
      return this; } };
  }
  // ------------------------------------------------------------------ a block that comes out of the water. edge: x of the hole's edge on the side it leaves, y: where the ice is; side 1: it leaves to the right
  function catchBlock(parent, w, hh, o) {
    var st = V4.stageOf(parent), id = "lf-c" + st.ctx.id + "-" + (catchBlock.n = (catchBlock.n || 0) + 1), cp = S("path", {}, S("clipPath", { id: id }, st.ctx.defs)), box = S("g", { "clip-path": "url(#" + id + ")" }, parent), ic = COLD.ice(box, w, hh, { rough: o.rough !== false, seed: o.seed || "catch" }), wet = S("path", { stroke: "#E9F6FA", "stroke-width": 6, fill: "none", "stroke-linecap": "round" }, parent), tg = hold(parent, "t-tongs", o.tongs || 150, [0.5, 0.05]), dr = COLD.drops(parent, 5, { s: 1.5, color: "#A9D6E6" });
    return { ice: ic, w: w, h: hh, paint: function (t, u, q) { // u 0: in the water, only its top is to be seen, 1: on the ice. -> the point where the rope is tied
      var s = q.side || 1, X = mix(q.edge - s * w * 0.62, q.edge + s * (w * 0.62 + (q.far || 0)), u), up = E.io2(clamp(u * 1.75, 0, 1)), Y = mix(q.y + hh * 0.72, q.y, up), r = -s * 13 * Math.sin(Math.PI * clamp(u * 1.25, 0, 1)), L = q.y + 2;
      cp.setAttribute("d", s > 0 ? "M-3000,-3000 H5000 V" + (L + 400) + " H" + f2(q.edge + 14) + " L" + f2(q.edge - 10) + "," + L + " H-3000 Z" : "M5000,-3000 H-3000 V" + (L + 400) + " H" + f2(q.edge - 14) + " L" + f2(q.edge + 10) + "," + L + " H5000 Z"); ic.at(X, Y, { r: r });
      var wl = u < 0.5 ? 1 : 0, a = X - w * 0.56, b = Math.min(X + w * 0.56, s > 0 ? q.edge - 8 : 9999); if (s < 0) a = Math.max(a, q.edge + 8); wet.setAttribute("d", "M" + f2(a) + "," + f2(L + 2 * Math.sin(t * 3)) + " H" + f2(Math.max(a, b))); op(wet, wl * (1 - seg(u, 0.3, 0.5)));
      var c = Math.cos(r * D2), sn = Math.sin(r * D2), px = s * w * 0.42, py = -hh * 0.74, G = [X + px * c - py * sn, Y + px * sn + py * c], T = q.to, d = Math.hypot(T[0] - G[0], T[1] - G[1]) || 1, l = tg.h * 0.86, e = [G[0] + (T[0] - G[0]) / d * l, G[1] + (T[1] - G[1]) / d * l]; tg.at(e[0], e[1], Math.atan2(G[1] - e[1], G[0] - e[0]) / D2 - 90);
      dr.paint(t, u > 0.12 && u < 0.97 ? 1 : 0, [[X - w * 0.3, Y - 6, 26], [X + w * 0.1, Y - 4, 24], [X + w * 0.34, Y - 8, 28]]); return e; } };
  }
  // ------------------------------------------------------------------ splinters, breath
  function chips(parent, n, o) { o = o || {}; var r = Kit.rng(o.seed || "chips"), P = []; for (var i = 0; i < n; i++) { var a = (-155 + 130 * r()) * D2, z = o.size || 11; P.push([S("path", { d: "M0," + f2(-z) + " L" + f2(z * 0.8) + "," + f2(z * 0.4) + " L" + f2(-z * 0.7) + "," + f2(z * 0.7) + " Z", fill: ["#FFFFFF", "#DDF0F6", "#A9D2E2"][i % 3] }, parent), Math.cos(a) * (0.5 + r()), Math.sin(a) * (0.6 + 0.7 * r()), 300 * (r() - 0.5), 0.6 + 0.8 * r()]); }
    return { paint: function (s, x, y, q) { q = q || {}; var on = s >= 0 && s < 0.55, v = q.v || 330; P.forEach(function (p) { if (!on) return op(p[0], 0); xf(p[0], x + p[1] * v * s * (q.dir || 1), y + p[2] * v * s + 1050 * s * s, { r: p[3] * s * 3, s: p[4] * (1 - s / 0.62), o: 1 }); }); } }; }
  function breath(parent, k) { k = k || 1; var e = [0, 1, 2].map(function () { return S("circle", { fill: "#FFFFFF" }, parent); }); return { paint: function (t, x, y, dir) { var u = fr(t / 2.3); e.forEach(function (c, i) { var v = clamp((u - i * 0.05) / 0.5, 0, 1); c.setAttribute("cx", f2(x + (dir || 1) * k * (10 + 46 * v + i * 9 * v))); c.setAttribute("cy", f2(y - k * (4 + 16 * v * v + i * 5 * v))); c.setAttribute("r", f2(k * (3 + 12 * v))); op(c, v > 0 && v < 1 ? 0.5 * Math.sin(Math.PI * Math.pow(v, 0.6)) : 0); }); } }; }

  window.LIFE = { catchBlock: catchBlock, par: par, first: first, sawyer: sawyer, axeman: axeman, puller: puller, walker: walker, team: team, chips: chips, breath: breath, hold: hold };
})();
