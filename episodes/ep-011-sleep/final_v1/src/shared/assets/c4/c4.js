// c4 helpers for ep-004 "The Cable", chapter c4 ("The ocean"): piece renderer in the kit's cut-paper style,
// transform proxies, and this chapter's own cutouts: 1858 warships (side view), cable coils, small crew figures,
// a ledger, a paper ream stack, the 1861 Union and Confederate flags, storm waves.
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
  var COL = (window.CABLE_ICONS && CABLE_ICONS.colors) || {};
  var C = {
    copper: COL.copper || "#C8743A", copperDark: COL.copperDark || "#8E4A22", copperLight: COL.copperLight || "#E39A5C",
    gum: COL.gum || "#A8742E", gumSheen: COL.gumSheen || "#D9A95A", hemp: COL.hemp || "#5A3E26",
    armour: COL.armour || "#8B9196", armourDark: COL.armourDark || "#5E656B",
    hull: "#2C3136", hullHi: "#3E454B", band: "#E6DDC6", mast: "#6B4E33", sail: "#E9E1CC", funnel: "#3A3F44",
    cream: "#F4F0E6", ink: "#242018", dead: "#3B4249",
    red: "#B22234", white: "#F4F0E6", blue: "#3C3B6E"
  };

  // pieces: {d|circle|ellipse|rect|text, fill, solid, stroke, sw, dash, flat, opacity, transform, group, name}
  function draw(st, parent, pieces) {
    var parts = {};
    pieces.forEach(function (p) {
      if (p.group) {
        var gg = S("g", { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(st.svg, "piece") }, parent);
        Object.assign(parts, draw(st, gg, p.group.map(function (q) { return Object.assign({ flat: true }, q); })));
        if (p.name) parts[p.name] = gg;
        return;
      }
      // stroke-only pieces skip the filter: a straight line has a zero-width box and a bbox-relative filter erases it
      var a = { transform: p.transform, opacity: p.opacity, filter: (p.flat || (p.stroke && !p.fill)) ? null : Kit.filter(st.svg, "piece") };
      a.fill = p.fill ? (p.solid ? hex(p.fill) : Kit.paperFill(st.svg, hex(p.fill))) : "none";
      if (p.stroke) {
        a.stroke = hex(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round";
        if (p.dash) a["stroke-dasharray"] = p.dash;
      }
      var e;
      if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; e = S("circle", a, parent); }
      else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; e = S("ellipse", a, parent); }
      else if (p.rect) { a.x = p.rect[0]; a.y = p.rect[1]; a.width = p.rect[2]; a.height = p.rect[3]; if (p.rx) a.rx = p.rx; e = S("rect", a, parent); }
      else if (p.text != null) {
        a.x = p.x || 0; a.y = p.y || 0; a["text-anchor"] = p.anchor || "middle";
        a["font-family"] = p.font || "IBM Plex Mono"; a["font-size"] = p.size || 22; a["font-weight"] = p.weight || 600;
        a["letter-spacing"] = p.tracking || "0.12em";
        a.fill = hex(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
      }
      else { a.d = p.d; e = S("path", a, parent); }
      if (p.name) parts[p.name] = e;
    });
    return parts;
  }

  // ------------------------------------------------------------ transform proxies
  // p: dx, dy, r, ds, sx (mirror/turn), o; plus exit channels ey, er, eo (so a lift never fights a move)
  function obj(parent, o) {
    o = o || {};
    var outer = S("g", null, parent), inner = S("g", null, outer);
    var api = { outer: outer, g: inner, x: o.x || 0, y: o.y || 0, s: o.s || 1,
      p: { dx: 0, dy: 0, r: 0, ds: 1, sx: o.sx != null ? o.sx : 1, sy: 1, o: o.hidden ? 0 : 1, ey: 0, er: 0, eo: 1 } };
    api.set = function () {
      var p = api.p, s = api.s * p.ds;
      outer.setAttribute("transform", "translate(" + f2(api.x + p.dx) + "," + f2(api.y + p.dy + p.ey) + ") rotate(" + f2(p.r + p.er) + ") scale(" + f2(s * p.sx) + "," + f2(s * p.sy) + ")");
      outer.setAttribute("opacity", f2(Math.max(0, Math.min(1, p.o * p.eo))));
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
    tw(tl, o, t, { o: 0 }, { o: 1 }, 0.14, "none");
  }
  function pop(tl, o, t, dur) { tw(tl, o, t, { ds: 0.3, o: 0 }, { ds: 1, o: 1 }, dur || 0.28, "back.out(1.6)"); }
  var liftN = 0;
  function lift(tl, o, t) {
    var rot = (liftN++ % 2 ? 1 : -1) * 3;
    tw(tl, o, t, { ey: 0, er: 0, eo: 1 }, { ey: -26, er: rot, eo: 0 }, 0.5, "power2.in");
  }

  // ------------------------------------------------------------ cutouts
  // a small coil of cable seen from the side (a stack of turns), centred on its base at 0,0
  function coil(r, turns) {
    turns = turns || 4;
    var ry = r * 0.32, h = turns * 7, out = [];
    out.push({ d: "M" + (-r) + ",0 V" + (-h) + " A" + r + "," + ry + " 0 0 1 " + r + "," + (-h) + " V0 A" + r + "," + ry + " 0 0 1 " + (-r) + ",0Z", fill: C.copperDark });
    for (var i = 0; i < turns; i++) {
      var y = -i * 7;
      out.push({ d: "M" + (-r) + "," + f2(y) + " A" + r + "," + ry + " 0 0 0 " + r + "," + f2(y), stroke: C.copper, sw: 5, flat: true });
    }
    out.push({ ellipse: [0, -h, r, ry], fill: C.copper, flat: true });
    out.push({ ellipse: [0, -h, r * 0.55, ry * 0.55], fill: C.copperDark, flat: true });
    out.push({ d: "M" + f2(-r * 0.8) + "," + f2(-h - ry * 0.35) + " A" + f2(r * 0.8) + "," + f2(ry * 0.7) + " 0 0 1 " + f2(r * 0.6) + "," + f2(-h - ry * 0.5), stroke: C.copperLight, sw: 2.5, flat: true });
    return out;
  }

  // ensigns, drawn flying to the LEFT of the staff top at 0,0 (the stern ensign streams aft)
  function ensign(kind, w) {
    var h = w * 0.55, x0 = -w, o = [];
    if (kind === "gb") {
      o.push({ d: "M" + x0 + ",0 H0 V" + h + " H" + x0 + "Z", fill: "#24356E" });
      o.push({ d: "M" + x0 + ",0 L0," + h + " M0,0 L" + x0 + "," + h, stroke: C.white, sw: w * 0.12, flat: true });
      o.push({ d: "M" + x0 + ",0 L0," + h + " M0,0 L" + x0 + "," + h, stroke: "#C8302C", sw: w * 0.04, flat: true });
      o.push({ d: "M" + (x0 / 2) + ",0 V" + h + " M" + x0 + "," + (h / 2) + " H0", stroke: C.white, sw: w * 0.2, flat: true });
      o.push({ d: "M" + (x0 / 2) + ",0 V" + h + " M" + x0 + "," + (h / 2) + " H0", stroke: "#C8302C", sw: w * 0.11, flat: true });
    } else {
      o.push({ d: "M" + x0 + ",0 H0 V" + h + " H" + x0 + "Z", fill: C.white });
      for (var i = 0; i < 7; i += 2) o.push({ d: "M" + x0 + "," + f2(i * h / 7) + " H0 V" + f2((i + 1) * h / 7) + " H" + x0 + "Z", fill: C.red, solid: true, flat: true });
      // canton at the hoist (by the staff, on the right here)
      o.push({ d: "M" + f2(-w * 0.42) + ",0 H0 V" + f2(h * 4 / 7) + " H" + f2(-w * 0.42) + "Z", fill: C.blue, flat: true });
    }
    return o;
  }

  // an 1858 steam warship, side view facing RIGHT, waterline at y=0, about 260 units long.
  // opts.flag: "gb" | "us"; opts.coil: true draws a cable coil amidships (parts.coil)
  function warship(opts) {
    opts = opts || {};
    var p = [];
    // masts and yards first (behind the hull)
    [[-74, -158], [-6, -172], [70, -146]].forEach(function (m, i) {
      p.push({ d: "M" + m[0] + ",-28 V" + m[1], stroke: C.mast, sw: 5 });
      var yw = [60, 66, 54][i];
      p.push({ d: "M" + (m[0] - yw / 2) + "," + (m[1] + 26) + " H" + (m[0] + yw / 2), stroke: C.mast, sw: 3.5, flat: true });
      p.push({ d: "M" + (m[0] - yw / 2 + 2) + "," + (m[1] + 26) + " Q" + m[0] + "," + (m[1] + 40) + " " + (m[0] + yw / 2 - 2) + "," + (m[1] + 26) + "Z", fill: C.sail });
      p.push({ d: "M" + (m[0] - yw / 2 - 6) + "," + (m[1] + 66) + " H" + (m[0] + yw / 2 + 6), stroke: C.mast, sw: 3.5, flat: true });
      p.push({ d: "M" + (m[0] - yw / 2 - 4) + "," + (m[1] + 66) + " Q" + m[0] + "," + (m[1] + 82) + " " + (m[0] + yw / 2 + 4) + "," + (m[1] + 66) + "Z", fill: C.sail });
    });
    // rigging: bowsprit stay and a stern stay
    p.push({ d: "M70,-146 L150,-38 M-74,-158 L-128,-30", stroke: "#4A3A2A", sw: 1.6, flat: true, opacity: 0.8 });
    p.push({ d: "M126,-34 L156,-46", stroke: C.mast, sw: 4, flat: true });
    // funnel
    p.push({ d: "M-44,-28 V-92 H-24 V-28Z", fill: C.funnel });
    p.push({ d: "M-44,-92 H-24 V-84 H-44Z", fill: "#1F2327", flat: true });
    // ensign at the stern
    p.push({ d: "M-122,-30 L-128,-92", stroke: C.mast, sw: 3 });
    p.push({ group: ensign(opts.flag || "gb", 40), transform: "translate(-128,-92) rotate(-6)", name: "flag" });
    // hull
    p.push({ d: "M-126,-34 L118,-34 Q134,-36 140,-44 L132,-8 Q126,8 108,10 L-104,10 Q-122,6 -128,-12Z", fill: C.hull, name: "hull" });
    p.push({ d: "M-124,-26 L130,-26 L129,-18 L-123,-18Z", fill: C.band, flat: true });
    var ports = [];
    for (var x = -104; x <= 110; x += 18) ports.push("M" + x + ",-25 h8 v6 h-8Z");
    p.push({ d: ports.join(" "), fill: C.hull, solid: true, flat: true });
    p.push({ d: "M-126,-34 L118,-34 Q134,-36 140,-44", stroke: C.hullHi, sw: 3, flat: true });
    if (opts.coil) p.push({ group: coil(30, 3), transform: "translate(22,-32)", name: "coil" });
    return p;
  }

  // a small faceless crew figure (pivot at the feet, 0,0), about 70 units tall
  function crew(col) {
    col = col || "#E6DDC6";
    return [
      { d: "M-6,0 L-4,-26 H4 L6,0 H2 L0,-14 L-2,0Z", fill: "#56606A" },
      { d: "M-11,-24 Q-12,-48 0,-50 Q12,-48 11,-24Z", fill: col },
      { circle: [0, -58, 8], fill: col },
      { d: "M-9,-62 Q0,-72 9,-62Z", fill: "#3A4652", flat: true }
    ];
  }

  // paper reams (a stack of sheets with a band), centred on its base
  function reams() {
    var o = [];
    for (var i = 0; i < 5; i++) {
      var y = -i * 26, dx = [0, 6, -4, 5, -2][i];
      o.push({ d: "M" + (-120 + dx) + "," + y + " H" + (120 + dx) + " V" + (y - 24) + " H" + (-120 + dx) + "Z", fill: i % 2 ? "#F1EBDD" : "#ECE4D2" });
      o.push({ d: "M" + (-118 + dx) + "," + (y - 8) + " H" + (118 + dx) + " M" + (-118 + dx) + "," + (y - 15) + " H" + (118 + dx), stroke: "#D6CCB4", sw: 1.4, flat: true });
      o.push({ d: "M" + (-24 + dx) + "," + y + " H" + (24 + dx) + " V" + (y - 24) + " H" + (-24 + dx) + "Z", fill: "#9B5A3A", flat: true });
    }
    return o;
  }

  // ledger halves (spine at x=0): left page, right page (folds), and the cover that closes over the left
  function ledgerLeft() {
    var o = [{ d: "M0,-150 H-196 V150 H0Z", fill: "#F3EEDF" }];
    for (var i = 0; i < 9; i++) o.push({ d: "M-176," + (-112 + i * 28) + " H-20", stroke: "#B9AE96", sw: 1.6, flat: true });
    o.push({ d: "M-58,-130 V136", stroke: "#C03F27", sw: 1.6, flat: true, opacity: 0.7 });
    return o;
  }
  function ledgerRight() {
    var o = [{ d: "M0,-150 H196 V150 H0Z", fill: "#F1EBDB" }];
    for (var i = 0; i < 9; i++) o.push({ d: "M20," + (-112 + i * 28) + " H176", stroke: "#B9AE96", sw: 1.6, flat: true });
    o.push({ d: "M138,-130 V136", stroke: "#C03F27", sw: 1.6, flat: true, opacity: 0.7 });
    // tally marks in the columns
    for (var j = 0; j < 7; j++) o.push({ d: "M150," + (-102 + j * 28) + " h" + (14 + (j * 7) % 12), stroke: "#4A4234", sw: 2.4, flat: true });
    return o;
  }
  function ledgerCover() {
    return [
      { d: "M0,-158 H-206 V158 H0Z", fill: "#6E3B22" },
      { d: "M-26,-158 H0 V158 H-26Z", fill: "#4E2916", flat: true },
      { d: "M-168,-40 H-62 V20 H-168Z", fill: "#E6D5AE", flat: true },
      { d: "M-156,-22 H-74 M-156,-4 H-92", stroke: "#8A6A44", sw: 2.4, flat: true }
    ];
  }
  function ledgerBack() { return [{ d: "M-206,-158 H206 V158 H-206Z", fill: "#6E3B22" }, { d: "M-10,-158 H10 V158 H-10Z", fill: "#4E2916", flat: true }]; }

  // 1861 flags, hoist top at 0,0, pole down the hoist; dir = 1 flies right, -1 flies left (mirrored)
  function unionFlag(w) {
    var h = w * 0.53, o = [], cw = w * 0.4, ch = h * 7 / 13;
    o.push({ d: "M0,-8 V" + f2(h * 2.4), stroke: "#B8925E", sw: 6 });
    o.push({ circle: [0, -10, 6], fill: "#C9A24A" });
    var cloth = [{ d: "M0,0 H" + w + " V" + f2(h) + " H0Z", fill: C.white }];
    for (var i = 0; i < 13; i += 2) cloth.push({ d: "M0," + f2(i * h / 13) + " H" + w + " V" + f2((i + 1) * h / 13) + " H0Z", fill: C.red, solid: true });
    cloth.push({ d: "M0,0 H" + f2(cw) + " V" + f2(ch) + " H0Z", fill: C.blue, solid: true });
    for (var r = 0; r < 5; r++) for (var c = 0; c < 7; c++) cloth.push({ circle: [f2(cw * (c + 0.75) / 7.5), f2(ch * (r + 0.7) / 5.4), f2(w * 0.009)], fill: C.white, solid: true });
    o.push({ group: cloth, name: "cloth" });
    return o;
  }
  function confedFlag(w) {
    var h = w * 0.55, o = [], cw = w * 0.36, ch = h * 2 / 3;
    o.push({ d: "M0,-8 V" + f2(h * 2.4), stroke: "#B8925E", sw: 6 });
    o.push({ circle: [0, -10, 6], fill: "#C9A24A" });
    var cloth = [
      { d: "M0,0 H" + w + " V" + f2(h / 3) + " H0Z", fill: C.red, solid: true },
      { d: "M0," + f2(h / 3) + " H" + w + " V" + f2(2 * h / 3) + " H0Z", fill: C.white, solid: true },
      { d: "M0," + f2(2 * h / 3) + " H" + w + " V" + f2(h) + " H0Z", fill: C.red, solid: true },
      { d: "M0,0 H" + f2(cw) + " V" + f2(ch) + " H0Z", fill: "#2A3A7A", solid: true }
    ];
    for (var i = 0; i < 7; i++) {
      var a = -Math.PI / 2 + i * 2 * Math.PI / 7;
      cloth.push({ circle: [f2(cw / 2 + Math.cos(a) * ch * 0.3), f2(ch / 2 + Math.sin(a) * ch * 0.3), f2(w * 0.017)], fill: C.white, solid: true });
    }
    o.push({ group: cloth, name: "cloth" });
    return o;
  }

  // a filled wave band: crest line at y0, filled to y1, from x=-period to width+2*period
  function wavePath(y0, y1, amp, period, width, seed) {
    var pts = [], r = Kit.rng(seed || "w"), n = Math.ceil((width + 3 * period) / period);
    var d = "M" + (-period) + "," + y1 + " L" + (-period) + "," + y0;
    for (var i = 0; i < n; i++) {
      var x = -period + i * period, a = amp;
      // pointed crest and rounded trough (cut paper)
      d += " Q" + f2(x + period * 0.25) + "," + f2(y0 + a) + " " + f2(x + period * 0.5) + "," + f2(y0 + a * 0.9);
      d += " Q" + f2(x + period * 0.8) + "," + f2(y0 + a * 0.6) + " " + f2(x + period) + "," + f2(y0 - a);
    }
    d += " L" + f2(-period + n * period) + "," + y1 + "Z";
    return d;
  }

  // ------------------------------------------------------------ camera (round 2)
  // One proxy { s, cx, cy }: the world point (cx, cy) sits at the frame centre at zoom s. Applied as a CSS transform
  // to the scene's world layers (never the chrome). bounds = [x0, y0, x1, y1] keeps the view inside the world.
  // cam.to(tl, t, {s, cx, cy}, dur, ease) chains from the previous target; build moves in time order.
  function camera(tl, els, start, opts) {
    opts = opts || {};
    var b = opts.bounds || [0, 0, 1920, 1080], hooks = [];
    var p = { s: start.s || 1, cx: start.cx != null ? start.cx : 960, cy: start.cy != null ? start.cy : 540 };
    var last = { s: p.s, cx: p.cx, cy: p.cy };
    els.forEach(function (e) { e.style.transformOrigin = "0 0"; });
    function clampC(s, cx, cy) {
      var hw = 960 / s, hh = 540 / s;
      return [Math.max(b[0] + hw, Math.min(b[2] - hw, cx)), Math.max(b[1] + hh, Math.min(b[3] - hh, cy))];
    }
    var api = { p: p, hooks: hooks };
    api.view = function () { var c = clampC(p.s, p.cx, p.cy); return { s: p.s, cx: c[0], cy: c[1] }; };
    api.set = function () {
      var v = api.view(), tx = 960 - v.cx * v.s, ty = 540 - v.cy * v.s;
      var tr = "translate(" + f2(tx) + "px," + f2(ty) + "px) scale(" + (Math.round(v.s * 10000) / 10000) + ")";
      els.forEach(function (e) { e.style.transform = tr; });
      hooks.forEach(function (h) { h(v); });
    };
    api.to = function (tl2, t, tgt, dur, ease) {
      var to = { s: tgt.s != null ? tgt.s : last.s, cx: tgt.cx != null ? tgt.cx : last.cx, cy: tgt.cy != null ? tgt.cy : last.cy };
      (tl2 || tl).fromTo(p, Object.assign({}, last), Object.assign({ duration: dur, ease: ease || "power3.inOut", immediateRender: false, onUpdate: api.set }, to), t);
      last = to;
      return api;
    };
    api.set();
    return api;
  }
  // directional paper wipe: reveal el from one side with a clip-path (dir "left" = new sheet slides in from the right)
  function wipe(tl, el, t, dur, dir) {
    var from = dir === "down" ? "inset(0% 0% 100% 0%)" : dir === "up" ? "inset(100% 0% 0% 0%)" : dir === "right" ? "inset(0% 100% 0% 0%)" : "inset(0% 0% 0% 100%)";
    tl.fromTo(el, { clipPath: from }, { clipPath: "inset(0% 0% 0% 0%)", duration: dur || 0.6, ease: "power3.inOut", immediateRender: true }, t);
  }

  window.C4 = { camera: camera, wipe: wipe, S: S, f2: f2, hex: hex, C: C, draw: draw, obj: obj, tw: tw, place: place, pop: pop, lift: lift,
    coil: coil, warship: warship, crew: crew, reams: reams, ledgerLeft: ledgerLeft, ledgerRight: ledgerRight,
    ledgerCover: ledgerCover, ledgerBack: ledgerBack, unionFlag: unionFlag, confedFlag: confedFlag, wavePath: wavePath,
    reasons: function () { return window.CABLE_ICONS ? CABLE_ICONS.reasons : null; } };
})();
