// c3 helpers for ep-004 "The Cable", chapter c3 ("The gum"): piece renderer in the kit's cut-paper style,
// transform proxies, fallback reason icons (used only when c1's icons.js / window.CABLE_ICONS is absent), and the
// chapter's own cutouts: wires, water tank, sparks, machete (parang) with a bendable gum handle, steaming bowl,
// parcel, splints, screw press, workshop sign, paper trees with stumps.
(function () {
  var NS = "http://www.w3.org/2000/svg";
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
        a.stroke = hex(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round";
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
  // o: { pivot:[px,py] (drawing coords), x, y (where the pivot sits), s, hidden }
  function obj(parent, o) {
    o = o || {};
    var outer = S("g", null, parent), inner = S("g", null, outer);
    var px = o.pivot ? o.pivot[0] : 0, py = o.pivot ? o.pivot[1] : 0;
    var api = { outer: outer, g: inner, el: outer, x: o.x != null ? o.x : px, y: o.y != null ? o.y : py, s: o.s || 1,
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
  // hand-placed entrance: slide 30-60 px, +-2.5-4 deg, small overshoot (objects built with hidden:true)
  function place(tl, o, t, po) {
    po = po || {};
    var dir = po.from || "bottom", dist = po.dist || 40, rot = po.rot != null ? po.rot : 3;
    var dx = dir === "left" ? -dist : dir === "right" ? dist : 0, dy = dir === "top" ? -dist : dir === "bottom" ? dist : 0;
    tw(tl, o, t, { dx: dx, dy: dy, r: rot }, { dx: 0, dy: 0, r: 0 }, po.dur || 0.55, "back.out(1.2)");
    tw(tl, o, t, { o: 0 }, { o: 1 }, 0.12, "none");
  }
  function pop(tl, o, t, dur) {
    tw(tl, o, t, { ds: 0.3, o: 0 }, { ds: 1, o: 1 }, dur || 0.28, "back.out(1.6)");
  }
  // a plain value tween with a writer
  function val(tl, t, from, to, dur, ease, fn) {
    var p = { v: from };
    tl.fromTo(p, { v: from }, { v: to, duration: dur, ease: ease || "power2.out", immediateRender: false, lazy: false, onUpdate: function () { fn(p.v); } }, t);
  }
  // clip rect reveal: returns a <g> clipped by a rect that grows from x0 (width 0) to w
  var clipN = 0;
  function clipGroup(parent, x, y, w, h) {
    var id = "c3clip" + (clipN++);
    var defs = S("defs", null, parent);
    var cp = S("clipPath", { id: id }, defs);
    var r = S("rect", { x: x, y: y, width: 0, height: h }, cp);
    var g = S("g", { "clip-path": "url(#" + id + ")" }, parent);
    return { g: g, rect: r, reveal: function (tl, t, dur, ease, fromW, toW) {
      val(tl, t, fromW || 0, toW == null ? w : toW, dur, ease || "none", function (v) { r.setAttribute("width", f2(v)); });
    } };
  }

  // ------------------------------------------------------------ palette (the episode's visual code)
  var COL = {
    copper: "#C8743A", copperDark: "#8E4E22", copperHi: "#E29A5E",
    gum: "#8A5A2B", gumDark: "#64401E", gumSheen: "#C18F57",
    hemp: "#4A3524", iron: "#8E9396", ironDark: "#5A6065",
    coat: "#6B655C", coatDark: "#4C4740",
    water: "#6E9DBB", waterDark: "#4F7E9C", glass: "#DCE8EA",
    spark: "#F2C14E", sparkCore: "#FFF1C2",
    wood: "#8A5E3A", woodDark: "#6A4529", steel: "#AEB0AC", steelDark: "#7E807C",
    kraft: "#C9A877", kraftDark: "#A98A5C", string: "#6E4E30",
    leaf: "#3E6E48", leaf2: "#2F5A3C", leaf3: "#4F8058", trunk: "#5A4130", trunkDark: "#3F2D21",
    bowl: "#9C6B4E", bowlDark: "#7A4F38", steam: "#B9C3C8", ink: "#242018", cream: "#EFE9D9"
  };
  // match the shared episode palette (c1 icons.js / c2 cutaway.js) when it is loaded
  var SH = window.CABLE_ICONS && window.CABLE_ICONS.colors;
  if (SH) {
    ["copper", "copperDark", "gum", "gumDark", "gumSheen", "hemp"].forEach(function (k) { if (SH[k]) COL[k] = SH[k]; });
    if (SH.copperLight) COL.copperHi = SH.copperLight;
    if (SH.armour) COL.iron = SH.armour;
  }

  // ------------------------------------------------------------ reason icons (fallback; c1 owns the designs)
  var ICONS = {
    bolt: function () {
      return [{ d: "M10,-46 L-22,6 H-2 L-12,46 L24,-8 H4 Z", fill: COL.copper }, { d: "M10,-46 L-22,6 H-2", stroke: COL.copperHi, sw: 2, flat: true }];
    },
    leaf: function () {
      return [
        { d: "M-30,34 C-40,0 -20,-34 30,-44 C38,-8 20,28 -30,34Z", fill: COL.gum },
        { d: "M-30,34 C-10,10 8,-14 26,-38", stroke: COL.gumSheen, sw: 3, flat: true },
        { d: "M-34,38 L-42,46", stroke: COL.gumDark, sw: 4 },
        { d: "M34,22 C30,30 30,36 34,38 C38,36 38,30 34,22Z", fill: COL.spark }
      ];
    },
    ships: function () {
      return [
        { d: "M-52,6 H-10 L-16,20 H-46Z", fill: "#7A8288" },
        { d: "M52,6 H10 L16,20 H46Z", fill: "#7A8288" },
        { d: "M-30,6 V-20 M30,6 V-20", stroke: "#5A6065", sw: 3 },
        { d: "M-10,10 H10", stroke: COL.ink, sw: 2.5, dash: "3 3", flat: true }
      ];
    },
    bigShip: function () {
      var p = [{ d: "M-54,4 H54 L44,22 H-46Z", fill: "#2E3338" }];
      [-34, -17, 0, 17, 34].forEach(function (x) { p.push({ d: rr(x - 4, -14, 8, 18, 1), fill: "#4A5056" }); });
      return p;
    },
    glass: function () {
      return [
        { d: "M-48,14 Q0,-16 48,14", stroke: COL.glass, sw: 5 },
        { circle: [6, -1, 8], fill: "#4FB3A6" },
        { circle: [6, -1, 3.5], fill: "#DFF5F0", solid: true, flat: true }
      ];
    }
  };
  function reasons() {
    var G = window.CABLE_ICONS;
    if (G && G.reasons) return G.reasons;
    var f = function (k, alts) { if (G) { for (var i = 0; i < alts.length; i++) if (G[alts[i]]) return G[alts[i]]; } return ICONS[k]; };
    return [{ icon: f("bolt", ["bolt", "fault"]), label: "The fault" }, { icon: f("leaf", ["leaf", "gum"]), label: "The gum" },
      { icon: f("ships", ["twoShips", "ships", "ocean"]), label: "The ocean" }, { icon: f("bigShip", ["bigShip", "ship"]), label: "The ship" },
      { icon: f("glass", ["glassThread", "glass", "floor"]), label: "The floor" }];
  }

  // ------------------------------------------------------------ wires (horizontal, axis y = 0)
  // a gum-coated wire from x0 to x1 with bare copper tails of length tail at both ends; cross-section cap at x1
  function gumWire(x0, x1, opts) {
    opts = opts || {};
    var h = opts.h || 34, tail = opts.tail == null ? 40 : opts.tail, P = [];
    if (tail) {
      P.push({ d: rr(x0 - tail, -5, tail + 10, 10, 4), fill: COL.copper });
      P.push({ d: rr(x1 - 10, -5, tail + 10, 10, 4), fill: COL.copper });
    }
    P.push({ d: rr(x0, -h / 2, x1 - x0, h, h / 2), fill: COL.gum });
    P.push({ d: rr(x0 + 10, -h / 2 + 5, x1 - x0 - 20, 6, 3), fill: COL.gumSheen, flat: true, opacity: 0.8 });
    P.push({ d: "M" + (x0 + 14) + "," + (h / 2 - 6) + " H" + (x1 - 14), stroke: COL.gumDark, sw: 3, flat: true, opacity: 0.6 });
    return P;
  }
  // the bare copper core
  function copperWire(x0, x1) {
    return [{ d: rr(x0, -5, x1 - x0, 10, 4), fill: COL.copper }, { d: "M" + (x0 + 4) + ",-2.5 H" + (x1 - 4), stroke: COL.copperHi, sw: 2, flat: true }];
  }
  // an "ordinary" coating (tarred yarn) wrapped in diagonal turns
  function plainWire(x0, x1) {
    var h = 28, P = [
      { d: rr(x0 - 40, -5, 50, 10, 4), fill: COL.copper },
      { d: rr(x1 - 10, -5, 50, 10, 4), fill: COL.copper },
      { d: rr(x0, -h / 2, x1 - x0, h, 8), fill: COL.coat }
    ];
    var d = "";
    for (var x = x0 + 12; x < x1 - 8; x += 16) d += "M" + x + "," + (h / 2 - 2) + " L" + (x + 10) + "," + (-h / 2 + 2) + " ";
    P.push({ d: d, stroke: COL.coatDark, sw: 2.5, flat: true });
    return P;
  }

  // ------------------------------------------------------------ water tank, centre (0,0) = water surface centre
  function tankBack(w, h) {
    return [{ d: rr(-w / 2, -60, w, h + 60, 10), fill: "#C9D6DA" }, { d: rr(-w / 2 + 8, 0, w - 16, h - 8, 6), fill: COL.waterDark }];
  }
  function tankFront(w, h, op) {
    return [
      { d: rr(-w / 2 + 8, 0, w - 16, h - 8, 6), fill: COL.water, opacity: op == null ? 0.55 : op, flat: true },
      { d: "M" + (-w / 2 + 8) + ",0 H" + (w / 2 - 8), stroke: "#A9CBDD", sw: 4, flat: true },
      { d: "M" + (-w / 2 + 30) + ",30 V" + (h - 40), stroke: "#FFFFFF", sw: 5, flat: true, opacity: 0.35 },
      { d: rr(-w / 2 - 10, h - 14, w + 20, 22, 6), fill: "#5E6A70" },
      { d: rr(-w / 2, -60, w, h + 60, 10), stroke: "#5E6A70", sw: 6, flat: true }
    ];
  }
  // a spark: 4-point star
  function sparkPieces(r) {
    var k = r * 0.32;
    return [{ d: "M0," + (-r) + " L" + k + "," + (-k) + " L" + r + ",0 L" + k + "," + k + " L0," + r + " L" + (-k) + "," + k + " L" + (-r) + ",0 L" + (-k) + "," + (-k) + "Z", fill: COL.spark, solid: true, flat: true },
      { circle: [0, 0, r * 0.28], fill: COL.sparkCore, solid: true, flat: true }];
  }

  // ------------------------------------------------------------ machete (parang): pivot (0,0) at the handle/blade join
  var HL = 160;
  function handleD(b) {
    var top = [], bot = [], n = 12;
    for (var i = 0; i <= n; i++) {
      var s = i / n, x = -HL * s * (1 - 0.14 * b * s), y = b * 120 * s * s, hw = 15 - 3 * s + (s > 0.88 ? 4 : 0);
      var ang = Math.atan2(2 * b * 120 * s, HL), nx = Math.sin(ang), ny = Math.cos(ang);
      top.push([x - nx * hw, y - ny * hw]); bot.push([x + nx * hw, y + ny * hw]);
    }
    var pts = top.concat(bot.reverse());
    return pts.map(function (p, i) { return (i ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join("") + "Z";
  }
  function handleSheen(b) {
    var d = "", n = 10;
    for (var i = 1; i < n; i++) {
      var s = i / n, x = -HL * s * (1 - 0.14 * b * s), y = b * 120 * s * s - 7;
      d += (i > 1 ? "L" : "M") + f2(x) + "," + f2(y);
    }
    return d;
  }
  function machete(st, parent) {
    var parts = draw(st, parent, [
      { d: "M4,-13 L44,-17 C150,-24 250,-34 318,-52 C332,-44 334,-22 318,-4 C246,14 130,18 4,13Z", fill: COL.steel },
      { d: "M44,-17 C150,-24 250,-34 318,-52", stroke: COL.steelDark, sw: 4, flat: true },
      { d: "M60,8 C150,6 240,-2 310,-12", stroke: "#D3D5D0", sw: 3, flat: true, opacity: 0.8 },
      { d: rr(-8, -18, 18, 36, 3), fill: "#4F4436" }
    ]);
    var h = S("path", { d: handleD(0), fill: Kit.paperFill(st.svg, COL.gumDark), filter: Kit.filter(st.svg, "piece") }, parent);
    var sh = S("path", { d: handleSheen(0), fill: "none", stroke: COL.gumSheen, "stroke-width": 4, "stroke-linecap": "round", opacity: 0.85 }, parent);
    parent.insertBefore(h, parent.firstChild); parent.insertBefore(sh, h.nextSibling);
    return { parts: parts, bend: function (b) { h.setAttribute("d", handleD(b)); sh.setAttribute("d", handleSheen(b)); } };
  }
  // bowl: centre (0,0) = rim centre
  function bowlBack() {
    return [{ ellipse: [0, 0, 180, 32], fill: COL.bowlDark }, { ellipse: [0, 6, 164, 24], fill: COL.water }];
  }
  function bowlFront() {
    return [
      { d: "M-180,0 C-170,120 -96,150 0,150 C96,150 170,120 180,0 C150,26 70,34 0,34 C-70,34 -150,26 -180,0Z", fill: COL.bowl },
      { d: "M-150,60 C-110,110 -50,120 0,122", stroke: "#B9876A", sw: 5, flat: true, opacity: 0.7 },
      { d: rr(-80, 146, 160, 18, 6), fill: COL.bowlDark }
    ];
  }

  // ------------------------------------------------------------ parcel (front view), centre (0,0), w x h
  function parcelBody(w, h) {
    return [
      { d: rr(-w / 2, -h / 2, w, h, 6), fill: COL.kraft },
      { d: "M0," + (-h / 2) + " V" + (h / 2) + " M" + (-w / 2) + ",0 H" + (w / 2), stroke: COL.string, sw: Math.max(2, w / 60), flat: true },
      { d: "M" + (-w / 2 + 6) + "," + (h / 2 - 8) + " H" + (w / 2 - 6), stroke: COL.kraftDark, sw: Math.max(1.5, w / 120), flat: true }
    ];
  }
  function parcelLid(w) {
    return [{ d: rr(-w / 2 - 10, -22, w + 20, 30, 5), fill: COL.kraftDark }, { d: "M0,-22 V8", stroke: COL.string, sw: 5, flat: true }];
  }
  function splint(h) {
    return [{ d: rr(-14, -h, 28, h, 12), fill: COL.gum }, { d: "M-5," + (-h + 14) + " V-12", stroke: COL.gumSheen, sw: 4, flat: true }];
  }
  function mouldedHandle() {
    return [
      { d: "M-16,0 C-20,-40 -12,-90 -14,-130 C-14,-146 14,-146 14,-130 C12,-90 20,-40 16,0Z", fill: COL.gumDark },
      { d: "M-6,-20 C-8,-60 -4,-100 -5,-126", stroke: COL.gumSheen, sw: 4, flat: true },
      { d: "M-18,-40 H18 M-17,-70 H17 M-17,-100 H17", stroke: "#4A2E14", sw: 2.5, flat: true, opacity: 0.7 }
    ];
  }

  // ------------------------------------------------------------ screw press, origin (0,0) = die centre (the wire axis)
  function pressFrame() {
    var thread = "";
    for (var y = -330; y < -110; y += 18) thread += "M-14," + y + " L14," + (y + 10) + " ";
    return [
      { d: rr(-190, 22, 380, 70, 6), fill: COL.wood },
      { d: rr(-160, -380, 30, 410, 4), fill: COL.ironDark },
      { d: rr(130, -380, 30, 410, 4), fill: COL.ironDark },
      { d: rr(-190, -410, 380, 46, 6), fill: COL.woodDark },
      { d: rr(-14, -360, 28, 260, 3), fill: COL.iron },
      { d: thread, stroke: COL.ironDark, sw: 3, flat: true }
    ];
  }
  function pressDie() {
    return [
      { d: rr(-66, -44, 132, 66, 6), fill: COL.ironDark },
      { circle: [0, 0, 22], fill: "#2E3236", solid: true, flat: true },
      { circle: [0, 0, 17], fill: COL.gum, flat: true }
    ];
  }
  function pressPlaten() { return [{ d: rr(-90, -30, 180, 30, 4), fill: COL.iron }]; }
  function gumBlock(w, h) {
    return [{ d: rr(-w / 2, -h, w, h, 8), fill: COL.gum }, { d: rr(-w / 2 + 10, -h + 6, w - 20, 6, 3), fill: COL.gumSheen, flat: true, opacity: 0.85 }];
  }
  function pressBar() {
    return [{ d: rr(-150, -8, 300, 16, 8), fill: COL.woodDark }, { circle: [-150, 0, 14], fill: COL.ironDark }, { circle: [150, 0, 14], fill: COL.ironDark }];
  }

  // ------------------------------------------------------------ workshop sign, origin = centre of the board
  function shopSign(text) {
    return [
      { d: "M-260,-150 H260", stroke: COL.ironDark, sw: 8 },
      { d: "M-190,-150 L-190,-66 M190,-150 L190,-66", stroke: COL.ironDark, sw: 3, dash: "6 5" },
      { d: rr(-330, -66, 660, 132, 10), fill: COL.wood },
      { d: rr(-312, -50, 624, 100, 6), fill: "#E9DFC6" },
      { text: text, y: 15, size: 44, weight: 700, tracking: "0.06em", fill: COL.woodDark }
    ];
  }
  function modernLabel(text) {
    return [
      { d: rr(-210, -60, 420, 120, 4), fill: "#F7F5F0" },
      { text: text, y: 21, size: 60, weight: 600, font: "IBM Plex Mono", tracking: "0.16em", fill: COL.ink }
    ];
  }

  // ------------------------------------------------------------ paper trees: base at (0,0); split at cut height
  var CUT = 46;
  function stump() {
    return [
      { d: "M-26,0 C-24,-16 -22,-34 -20," + (-CUT) + " H20 C22,-34 24,-16 26,0Z", fill: COL.trunk },
      { ellipse: [0, -CUT, 20, 6], fill: "#C9A877" },
      { d: "M-40,0 C-30,-6 30,-6 40,0Z", fill: COL.trunkDark }
    ];
  }
  function treeTop(h, seed) {
    var r = Kit.rng(seed), cw = 120 + r() * 50, ch = 180 + r() * 60, top = -h;
    var crown = function (cx, cy, w, hh) {
      return "M" + f2(cx - w) + "," + f2(cy) + " C" + f2(cx - w * 1.05) + "," + f2(cy - hh * 0.7) + " " + f2(cx - w * 0.4) + "," + f2(cy - hh * 1.05) + " " + f2(cx) + "," + f2(cy - hh) +
        " C" + f2(cx + w * 0.45) + "," + f2(cy - hh * 1.05) + " " + f2(cx + w * 1.05) + "," + f2(cy - hh * 0.65) + " " + f2(cx + w) + "," + f2(cy) + " C" + f2(cx + w * 0.5) + "," + f2(cy + hh * 0.22) + " " + f2(cx - w * 0.5) + "," + f2(cy + hh * 0.22) + " " + f2(cx - w) + "," + f2(cy) + "Z";
    };
    return [
      { d: "M-20," + (-CUT) + " C-18," + f2(-h * 0.5) + " -14," + f2(-h * 0.8) + " -10," + f2(top + ch * 0.4) + " H10 C14," + f2(-h * 0.8) + " 18," + f2(-h * 0.5) + " 20," + (-CUT) + "Z", fill: COL.trunk },
      { d: "M-6," + (-CUT - 20) + " C-5," + f2(-h * 0.5) + " -4," + f2(-h * 0.75) + " -3," + f2(top + ch * 0.5), stroke: COL.trunkDark, sw: 3, flat: true, opacity: 0.6 },
      { d: crown(0, top + ch * 0.45, cw, ch * 0.75), fill: COL.leaf2 },
      { d: crown(-cw * 0.35, top + ch * 0.62, cw * 0.62, ch * 0.5), fill: COL.leaf },
      { d: crown(cw * 0.38, top + ch * 0.58, cw * 0.55, ch * 0.48), fill: COL.leaf3 }
    ];
  }

  // ------------------------------------------------------------ camera (round 2)
  // Moves the scene's world layers (never the chrome) so that world point (cx, cy) sits at the frame centre at scale s.
  // Segments are built in time order; each starts from where the last one ended (consistent chain = seek-safe).
  function camera(tl, els, init) {
    var st0 = Object.assign({ s: 1, cx: 960, cy: 540 }, init || {});
    var cur = { s: st0.s, cx: st0.cx, cy: st0.cy };
    function apply(s, cx, cy) {
      var tr = "translate(" + f2(960 - s * cx) + "px," + f2(540 - s * cy) + "px) scale(" + s.toFixed(4) + ")";
      els.forEach(function (e) { e.style.transformOrigin = "0 0"; e.style.transform = tr; });
    }
    apply(cur.s, cur.cx, cur.cy);
    var api = {
      state: function () { return { s: cur.s, cx: cur.cx, cy: cur.cy }; },
      // move to {s, cx, cy}; scale interpolates in log space
      to: function (t, to, dur, ease) {
        var a = { s: cur.s, cx: cur.cx, cy: cur.cy }, b = Object.assign({}, a, to);
        var la = Math.log(a.s), lb = Math.log(b.s);
        val(tl, t, 0, 1, dur, ease || "power3.inOut", function (v) {
          apply(Math.exp(la + (lb - la) * v), a.cx + (b.cx - a.cx) * v, a.cy + (b.cy - a.cy) * v);
        });
        cur = b; return api;
      },
      // follow a moving point: fn(v) -> {s?, cx, cy}; v runs 0..1 over dur with ease. Ends at fn(1).
      track: function (t, dur, ease, fn) {
        val(tl, t, 0, 1, dur, ease || "none", function (v) { var q = fn(v); apply(q.s || cur.s, q.cx, q.cy); });
        var e = fn(1); cur = { s: e.s || cur.s, cx: e.cx, cy: e.cy }; return api;
      }
    };
    return api;
  }

  window.C3 = { camera: camera, S: S, f2: f2, rr: rr, draw: draw, obj: obj, tw: tw, place: place, pop: pop, val: val, clipGroup: clipGroup, COL: COL,
    reasons: reasons, gumWire: gumWire, copperWire: copperWire, plainWire: plainWire, tankBack: tankBack, tankFront: tankFront,
    sparkPieces: sparkPieces, machete: machete, bowlBack: bowlBack, bowlFront: bowlFront, parcelBody: parcelBody, parcelLid: parcelLid,
    splint: splint, mouldedHandle: mouldedHandle, pressFrame: pressFrame, pressDie: pressDie, pressPlaten: pressPlaten, gumBlock: gumBlock,
    pressBar: pressBar, shopSign: shopSign, modernLabel: modernLabel, stump: stump, treeTop: treeTop, CUT: CUT };
})();
