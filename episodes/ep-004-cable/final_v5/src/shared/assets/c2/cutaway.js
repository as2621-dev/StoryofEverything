/* Story of Everything ep-004 "The Cable": THE CABLE CUT-AWAY, the episode's reference drawing of the cable. (v4)
 *
 * v4 (owner note, shots 11-13): the layers are truly COAXIAL. Every layer is a tube on the one axis y = 0; it is painted
 * from the outside in, and each inner layer starts INSIDE the hole in the middle of the end face around it. (Before, all
 * end faces were painted last, so the copper looked butted against the gum's rim, and softened gum slid off the axis.)
 *
 *   variant "1858" (default), outside in: iron armour wires, tarred hemp, gum coat, copper core.  names: iron hemp gum core
 *   variant "today", outside in: armour, pale plastic coat, thin copper tube, glass threads.  names: armour coat copper glass
 *
 *   const cab = CableCutaway(st, { x: 700, y: 560, scale: 1 });   // x,y = cable axis at the outermost step
 *   cab.place(tl, 0.8, { from: "left" });      cab.setFlush();     // every layer cut flush (a whole cable end)
 *   cab.slide(tl, 3.0, "iron", -2200, 0.6);                        // slide one tube along the axis (dx, local)
 *   cab.glow(tl, 5.4, 1, 0.5);  cab.glow(tl, t, 1, 0.4, { through: true });   // halo round the core / core seen through the gum
 *   cab.hot(tl, t, 1, 0.5);     cab.lights(tl, t, 1);
 *   cab.soften(tl, 27, 1, 1.6);   // the gum goes soft and uneven, always centred on the copper; opts.thinAt = a thin neck
 *   cab.pinhole(tl, 90.7, 340, 16);   cab.axis(tl, t, 1)   // dashed centre line through every layer
 *   cab.toScreen(lx, ly)  cab.endX("gum")  Kit.exit(tl, t, cab.body, { style: "lift" })  or cab.out(tl, t)
 *
 * Geometry (local units): radii iron 150, hemp 126, gum 100, core 42 (schematic); stepped ends (opts.steps) iron 0,
 * hemp 160, gum 520, core 760; the cable runs left to opts.x0 (-2400). Add the chip "SCHEMATIC · NOT TO SCALE".
 */
