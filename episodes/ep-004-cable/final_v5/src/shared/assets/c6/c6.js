// c6 helpers for ep-004 "The Cable": piece renderer in the kit's cut-paper style, transform proxies, the five reason
// icons (fallback drawings, used only when c1's icons.js / window.CABLE_ICONS is absent), the cable cut-away (1858 and
// today), teal light-dash streams, 1/0 tokens, phone in hand, cell tower, modern cable ship and grapnel.
(function () {
  var NS = "http://www.w3.org/2000/svg";
  var UID = 0;
  function S(tag, a, p) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (p) p.appendChild(e);
    return e;
  }
  function f2(v) { return Math.round(v * 100) / 100; }
  function hex(c) { return (window.Kit && Kit.C[c]) || c; }
  function rr(x, y, w, h, r) {
    return "M" + (x + r) + "," + y + " H" + (x + w - r) + " Q" + (x + w) + "," + y + " " + (x + w) + "," + (y + r) +
      " V" + (y + h - r) + " Q" + (x + w) + "," + (y + h) + " " + (x + w - r) + "," + (y + h) + " H" + (x + r) +
      " Q" + x + "," + (y + h) + " " + x + "," + (y + h - r) + " V" + (y + r) + " Q" + x + "," + y + " " + (x + r) + "," + y + "Z";
  }
  // pieces: {d|circle|ellipse|text, fill, solid, stroke, sw, dash, flat, opacity, transform, group, name}
  function draw(st, parent, pieces) {
    var parts = {};
    pieces.forEach(function (p) {
      if (p.group) {
        var gg = S("g", { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(st.svg, "piece") }, parent);
        var sub = draw(st, gg, p.group.map(function (q) { return Object.assign({ flat: true }, q); }));
        Object.assign(parts, sub);
        if (p.name) parts[p.name] = gg;
        return;
      }
      var a = { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(st.svg, "piece") };
      a.fill = p.fill ? (p.solid ? hex(p.fill) : Kit.paperFill(st.svg, hex(p.fill))) : "none";
      if (p.stroke) {
        a.stroke = hex(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = p.cap || "round"; a["stroke-linejoin"] = "round";
        if (p.dash) a["stroke-dasharray"] = p.dash;
      }
      var e;
      if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; e = S("circle", a, parent); }
      else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; e = S("ellipse", a, parent); }
      else if (p.text != null) {
        a.x = p.x || 0; a.y = p.y || 0; a["text-anchor"] = p.anchor || "middle";
        a["font-family"] = p.font || "Newsreader"; a["font-size"] = p.size || 30; a["font-weight"] = p.weight || 700;
        if (p.tracking) a["letter-spacing"] = p.tracking;
        a.fill = hex(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
      }
      else { a.d = p.d; e = S("path", a, parent); }
      if (p.name) parts[p.name] = e;
    });
    return parts;
  }

  // ------------------------------------------------------------ transform proxies
  function obj(parent, o) {
    o = o || {};
    var outer = S("g", null, parent), inner = S("g", null, outer);
    var px = o.pivot ? o.pivot[0] : 0, py = o.pivot ? o.pivot[1] : 0;
    var api = { outer: outer, g: inner, x: o.x != null ? o.x : px, y: o.y != null ? o.y : py, s: o.s || 1,
      p: { dx: 0, dy: 0, r: 0, ds: 1, sx: 1, sy: 1, o: o.hidden ? 0 : 1 } };
    api.set = function () {
      var p = api.p, s = api.s * p.ds;
      outer.setAttribute("transform", "translate(" + f2(api.x + p.dx) + "," + f2(api.y + p.dy) + ") rotate(" + f2(p.r) + ") scale(" + f2(s * p.sx) + "," + f2(s * p.sy) + ") translate(" + (-px) + "," + (-py) + ")");
      outer.setAttribute("opacity", f2(Math.max(0, Math.min(1, p.o))));
    };
    api.set();
    return api;
  }
  function tw(tl, o, t, from, to, dur, ease) {
    tl.fromTo(o.p, Object.assign({}, from), Object.assign({ duration: dur, ease: ease || "power2.out", onUpdate: o.set, immediateRender: false, lazy: false }, to), t);
  }
  function place(tl, o, t, po) {
    po = po || {};
    var dir = po.from || "bottom", dist = po.dist || 40, rot = po.rot != null ? po.rot : 3;
    var dx = dir === "left" ? -dist : dir === "right" ? dist : 0, dy = dir === "top" ? -dist : dir === "bottom" ? dist : 0;
    tw(tl, o, t, { dx: dx, dy: dy, r: rot }, { dx: 0, dy: 0, r: 0 }, po.dur || 0.55, "back.out(1.2)");
    tw(tl, o, t, { o: 0 }, { o: 1 }, 0.12, "none");
  }
  function pop(tl, o, t, dur) { tw(tl, o, t, { ds: 0.3, o: 0 }, { ds: 1, o: 1 }, dur || 0.28, "back.out(1.6)"); }
  function lift(tl, o, t, seed) { // the kit's lift exit for our own proxies
    var r = (Kit.hash2(seed || 7, 1) - 0.5) * 7;
    tw(tl, o, t, { dy: 0, r: 0, ds: 1, o: 1 }, { dy: -26, r: r, ds: 1.03, o: 0 }, 0.5, "power2.in");
  }
  // a fade of any element's opacity attribute, seek-safe
  function fade(tl, el, t, from, to, dur) {
    var p = { o: from };
    tl.fromTo(p, { o: from }, { o: to, duration: dur || 0.4, ease: "power1.inOut", immediateRender: false, lazy: false,
      onUpdate: function () { el.setAttribute("opacity", f2(p.o)); } }, t);
  }
  // draw a path on with stroke-dashoffset (the path must be in the DOM)
  function drawOn(tl, el, t, dur, ease) {
    var L = el.getTotalLength(); el.setAttribute("stroke-dasharray", f2(L) + " " + f2(L + 10)); el.setAttribute("stroke-dashoffset", f2(L));
    var p = { v: L };
    tl.fromTo(p, { v: L }, { v: 0, duration: dur || 0.6, ease: ease || "power2.inOut", immediateRender: false, lazy: false,
      onUpdate: function () { el.setAttribute("stroke-dashoffset", f2(p.v)); } }, t);
  }

  // ------------------------------------------------------------ polyline lookup (Catmull-Rom smoothing optional)
  function poly(pts, smooth, n) {
    var dense = [];
    if (smooth && pts.length > 2) {
      n = n || 16;
      for (var i = 0; i < pts.length - 1; i++) {
        var p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
        for (var k = 0; k < n; k++) {
          var t = k / n, t2 = t * t, t3 = t2 * t;
          dense.push([0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
            0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
        }
      }
      dense.push(pts[pts.length - 1]);
    } else dense = pts.slice();
    var cum = [0];
    for (var j = 1; j < dense.length; j++) cum.push(cum[j - 1] + Math.hypot(dense[j][0] - dense[j - 1][0], dense[j][1] - dense[j - 1][1]));
    var api = { pts: dense, L: cum[cum.length - 1],
      d: dense.map(function (p, i) { return (i ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join(""),
      at: function (s) {
        s = Math.max(0, Math.min(api.L, s));
        var lo = 0, hi = cum.length - 1;
        while (hi - lo > 1) { var m = (lo + hi) >> 1; if (cum[m] < s) lo = m; else hi = m; }
        var seg = cum[hi] - cum[lo] || 1, u = (s - cum[lo]) / seg;
        return [dense[lo][0] + (dense[hi][0] - dense[lo][0]) * u, dense[lo][1] + (dense[hi][1] - dense[lo][1]) * u];
      } };
    return api;
  }

  // ------------------------------------------------------------ teal light dashes racing along a polyline
  // o: { color, width, len, gap, speed (px/s), t0 (time the stream starts), front: px/s or 0 (no front: whole line lit),
  //      s0 (front start distance), opacity, shimmer, glow }
  function dashStream(parent, pl, o) {
    o = o || {};
    var g = S("g", { opacity: o.opacity != null ? o.opacity : 1 }, parent);
    var len = o.len || 16, gap = o.gap || 26, period = len + gap, n = Math.ceil(pl.L / period) + 2;
    var col = o.color || "#5CCFC0", w = o.width || 5, els = [], glowEls = [];
    for (var i = 0; i < n; i++) {
      if (o.glow) glowEls.push(S("line", { stroke: col, "stroke-width": w * 2.6, "stroke-linecap": "round", opacity: 0, "stroke-opacity": 0.22 }, g));
      els.push(S("line", { stroke: col, "stroke-width": w, "stroke-linecap": "round", opacity: 0 }, g));
    }
    var dir = o.reverse ? -1 : 1;
    function update(time) {
      var dt = Math.max(0, time - (o.t0 || 0));
      var front = o.frontFn ? o.frontFn(time) : o.front ? (o.s0 || 0) + o.front * dt : pl.L + 1;
      if (time < (o.t0 || 0)) front = -1;
      var off = ((o.speed || 600) * dt) % period;
      for (var i = 0; i < n; i++) {
        var s = dir > 0 ? (i - 1) * period + off : pl.L - ((i - 1) * period + off) - len;
        var a = Math.max(0, s), b = Math.min(pl.L, s + len, front);
        var e = els[i];
        if (b - a < 1.5) { e.setAttribute("opacity", 0); if (glowEls[i]) glowEls[i].setAttribute("opacity", 0); continue; }
        var p = pl.at(a), q = pl.at(b);
        var sh = o.shimmer === false ? 1 : 0.72 + 0.28 * Math.sin(time * 11 + i * 1.93);
        e.setAttribute("x1", f2(p[0])); e.setAttribute("y1", f2(p[1])); e.setAttribute("x2", f2(q[0])); e.setAttribute("y2", f2(q[1]));
        e.setAttribute("opacity", f2(sh));
        if (glowEls[i]) { var ge = glowEls[i]; ge.setAttribute("x1", f2(p[0])); ge.setAttribute("y1", f2(p[1])); ge.setAttribute("x2", f2(q[0])); ge.setAttribute("y2", f2(q[1])); ge.setAttribute("opacity", f2(sh)); }
      }
    }
    update(-1e9);
    return { g: g, update: update,
      run: function (tl, a, b) { var p = { t: a }; tl.fromTo(p, { t: a }, { t: b, duration: b - a, ease: "none", immediateRender: false, lazy: false, onUpdate: function () { update(p.t); } }, a); } };
  }

  // ------------------------------------------------------------ colours
  var COL = {
    copper: "#D27A36", copperHi: "#F0A868", copperDark: "#8A4A22", gum: "#7E4E24", gumSheen: "#C99A55",
    hemp: "#4E3423", hempLine: "#3A2618", iron: "#8E9396", ironDark: "#5F6468", plastic: "#E6E2D6", plasticSheen: "#F7F4EC",
    glass: "#D8E8E6", tealLight: "#5CCFC0", tealInk: "#2E7A72", gel: "#24313A", ink: "#242018", chip: "#E9E1CC"
  };
  (function () { // the episode palette from c1's icons.js, when loaded
    var c = window.CABLE_ICONS && window.CABLE_ICONS.colors; if (!c) return;
    var map = { copper: "copper", copperHi: "copperLight", copperDark: "copperDark", gum: "gum", gumSheen: "gumSheen", hemp: "hemp",
      iron: "armour", ironDark: "armourDark", glass: "glass", tealLight: "tealLight", tealInk: "teal" };
    for (var k in map) if (c[map[k]]) COL[k] = c[map[k]];
  })();

  // ------------------------------------------------------------ reason icons (fallback; c1 owns the designs)
  var ICONS = {
    bolt: function () { return [{ d: "M10,-46 L-22,6 L-2,6 L-14,46 L24,-10 L4,-10 L18,-46Z", fill: COL.copper }]; },
    leaf: function () {
      return [{ d: "M0,42 C-36,18 -32,-30 0,-46 C32,-30 36,18 0,42Z", fill: "#A0662A" },
        { d: "M0,38 L0,-38", stroke: "#6E4420", sw: 3, flat: true },
        { d: "M20,22 C26,30 26,38 20,40 C14,38 14,30 20,22Z", fill: "#E2AF51", flat: true }];
    },
    ships: function () {
      return [{ d: "M-50,8 L-12,8 L-4,-4 L-50,-4Z", fill: "#7C848A" }, { d: "M50,8 L12,8 L4,-4 L50,-4Z", fill: "#7C848A" },
        { d: "M-34,-4 V-26", stroke: "#5F6468", sw: 3, flat: true }, { d: "M34,-4 V-26", stroke: "#5F6468", sw: 3, flat: true },
        { d: "M-10,18 Q0,26 10,18", stroke: COL.copper, sw: 3, flat: true }];
    },
    ship: function () {
      var p = [{ d: "M-52,6 L46,6 L52,-8 L-54,-8Z", fill: "#2F3A44" }];
      [-34, -20, -6, 8, 22].forEach(function (x) { p.push({ d: rr(x, -24, 8, 16, 1), fill: "#4A4F55", flat: true }); });
      return p;
    },
    thread: function () {
      return [{ d: "M-46,30 C-16,10 16,-10 46,-30", stroke: COL.glass, sw: 6 },
        { circle: [0, 0, 9], fill: COL.tealLight, solid: true, flat: true },
        { d: "M0,-18 V-12 M0,12 V18 M-18,0 H-12 M12,0 H18", stroke: COL.tealLight, sw: 3, flat: true }];
    }
  };
  function reasons() {
    var I = window.CABLE_ICONS;
    if (I && I.reasons) return I.reasons;
    var f = function (k, alts) {
      if (I) { if (I[k]) return I[k]; for (var i = 0; i < alts.length; i++) if (I[alts[i]]) return I[alts[i]]; }
      return ICONS[k];
    };
    return [{ icon: f("bolt", ["fault"]), label: "The fault" }, { icon: f("leaf", ["gum"]), label: "The gum" },
      { icon: f("ships", ["ocean", "twoShips"]), label: "The ocean" }, { icon: f("ship", ["bigShip", "greatEastern"]), label: "The ship" },
      { icon: f("thread", ["floor", "glass", "glassThread"]), label: "The floor" }];
  }

  // ------------------------------------------------------------ cable cut-away (side view, stepped layers)
  // o: { x0, y, dir (+1 core end to the right, -1 to the left), layers: [{ name, r, end, fill, kind }] outer to inner }
  // kinds: "armour" (helical wires), "hemp" (fine twist), "gum" / "plastic" (soft sheen), "copper", "glass"
  function shade(hx, k) {
    var n = parseInt(hx.slice(1), 16), r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
    function c(v) { return Math.max(0, Math.min(255, Math.round(v * k))); }
    return "#" + ((1 << 24) + (c(r) << 16) + (c(g) << 8) + c(b)).toString(16).slice(1);
  }
  function cutaway(st, parent, o) {
    var y = o.y, dir = o.dir || 1, start = o.x0, out = { layers: [] };
    o.layers.forEach(function (L, i) {
      var a = i === 0 ? start : o.layers[i - 1].end, b = L.end, x1 = Math.min(a, b), w = Math.abs(b - a), r = L.r;
      var g = S("g", { filter: Kit.filter(st.svg, "piece") }, parent);
      var body = S("path", { d: rr(x1, y - r, w, 2 * r, 2), fill: Kit.paperFill(st.svg, L.fill) }, g);
      var id = "c6clip" + (++UID);
      var cp = S("clipPath", { id: id }, g); S("rect", { x: x1, y: y - r, width: w, height: 2 * r }, cp);
      var tex = S("g", { "clip-path": "url(#" + id + ")" }, g);
      if (L.kind === "armour") {
        for (var x = x1 - r; x < x1 + w + r; x += 15) S("path", { d: "M" + x + "," + (y - r) + " L" + (x + r * 0.55) + "," + (y + r), stroke: shade(L.fill, 0.66), "stroke-width": 3.2, fill: "none" }, tex);
        S("rect", { x: x1, y: y - r * 0.8, width: w, height: r * 0.18, fill: "#FFFFFF", opacity: 0.16 }, tex);
      } else if (L.kind === "hemp") {
        for (var xh = x1 - r; xh < x1 + w + r; xh += 9) S("path", { d: "M" + xh + "," + (y - r) + " L" + (xh - r * 0.45) + "," + (y + r), stroke: COL.hempLine, "stroke-width": 2.2, fill: "none", opacity: 0.8 }, tex);
      } else if (L.kind === "gum" || L.kind === "plastic") {
        S("rect", { x: x1 + 6, y: y - r * 0.62, width: Math.max(0, w - 12), height: r * 0.2, rx: r * 0.1, fill: L.kind === "gum" ? COL.gumSheen : COL.plasticSheen, opacity: 0.55 }, tex);
      } else if (L.kind === "copper") {
        S("rect", { x: x1, y: y - r * 0.5, width: w, height: Math.max(2, r * 0.22), fill: COL.copperHi, opacity: 0.6 }, tex);
        if (r > 16) for (var xc = x1 - r; xc < x1 + w + r; xc += 12) S("path", { d: "M" + xc + "," + (y - r) + " L" + (xc + r * 0.6) + "," + (y + r), stroke: COL.copperDark, "stroke-width": 1.6, fill: "none", opacity: 0.45 }, tex);
      } else if (L.kind === "glass") {
        [-0.42, 0, 0.42].forEach(function (k) { S("line", { x1: x1, x2: x1 + w, y1: y + r * k, y2: y + r * k, stroke: "#B9D3D0", "stroke-width": 2, opacity: 0.9 }, tex); });
      }
      // the cut face at this layer's end
      var face = S("ellipse", { cx: b, cy: y, rx: Math.max(5, r * 0.26), ry: r, fill: Kit.paperFill(st.svg, shade(L.fill, 0.82)) }, g);
      out.layers.push({ g: g, body: body, face: face, a: a, b: b, r: r, mid: (a + b) / 2, name: L.name });
    });
    return out;
  }

  // ------------------------------------------------------------ small drawings
  function phoneInHand() { // phone centre (0,0), hand below; anonymous paper hand
    return [
      { d: "M-36,150 L44,150 L50,260 L-44,260Z", fill: "#56697A" },
      { d: "M-54,26 C-66,86 -44,148 -12,160 L44,160 C60,112 64,64 50,24 Z", fill: "#D9A47E" },
      { d: rr(-40, -74, 80, 148, 13), fill: "#2B3138" },
      { d: rr(-32, -62, 64, 112, 6), fill: "#CFE3E0", flat: true },
      { circle: [0, 62, 5], fill: "#5A6168", flat: true },
      { d: rr(-58, -6, 28, 18, 9), fill: "#D9A47E" },
      { d: rr(-60, 16, 30, 18, 9), fill: "#D9A47E" },
      { d: rr(-58, 38, 28, 18, 9), fill: "#D9A47E" },
      { d: "M48,60 C58,40 54,14 40,0 C34,8 34,30 38,56Z", fill: "#CF9A74" }
    ];
  }
  function tower(h) { // base centre (0,0), height h
    h = h || 460;
    var p = [{ d: "M-44,0 L-8," + (-h) + " M44,0 L8," + (-h), stroke: "#6E747A", sw: 9 }];
    var br = "";
    for (var k = 0; k < 7; k++) {
      var y0 = -k * h / 7, y1 = -(k + 1) * h / 7, w0 = 44 - 36 * (k / 7), w1 = 44 - 36 * ((k + 1) / 7);
      br += "M" + (-w0) + "," + y0 + " L" + w1 + "," + y1 + " M" + w0 + "," + y0 + " L" + (-w1) + "," + y1 + " M" + (-w1) + "," + y1 + " L" + w1 + "," + y1 + " ";
    }
    p.push({ d: br, stroke: "#8E9396", sw: 3.5, flat: true });
    p.push({ d: rr(-30, -h - 6, 14, 56, 3), fill: "#E7E1D2" });
    p.push({ d: rr(16, -h - 6, 14, 56, 3), fill: "#E7E1D2" });
    p.push({ d: rr(-7, -h - 14, 14, 62, 3), fill: "#E7E1D2" });
    p.push({ d: "M0," + (-h - 14) + " V" + (-h - 60), stroke: "#6E747A", sw: 4, flat: true });
    p.push({ d: rr(-56, -8, 112, 14, 3), fill: "#8A8578" });
    return p;
  }
  function token(digit) { // a 1 or 0 on a paper chip, centred
    return [{ d: rr(-16, -21, 32, 42, 4), fill: "#EFE7D2" },
      { text: digit, x: 0, y: 11, size: 30, font: "IBM Plex Mono", weight: 700, fill: COL.tealInk, flat: true }];
  }
  function cableShip() { // waterline centre (0,0), bow to the right, about 560 long
    return [
      { d: "M-262,-54 L246,-54 L290,-88 L298,-82 L268,0 L-250,0 Q-262,-22 -262,-54Z", fill: "#34404A" },
      { d: "M-256,-12 L272,-12 L268,0 L-250,0Z", fill: "#A8442E", flat: true },
      { d: rr(60, -152, 160, 100, 6), fill: "#E8E2D3" },
      { d: rr(72, -138, 136, 14, 3), fill: "#2B3138", flat: true },
      { d: rr(96, -196, 96, 46, 4), fill: "#E8E2D3" },
      { d: rr(106, -186, 76, 10, 2), fill: "#2B3138", flat: true },
      { d: "M144,-196 V-252", stroke: "#7D8389", sw: 4, flat: true },
      { d: rr(-30, -124, 44, 72, 4), fill: "#E8E2D3" },
      { d: rr(-30, -124, 44, 14, 3), fill: "#2B3138", flat: true },
      { d: "M-246,-54 L-214,-158 L-182,-54", stroke: "#E2AF51", sw: 9 },
      { circle: [286, -96, 17], fill: "#8E9396" },
      { circle: [286, -96, 6], fill: "#5F6468", flat: true },
      { d: rr(-150, -82, 110, 28, 4), fill: "#5F6B75" }
    ];
  }
  function grapnel() { // ring at (0,0), hangs down about 100
    return [
      { circle: [0, -4, 9], stroke: "#7D8389", sw: 5 },
      { d: rr(-5, 4, 10, 80, 3), fill: "#A3A8AC" },
      { d: "M0,82 C-22,92 -38,78 -40,54", stroke: "#A3A8AC", sw: 8 },
      { d: "M0,82 C22,92 38,78 40,54", stroke: "#A3A8AC", sw: 8 },
      { d: "M0,84 C-8,98 4,104 14,92", stroke: "#8E9396", sw: 7 }
    ];
  }

  // ------------------------------------------------------------ camera (round 2 grammar)
  // A world wrapper: the point (cx, cy) of the world sits at the frame centre, scaled by s. Extra parallax layers follow
  // the same camera at a fraction f of its move (background 0.3, middle 0.6). Chrome stays outside.
  function camera(parent, o) {
    o = o || {};
    var cam = { s: o.s || 1, cx: o.cx != null ? o.cx : 960, cy: o.cy != null ? o.cy : 540, layers: [] };
    function add(f, p) {
      var g = S("g", null, p || parent);
      cam.layers.push({ g: g, f: f });
      return g;
    }
    cam.layer = add;
    cam.g = null;
    cam.set = function () {
      cam.layers.forEach(function (L) {
        var s = 1 + (cam.s - 1) * L.f, cx = 960 + (cam.cx - 960) * L.f, cy = 540 + (cam.cy - 540) * L.f;
        L.g.setAttribute("transform", "translate(960,540) scale(" + f2(s) + ") translate(" + f2(-cx) + "," + f2(-cy) + ")");
      });
    };
    cam.to = function (tl, t, to, dur, ease) {
      tl.to(cam, Object.assign({ duration: dur, ease: ease || "power3.inOut", onUpdate: cam.set, immediateRender: false }, to), t);
      return cam;
    };
    return cam;
  }

  window.C6 = { camera: camera, S: S, f2: f2, rr: rr, draw: draw, obj: obj, tw: tw, place: place, pop: pop, lift: lift, fade: fade,
    drawOn: drawOn, poly: poly, dashStream: dashStream, COL: COL, reasons: reasons, cutaway: cutaway, shade: shade,
    phoneInHand: phoneInHand, tower: tower, token: token, cableShip: cableShip, grapnel: grapnel };
})();
