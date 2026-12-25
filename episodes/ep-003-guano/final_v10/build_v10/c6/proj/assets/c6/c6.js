/* c6 helpers: scene bootstrap and one-off cut-paper art (same style as shared/art.js, drawn with WG.draw). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  function S(tag, a, parent) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  var P = WG.P;

  // Scene bootstrap. S0 = global start of the scene; T(g) converts a chapter time to scene-local time.
  function scene(id, S0, opts) {
    var root = document.querySelector('[data-composition-id="' + id + '"]');
    var tl = gsap.timeline({ paused: true });
    var st = Kit.stage(root, Object.assign({ reasons: WG.reasons, channel: "STORY OF EVERYTHING" }, opts));
    return { root: root, tl: tl, st: st, T: function (g) { return Math.round((g - S0) * 1000) / 1000; } };
  }
  function finish(sc, id, dur) {
    sc.tl.to({}, { duration: 0.01 }, dur - 0.01);
    window.__timelines[id] = WARP(id, sc.tl);
  }

  // A kit-compatible cut-out made of WG.draw pieces: place / out / wobble / moveTo like WG objects.
  function cut(st, o, pieces) {
    o = o || {};
    var parent = o.parent || Kit.svg(st, "top");
    var sc = o.scale != null ? o.scale : 1, x = o.x || 0, y = o.y || 0;
    var outer = S("g", { transform: "translate(" + x + "," + y + ") scale(" + sc + ")" }, parent);
    var body = S("g", null, outer), wob = S("g", null, body);
    var art = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: outer, body: body, wob: wob, art: art, parts: {}, x: x, y: y, scale: sc, rotate: 0 };
    WG.draw(art, pieces, ob.parts);
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.out = function (tl, t, eo) { Kit.exit(tl, t, ob, Object.assign({ style: "lift" }, eo || {})); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    ob.moveTo = function (tl, t, to, dur, ease) {
      var from = { x: ob.x, y: ob.y, s: ob.scale }, end = { x: to.x != null ? to.x : ob.x, y: to.y != null ? to.y : ob.y, s: to.scale != null ? to.scale : ob.scale };
      var px = Object.assign({}, from);
      tl.fromTo(px, from, Object.assign({}, end, { duration: dur || 1, ease: ease || "power2.inOut", immediateRender: false,
        onUpdate: function () { outer.setAttribute("transform", "translate(" + px.x + "," + px.y + ") scale(" + px.s + ")"); } }), t);
      ob.x = end.x; ob.y = end.y; ob.scale = end.s; return ob;
    };
    return ob;
  }

  // A small flat paper map card (sand land on navy sea, or on ivory for ledger) as a cut-out.
  // box = [x, y, w, h] (top-left), bounds = [[w,s],[e,n]].
  function mapCard(st, sc, o) {
    var x = o.box[0], y = o.box[1], w = o.box[2], h = o.box[3];
    var ob = cut(st, { x: x + w / 2, y: y + h / 2, parent: o.parent }, [
      { rect: [-w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 6], fill: o.frame || P.ivory, filter: "cut" }
    ]);
    var inner = S("svg", { x: -w / 2, y: -h / 2, width: w, height: h, viewBox: "0 0 " + w + " " + h, overflow: "hidden" }, ob.art);
    var map = Kit.flatMap(inner, { width: w, height: h, fitBounds: o.bounds, projection: o.projection || "mercator", land: o.land || "50m",
      landColor: o.landColor || P.sand, seaColor: o.seaColor || "#22384A", graticule: false, pad: o.pad == null ? 10 : o.pad, minArea: o.minArea || 1 });
    ob.map = map; ob.inner = inner;
    // screen position (stage px) of a lon/lat
    ob.at = function (ll) { var p = map.project(ll); return [x + p[0], y + p[1]]; };
    return ob;
  }

  // Bound statute book, closed, cover title on two lines (Norway's Petroleum Fund Act).
  function bookPieces() {
    return [
      { rect: [-200, -150, 400, 300, 10], fill: "#2E4A63" },                          // back board
      { rect: [-188, -140, 384, 286, 6], fill: P.ivory },                             // page block
      { d: "M-186,-128 L192,-128 M-186,-116 L192,-116 M-186,128 L192,128", stroke: P.chalkDeep, sw: 2, flat: true },
      { rect: [-206, -160, 400, 300, 10], fill: "#24506C" },                          // front cover
      { rect: [-206, -160, 44, 300, 8], fill: "#1B3D55", flat: true },                // spine band
      { rect: [-140, -118, 312, 216, 4], stroke: P.gold, sw: 3, flat: true },          // gilt frame
      { text: "PETROLEUM", x: 16, y: -46, size: 44, weight: 700, fill: P.goldCore, tracking: "0.06em" },
      { text: "FUND ACT", x: 16, y: 10, size: 44, weight: 700, fill: P.goldCore, tracking: "0.06em" },
      { text: "· 1990 ·", x: 16, y: 72, size: 40, font: "mono", weight: 700, fill: P.goldCore, tracking: "0.1em" }
    ];
  }

  // Coin (gold disc) for money flows.
  function coinPieces(r) {
    r = r || 20;
    return [{ circle: [0, 0, r], fill: P.gold }, { circle: [0, 0, r - 5], stroke: P.goldDeep, sw: 2.5, flat: true }];
  }

  // A stack of paper bills (n notes), bottom at y=0.
  function billsPieces(n) {
    var p = [];
    for (var i = 0; i < n; i++) {
      var y = -i * 22, dx = ((i * 37) % 9) - 4;
      p.push({ rect: [-90 + dx, y - 20, 180, 20, 3], fill: i % 2 ? "#E9E2C9" : "#F1EBD6", name: "bill", multi: true });
      p.push({ d: "M" + (-80 + dx) + "," + (y - 10) + " L" + (80 + dx) + "," + (y - 10), stroke: P.goldDeep, sw: 3, flat: true, name: "band", multi: true });
    }
    return p;
  }

  // A small guard hut (cut paper), ground at y=0.
  function hutPieces() {
    return [
      { rect: [-22, -30, 44, 30, 2], fill: P.ivory },
      { d: "M-30,-28 L0,-52 L30,-28Z", fill: P.red },
      { rect: [-6, -18, 12, 18, 1], fill: P.woodDark, flat: true }
    ];
  }

  // A simple parliament building (old, stable democracy).
  function hallPieces() {
    var p = [
      { rect: [-150, 40, 300, 22, 2], fill: P.chalkDeep },
      { rect: [-130, -60, 260, 100, 2], fill: P.ivory },
      { d: "M-150,-60 L0,-130 L150,-60Z", fill: P.chalkShade },
      { d: "M-150,-60 L150,-60", stroke: P.ink2, sw: 4, flat: true }
    ];
    for (var i = 0; i < 6; i++) p.push({ rect: [-112 + i * 44, -50, 14, 90, 2], fill: P.chalkDeep, flat: true });
    p.push({ d: "M0,-130 L0,-186", stroke: P.ink2, sw: 4, flat: true });
    p.push({ rect: [0, -186, 56, 36, 1], fill: P.red, flat: true });
    p.push({ d: "M16,-186 L16,-150 M0,-168 L56,-168", stroke: P.ivory, sw: 9, flat: true, cap: "butt" });
    p.push({ d: "M16,-186 L16,-150 M0,-168 L56,-168", stroke: "#24506C", sw: 4, flat: true, cap: "butt" });
    return p;
  }

  // v8 (owner note 6c-3): the three rocks up to 10% bigger with the gaps between them unchanged. k = 0..1.
  // [centre x, outward shift] per rock, in the islands' own units (art.js ISL).
  var ROCKS = [[-258, -30.1], [92, 0], [342, 21.6]];
  function growRocks(isl, k) {
    ROCKS.forEach(function (q, i) { var s = 1 + 0.1 * k; isl.island(i).g.setAttribute("transform", "translate(" + (q[0] + q[1] * k - q[0] * s).toFixed(2) + ",0) scale(" + s + ")"); });
  }
  // stage position of a point given in rock i's own units, with the rocks fully grown
  function rockPoint(o, i, x, y) { var s = o.size / 860; return [o.x + s * (ROCKS[i][0] + ROCKS[i][1] + (x - ROCKS[i][0]) * 1.1), o.y + s * 1.1 * y]; }

  // An open hand, fingers to the left; the palm is 160 units wide.
  function handPieces() {
    var skin = "#B9835C", crease = "#8A5C3C";
    return [
        { d: "M196,-44 C176,-70 150,-92 138,-112 C128,-130 150,-142 164,-126 C188,-100 226,-76 262,-46Z", fill: skin },
        { rect: [112, -50, 130, 38, 19], fill: skin }, { rect: [88, -10, 150, 40, 20], fill: skin }, { rect: [96, 31, 140, 39, 19], fill: skin }, { rect: [126, 71, 110, 39, 19], fill: skin },
        { d: "M204,-50 L262,-50 C284,-46 292,-30 330,-22 L330,84 C294,92 284,106 262,110 L204,110Z", fill: skin, flat: true },
        { d: "M216,-30 C236,0 238,50 222,92", stroke: crease, sw: 4, flat: true }];
  }

  // One bird's whole flight as a single path flown at one steady speed: climb, circle around `home`, glide down to `to`.
  // It speeds up gently over the first 0.9 s and slows over the last 1.6 s. Returns { at(t) -> [x, y, slope], v }.
  function flight(o) {
    var RUP = 0.9, RDN = 1.6, V0 = 0.35, V1 = 0.22, T = o.t1 - o.t0, eff = T - RUP * (1 - V0) / 2 - RDN * (1 - V1) / 2, want = o.v * eff;
    function loop(a) { return [o.home[0] + o.rx * Math.cos(a), o.home[1] + o.ry * Math.sin(a)]; }
    function tan(a) { var x = -o.rx * Math.sin(a) * o.dir, y = o.ry * Math.cos(a) * o.dir, l = Math.hypot(x, y); return [x / l, y / l]; }
    function bez(p, a, b, q2) { var out = []; for (var i = 0; i <= 60; i++) { var t = i / 60, u = 1 - t; out.push([0, 1].map(function (k) { return u * u * u * p[k] + 3 * u * u * t * a[k] + 3 * u * t * t * b[k] + t * t * t * q2[k]; })); } return out; }
    function len(p) { var s = 0; for (var i = 1; i < p.length; i++) s += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); return s; }
    function build(s0, turn) {
      var E = loop(s0), te = tan(s0), d1 = Math.hypot(E[0] - o.from[0], E[1] - o.from[1]) * 0.42, side = o.from[0] < o.to[0] ? 1 : -1;
      var p = bez(o.from, [o.from[0] + side * d1 * 0.5, o.from[1] - d1 * 0.8], [E[0] - te[0] * d1, E[1] - te[1] * d1], E), a1 = s0 + turn * o.dir, n = Math.max(1, Math.ceil(turn / 0.08));
      for (var i = 1; i <= n; i++) p.push(loop(s0 + (a1 - s0) * i / n));
      var X = loop(a1), tx = tan(a1), d2 = Math.hypot(o.to[0] - X[0], o.to[1] - X[1]) * 0.42, s2 = X[0] < o.to[0] ? 1 : -1;
      return p.concat(bez(X, [X[0] + tx[0] * d2, X[1] + tx[1] * d2], [o.to[0] - s2 * d2 * 0.75, o.to[1] - d2 * 0.5], o.to).slice(1));
    }
    // sharpest turn along the path, in radians over about 14 px
    function kink(p) { var q = [p[0]], w = 0; p.forEach(function (z) { var l = q[q.length - 1]; if (Math.hypot(z[0] - l[0], z[1] - l[1]) >= 14) q.push(z); });
      for (var i = 2; i < q.length; i++) { var a = Math.atan2(q[i - 1][1] - q[i - 2][1], q[i - 1][0] - q[i - 2][0]), b2 = Math.atan2(q[i][1] - q[i - 1][1], q[i][0] - q[i - 1][0]), d = Math.abs(b2 - a); w = Math.max(w, d > Math.PI ? 2 * Math.PI - d : d); } return w; }
    var best = null;
    for (var n0 = 0; n0 < 16; n0++) for (var k = 0; k <= 200; k++) { var s0 = o.a0 + n0 * Math.PI / 8, pp = build(s0, k * 0.1), L0 = len(pp), off = Math.abs(L0 / want - 1);
      if (best && off * 4 >= best.q) { if (L0 > want * 1.3) break; continue; }
      var score = off * 4 + Math.max(0, kink(pp) - 0.35) * 2; if (!best || score < best.q) best = { p: pp, L: L0, q: score }; }
    var pts = best.p, v = best.L / eff, cum = [0]; for (var i = 1; i < pts.length; i++) cum.push(cum[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    function dist(t) { t = Math.max(0, Math.min(T, t)); var s = 0, a = Math.min(t, RUP); s += V0 * a + (1 - V0) * a * a / (2 * RUP); if (t > RUP) s += Math.min(t, T - RDN) - RUP; if (t > T - RDN) { var b = t - (T - RDN); s += b - (1 - V1) * b * b / (2 * RDN); } return s * v; }
    return { v: v, at: function (t) { var s = Math.min(dist(t - o.t0), best.L), lo = 0, hi = cum.length - 1; while (hi - lo > 1) { var m = (lo + hi) >> 1; if (cum[m] <= s) lo = m; else hi = m; }
      var f = (s - cum[lo]) / Math.max(1e-6, cum[hi] - cum[lo]), A = pts[lo], B = pts[hi], h = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1; return [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, (B[1] - A[1]) / h * Math.max(-1, Math.min(1, (B[0] - A[0]) / h * 3))]; } };
  }

  window.C6 = { flight: flight, handPieces: handPieces, growRocks: growRocks, rockPoint: rockPoint, S: S, scene: scene, finish: finish, cut: cut, mapCard: mapCard, bookPieces: bookPieces, coinPieces: coinPieces,
    billsPieces: billsPieces, hutPieces: hutPieces, hallPieces: hallPieces };
})();