(function () {
  var NS = "http://www.w3.org/2000/svg", N = 0, K = 0.3; // K: end-face ellipse rx / ry
  function S(tag, a, p) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (p) p.appendChild(e);
    return e;
  }
  function f2(v) { return Math.round(v * 100) / 100; }
  function col() {
    var c = (window.CABLE_ICONS && window.CABLE_ICONS.colors) || {};
    var d = { copper: "#C8743A", copperDark: "#8E4A22", copperLight: "#E39A5C", gum: "#A8742E", gumDark: "#6E4A20",
      gumSheen: "#D9A95A", hemp: "#5A3E26", armour: "#8B9196", armourDark: "#5E656B", glass: "#E4EEEC",
      glassEdge: "#B9CCCA", teal: "#2E8C80", tealLight: "#6FD8C8", cream: "#F4F0E6" };
    for (var k in d) if (!c[k]) c[k] = d[k];
    c.hempLight = "#7A5838"; c.armourLight = "#B4B9BC"; c.coat = "#E3E0D6"; c.coatDark = "#C4C0B4"; c.hot = "#FFC873";
    c.gumFace = "#C08B3E"; c.hempFace = "#6B4B2F"; c.coatFace = "#F0EDE4"; c.hole = "#2B2118";
    return c;
  }
  // visible part of a tube of radius R from s to e: starts with the near half of the hole it comes out of (a left-bulging
  // arc), ends with the right half of its own end face; s = -Infinity means "runs off to the left"
  function tubeD(s, e, R, x0) {
    var kr = f2(R * K);
    if (s <= x0) return "M" + x0 + "," + (-R) + " L" + f2(e) + "," + (-R) + " A" + kr + "," + R + " 0 0 1 " + f2(e) + "," + R + " L" + x0 + "," + R + " Z";
    return "M" + f2(s) + "," + (-R) + " L" + f2(e) + "," + (-R) + " A" + kr + "," + R + " 0 0 1 " + f2(e) + "," + R + " L" + f2(s) + "," + R + " A" + kr + "," + R + " 0 0 1 " + f2(s) + "," + (-R) + " Z";
  }
  function ringD(x, R, r) { // end-face ring (outer R, inner r), concentric on (x, 0)
    var o = "M" + f2(x - R * K) + ",0 A" + f2(R * K) + "," + f2(R) + " 0 1 0 " + f2(x + R * K) + ",0 A" + f2(R * K) + "," + f2(R) + " 0 1 0 " + f2(x - R * K) + ",0 Z";
    if (!r) return o;
    return o + " M" + f2(x - r * K) + ",0 A" + f2(r * K) + "," + r + " 0 1 1 " + f2(x + r * K) + ",0 A" + f2(r * K) + "," + r + " 0 1 1 " + f2(x - r * K) + ",0 Z";
  }

  window.CableCutaway = function (st, o) {
    o = o || {};
    var id = "cab" + (++N), C = col(), variant = o.variant || "1858", x0 = o.x0 != null ? o.x0 : -2400;
    var fill = function (h) { return Kit.paperFill(st.svg, h); }, piece = Kit.filter(st.svg, "piece");
    var specs = variant === "today" ? [
      { name: "glass", R: 34, end: 760 }, { name: "copper", R: 46, end: 640 }, { name: "coat", R: 104, end: 480 }, { name: "armour", R: 150, end: 0 }
    ] : [
      { name: "core", R: 42, end: 760 }, { name: "gum", R: 100, end: 520 }, { name: "hemp", R: 126, end: 160 }, { name: "iron", R: 150, end: 0 }
    ];
    var steps = o.steps || {};
    specs.forEach(function (s) { if (steps[s.name] != null) s.end = steps[s.name]; });

    var outer = S("g", { class: "cable-cutaway" }, o.parent || st.top);
    var X = o.x != null ? o.x : 700, Y = o.y != null ? o.y : 560, SC = o.scale || 1;
    outer.setAttribute("transform", "translate(" + f2(X) + "," + f2(Y) + ") scale(" + f2(SC) + ")");
    var body = S("g", { filter: Kit.filter(st.svg, "lift") }, outer); // animated by place/out/Kit.exit
    var layers = {}, names = specs.map(function (s) { return s.name; });
    var coreName = variant === "today" ? "glass" : "core", gumName = variant === "today" ? "coat" : "gum", through;

    specs.slice().reverse().forEach(function (s, ri) { // painted from the outside in
      var i = specs.length - 1 - ri, inner = specs[i - 1] ? specs[i - 1].R : 0;
      var L = { name: s.name, R: s.R, r: inner, end: s.end, p: { dx: 0 }, shapes: [] };
      if (s.name === coreName) {
        through = S("path", { stroke: variant === "today" ? C.tealLight : C.hot, "stroke-width": 30, opacity: 0, fill: "none", "stroke-linecap": "butt", filter: Kit.filter(st.svg, "glow") }, body);
        L.halo = S("path", { fill: s.name === "glass" ? C.tealLight : C.copperLight, opacity: 0, filter: Kit.filter(st.svg, "glow") }, S("g", null, body));
      }
      L.bg = S("g", { filter: piece }, body);
      L.cg = S("g", { filter: piece }, body);
      var cp = S("clipPath", { id: id + "-" + s.name }, L.bg);
      L.clip = S("path", null, cp);
      var shape = function (c, op) { var e = S("path", { fill: c, opacity: op }, L.bg); L.shapes.push(e); return e; };
      var tex = function () { return S("g", { "clip-path": "url(#" + id + "-" + s.name + ")" }, L.bg); };
      var e0 = s.end, xx, n;
      var face = function (c) { // the hole, then the ring; both concentric
        if (inner) S("ellipse", { cx: e0, cy: 0, rx: f2(inner * K), ry: inner, fill: C.hole }, L.cg);
        L.cap = S("path", { d: ringD(e0, s.R, inner), fill: fill(c), "fill-rule": "evenodd" }, L.cg);
      };
      var rim = function (dark) { // a fine line round the hole and a soft contact shadow where the inner tube comes out
        if (!inner) return;
        S("ellipse", { cx: e0, cy: 0, rx: f2((inner + 3) * K), ry: inner + 3, fill: "none", stroke: dark, "stroke-width": 5, opacity: 0.55 }, L.cg);
      };
      if (s.name === "core") {
        L.shape = shape(fill(C.copper)); L.tex = tex();
        for (xx = x0; xx < e0 + 40; xx += 16) S("path", { d: "M" + xx + "," + (-s.R) + " L" + (xx - 22) + "," + s.R, stroke: C.copperDark, "stroke-width": 2.4, opacity: 0.5, fill: "none" }, L.tex);
        S("path", { d: "M" + x0 + "," + f2(-s.R * 0.5) + " H" + (e0 + 20), stroke: C.copperLight, "stroke-width": 7, opacity: 0.75, fill: "none" }, L.tex);
        S("path", { d: "M" + x0 + "," + f2(s.R * 0.72) + " H" + (e0 + 20), stroke: C.copperDark, "stroke-width": 16, opacity: 0.28, fill: "none" }, L.tex);
        L.hotEl = shape(C.hot, 0);
        L.cap = S("path", { d: ringD(e0, s.R, 0), fill: fill(C.copper) }, L.cg);
        [[0, 0], [0, -1], [0, 1], [0.87, -0.5], [0.87, 0.5], [-0.87, -0.5], [-0.87, 0.5]].forEach(function (q) {
          S("ellipse", { cx: f2(e0 + q[0] * s.R * 0.62 * K), cy: f2(q[1] * s.R * 0.62), rx: f2(s.R * 0.3 * K), ry: f2(s.R * 0.3), fill: C.copperLight, stroke: C.copperDark, "stroke-width": 1.5 }, L.cg);
        });
        L.capHot = S("path", { d: ringD(e0, s.R, 0), fill: C.hot, opacity: 0 }, L.cg);
      } else if (s.name === "glass") {
        L.shape = shape(fill(C.glassEdge)); L.tex = tex();
        [-20, -7, 7, 20].forEach(function (yy) { S("path", { d: "M" + x0 + "," + yy + " H" + (e0 + 20), stroke: C.glass, "stroke-width": 6, fill: "none", "stroke-linecap": "round" }, L.tex); });
        L.lights = S("g", { opacity: 0 }, L.tex);
        [-20, -7, 7, 20].forEach(function (yy, k) {
          for (xx = x0 + k * 37; xx < e0; xx += 150) S("path", { d: "M" + xx + "," + yy + " h34", stroke: C.tealLight, "stroke-width": 4, fill: "none", "stroke-linecap": "round" }, L.lights);
        });
        L.cap = S("path", { d: ringD(e0, s.R, 0), fill: fill(C.glassEdge) }, L.cg);
        [[0, -20], [0, -7], [0, 7], [0, 20]].forEach(function (q) { S("ellipse", { cx: e0, cy: q[1], rx: 2.6, ry: 5, fill: C.tealLight }, L.cg); });
      } else if (s.name === "copper") { // today: a thin copper tube round the glass
        L.shape = shape(fill(C.copper)); L.tex = tex();
        S("path", { d: "M" + x0 + "," + f2(-s.R * 0.55) + " H" + (e0 + 20), stroke: C.copperLight, "stroke-width": 5, opacity: 0.8, fill: "none" }, L.tex);
        S("path", { d: "M" + x0 + "," + f2(s.R * 0.6) + " H" + (e0 + 20), stroke: C.copperDark, "stroke-width": 6, opacity: 0.45, fill: "none" }, L.tex);
        face(C.copperLight); rim(C.copperDark);
      } else if (s.name === "gum") {
        L.shape = shape(fill(C.gum)); L.tex = tex();
        L.sheen = S("path", { fill: C.gumSheen, opacity: 0.55 }, L.tex);
        L.shade = S("path", { fill: C.gumDark, opacity: 0.28 }, L.tex);
        L.holes = S("g", null, L.tex);
        face(C.gumFace); rim(C.gumDark);
      } else if (s.name === "hemp" || s.name === "coat") {
        var hc = s.name === "hemp" ? C.hemp : C.coat, hl = s.name === "hemp" ? C.hempLight : C.coatDark;
        L.shape = shape(fill(hc)); L.tex = tex();
        if (s.name === "hemp") {
          for (xx = x0; xx < e0 + 60; xx += 13) S("path", { d: "M" + xx + "," + (-s.R) + " L" + (xx + 34) + "," + s.R, stroke: hl, "stroke-width": 2.2, "stroke-dasharray": "14 6", opacity: 0.8, fill: "none" }, L.tex);
        } else S("path", { d: "M" + x0 + "," + f2(-s.R * 0.55) + " H" + (e0 + 20), stroke: "#F4F2EC", "stroke-width": 14, opacity: 0.7, fill: "none" }, L.tex);
        S("path", { d: "M" + x0 + "," + f2(s.R * 0.74) + " H" + (e0 + 40), stroke: s.name === "hemp" ? "#2E1E10" : C.coatDark, "stroke-width": s.R * 0.42, opacity: 0.25, fill: "none" }, L.tex);
        face(s.name === "hemp" ? C.hempFace : C.coatFace);
        if (s.name === "hemp") for (n = 0; n < 34; n++) { var a = n / 34 * Math.PI * 2, rm = (s.R + inner) / 2; S("circle", { cx: f2(e0 + Math.cos(a) * rm * K), cy: f2(Math.sin(a) * rm), r: 2.4, fill: hl }, L.cg); }
        rim(s.name === "hemp" ? "#2E1E10" : C.coatDark);
      } else { // iron / armour
        L.shape = shape(fill(C.armour)); L.tex = tex();
        for (xx = x0; xx < e0 + 120; xx += 24) {
          S("path", { d: "M" + xx + "," + (-s.R) + " L" + (xx - 70) + "," + s.R, stroke: C.armourDark, "stroke-width": 3.2, fill: "none" }, L.tex);
          S("path", { d: "M" + (xx - 9) + "," + (-s.R) + " L" + (xx - 79) + "," + s.R, stroke: C.armourLight, "stroke-width": 3, opacity: 0.8, fill: "none" }, L.tex);
        }
        S("path", { d: "M" + x0 + "," + f2(s.R * 0.68) + " H" + (e0 + 60), stroke: C.armourDark, "stroke-width": s.R * 0.5, opacity: 0.26, fill: "none" }, L.tex);
        S("path", { d: "M" + x0 + "," + f2(-s.R * 0.55) + " H" + (e0 + 60), stroke: "#FFFFFF", "stroke-width": s.R * 0.22, opacity: 0.12, fill: "none" }, L.tex);
        face(C.armourDark);
        var rw = (s.R - inner) / 2, rmid = (s.R + inner) / 2;
        for (n = 0; n < 18; n++) { var b = n / 18 * Math.PI * 2; S("ellipse", { cx: f2(e0 + Math.cos(b) * rmid * K), cy: f2(Math.sin(b) * rmid), rx: f2(Math.max(3, rw * 0.95 * 0.55)), ry: f2(rw * 0.95), fill: C.armourLight, stroke: C.armourDark, "stroke-width": 1.4 }, L.cg); }
        rim("#2F3439");
      }
      layers[s.name] = L;
    });
    var core = layers[coreName], gumL = layers[gumName];

    // the gum's outline: radius along the axis, the same above and below, so it always stays centred on the copper
    var soft = { a: 0 }, G = layers.gum, rr = Kit.rng(o.seed || "cable-gum"), ph = [rr() * 6, rr() * 6];
    function gumR(x) {
      var u = x * 0.018, a = soft.a, wob = Math.sin(u + ph[0]) * 6 + Math.sin(u * 2.3 + ph[1]) * 3.5;
      var dip = o.thinAt != null ? Math.exp(-Math.pow((x - o.thinAt) / 40, 2)) * G.R * 0.36 : 0;
      return Math.max(G.r + 8, G.R + a * (wob - 3 - dip));
    }
    function gumD(s) {
      var xs = [Math.max(x0, s)], x, e = G.end, near = Math.max(xs[0], e - 760);
      if (near > xs[0]) xs.push(near);
      for (x = Math.ceil(near / 12) * 12; x < e; x += 12) if (x > near) xs.push(x);
      if (e > xs[0]) xs.push(e);
      var R = xs.map(gumR), Re = R[R.length - 1], Rs = R[0], q;
      q = "M" + xs.map(function (v, k) { return f2(v) + "," + f2(-R[k]); }).join(" L") + " A" + f2(Re * K) + "," + f2(Re) + " 0 0 1 " + f2(e) + "," + f2(Re);
      for (var k = xs.length - 1; k >= 0; k--) q += " L" + f2(xs[k]) + "," + f2(R[k]);
      if (s > x0) q += " A" + f2(Rs * K) + "," + f2(Rs) + " 0 0 1 " + f2(xs[0]) + "," + f2(-Rs);
      var band = function (k0, k1) { // a strip of the gum between two fractions of its radius
        return "M" + f2(xs[0] - 40) + "," + f2(Rs * k0) + " L" + xs.map(function (v, j) { return f2(v) + "," + f2(R[j] * k0); }).join(" L") + " L" + f2(e + 40) + "," + f2(Re * k0) + " L" + f2(e + 40) + "," + f2(Re * k1) + " L" + xs.slice().reverse().map(function (v, j) { return f2(v) + "," + f2(R[xs.length - 1 - j] * k1); }).join(" L") + " L" + f2(xs[0] - 40) + "," + f2(Rs * k1) + " Z";
      };
      G.sheen.setAttribute("d", band(-0.74, -0.5)); G.sheen.setAttribute("opacity", f2(0.55 - soft.a * 0.12));
      G.shade.setAttribute("d", band(0.6, 1.02)); G.cap.setAttribute("d", ringD(e, Re, G.r));
      return q + " Z";
    }
    // every layer starts at the furthest cut end of the tubes around it
    function paint() {
      var s = -1e9;
      specs.slice().reverse().forEach(function (sp) {
        var L = layers[sp.name], ls = s - L.p.dx, tr = "translate(" + f2(L.p.dx) + ",0)", d;
        L.bg.setAttribute("transform", tr); L.cg.setAttribute("transform", tr);
        var hid = ls > L.end + 0.5;
        L.bg.setAttribute("visibility", hid ? "hidden" : "visible"); L.cg.setAttribute("visibility", hid ? "hidden" : "visible");
        if (!hid) {
          d = L === G ? gumD(ls) : tubeD(ls, L.end, L.R, x0);
          L.shapes.forEach(function (e) { e.setAttribute("d", d); }); L.clip.setAttribute("d", d);
        }
        if (L === core) {
          L.halo.setAttribute("d", tubeD(ls, L.end, L.R + 20, x0)); L.halo.setAttribute("transform", tr);
          var ge = gumL.end + gumL.p.dx;
          through.setAttribute("d", "M" + f2(Math.max(x0, L.under)) + ",0 H" + f2(Math.max(L.under, Math.min(ge, L.end + L.p.dx))));
        }
        if (L === gumL) core.under = Math.max(x0, s); // where the gum itself comes into view
        s = Math.max(s, L.end + L.p.dx);
      });
    }

    var axisEl = null;
    var api = { el: outer, body: body, layers: layers, names: names, variant: variant, x: X, y: Y, scale: SC, paint: paint, gumR: gumR,
      endX: function (n) { return layers[n].end; },
      toScreen: function (lx, ly) { return [X + lx * SC, Y + (ly || 0) * SC]; },
      flushOffsets: function () { var e = core.end, r = {}; names.forEach(function (n) { r[n] = e - layers[n].end; }); return r; },
      setFlush: function () { var f = api.flushOffsets(); names.forEach(function (n) { layers[n].p.dx = f[n]; }); paint(); return api; },
      setDx: function (n, dx) { layers[n].p.dx = dx; paint(); return api; },
      slide: function (tl, t, n, to, dur, ease, from) {
        var L = layers[n], cfg = { dx: to, duration: dur || 0.6, ease: ease || "power3.inOut", immediateRender: false, lazy: false, onUpdate: paint };
        if (from != null) tl.fromTo(L.p, { dx: from }, cfg, t); else tl.to(L.p, cfg, t);
        return api;
      },
      glow: function (tl, t, to, dur, opt) {
        var els = [core.halo];
        if (opt && opt.through) els = [through];
        if (opt && opt.both) els = [core.halo, through];
        tl.to(els, { opacity: to, duration: dur || 0.5, ease: "power2.out" }, t);
        return api;
      },
      hot: function (tl, t, to, dur) {
        if (!core.hotEl) return api;
        tl.to([core.hotEl, core.capHot], { opacity: to * 0.75, duration: dur || 0.5, ease: "power2.inOut" }, t);
        return api;
      },
      lights: function (tl, t, to, dur) { if (core.lights) tl.to(core.lights, { opacity: to, duration: dur || 0.4 }, t); return api; },
      setSoft: function (a) { soft.a = a; paint(); return api; },
      soften: function (tl, t, to, dur) {
        tl.to(soft, { a: to, duration: dur || 1.5, ease: "sine.inOut", onUpdate: paint, immediateRender: false, lazy: false }, t);
        return api;
      },
      // a dashed centre line through every layer: "one axis"
      axis: function (tl, t, to, dur) {
        if (!axisEl) axisEl = S("path", { d: "M" + (core.end + 14) + ",0 H" + (core.end + 260), stroke: "#242018", "stroke-width": 4, "stroke-dasharray": "22 12", fill: "none", opacity: 0 }, body);
        tl.to(axisEl, { opacity: to, duration: dur || 0.3 }, t);
        return api;
      },
      pinhole: function (tl, t, lx, r, dur) {
        var ly = -G.R * 0.25;
        var hole = S("g", { transform: "translate(" + f2(lx) + "," + f2(ly) + ")" }, G.holes);
        var inner = S("g", { transform: "scale(0)" }, hole);
        S("ellipse", { cx: 0, cy: 0, rx: f2(r * 1.25), ry: f2(r), fill: C.gumDark }, inner);
        S("ellipse", { cx: 0, cy: f2(r * 0.12), rx: f2(r * 0.8), ry: f2(r * 0.62), fill: C.copper }, inner);
        S("ellipse", { cx: f2(-r * 0.2), cy: f2(-r * 0.1), rx: f2(r * 0.3), ry: f2(r * 0.22), fill: C.hot }, inner);
        var p = { s: 0 };
        tl.to(p, { s: 1, duration: dur || 0.35, ease: "back.out(2)", immediateRender: false, lazy: false,
          onUpdate: function () { inner.setAttribute("transform", "scale(" + f2(p.s) + ")"); } }, t);
        return { el: hole, x: lx, y: ly };
      },
      place: function (tl, t, po) {
        po = po || {};
        var dir = po.from || "left", dist = po.dist || 50, rot = po.rot != null ? po.rot : 2.5;
        var dx = dir === "left" ? -dist : dir === "right" ? dist : 0, dy = dir === "top" ? -dist : dir === "bottom" ? dist : 0;
        tl.fromTo(body, { x: dx, y: dy, rotation: rot, opacity: 0, svgOrigin: "0 0" },
          { x: 0, y: 0, rotation: 0, opacity: 1, duration: po.dur || 0.6, ease: "back.out(1.2)", immediateRender: true }, t);
        return api;
      },
      out: function (tl, t) { Kit.exit(tl, t, body, { style: "lift" }); return api; }
    };
    paint();
    if (o.flush) api.setFlush();
    return api;
  };
})();
