/* Story of Everything ep-004 "The Cable": c1's reusable drawings for the signal journey (c6 reuses them for 6b).
 *
 * window.SIG = {
 *   S, f2, rr, hex, draw(st, parent, pieces), obj(parent, o), tw(tl, o, t, from, to, dur, ease), place, pop,
 *   catmull(pts, n), polyLen(pts), wavePts(pts, amp, wavelength), toD(pts),
 *   // drawings (piece lists, drawn at the origin; pass to draw()):
 *   phone(), hand(), tower(h), satellite(), soundArcs(), groundSection(w, h), cableCloseup(w, top, h), hair(len),
 *   station(), coastMap(w, h), depthProfile(cablePts), crossSection(r), hose(r), clock(r),
 *   // live pieces:
 *   lightLine(st, parent, pts, opts) -> { g, len, reveal(tl, t, dur, ease), flow(tl, t, dur, speed), out }
 *   token(parent, ch, size) -> <g> (cream paper chip with a teal mono 1/0)
 *   tokenStream(st, parent, opts) -> { g, update(t) } (1/0 tokens that snap into light dashes in a glass thread)
 *   rateChip(st, parent, rows, opts) -> { g, in(tl, t), row(tl, t, i), out } ("ONE MESSAGE ACROSS THE ATLANTIC")
 *   colors
 * }
 * Load after kit.js and icons.js. Colours come from CABLE_ICONS.colors so the episode palette stays one.
 */
(function () {
  var NS = "http://www.w3.org/2000/svg";
  var COL = (window.CABLE_ICONS && CABLE_ICONS.colors) || {};
  var MONO = "IBM Plex Mono";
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
  function draw(st, parent, pieces) {
    var parts = {};
    pieces.forEach(function (p) {
      if (p.group) {
        var gg = S("g", { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(st.svg, "piece") }, parent);
        Object.assign(parts, draw(st, gg, p.group.map(function (q) { return Object.assign({ flat: true }, q); })));
        if (p.name) parts[p.name] = gg;
        return;
      }
      // stroke-only pieces skip the rough-edge filter (a straight stroke has a zero-width box and the filter erases it)
      var a = { transform: p.transform, opacity: p.opacity, filter: (p.flat || (p.stroke && !p.fill)) ? null : Kit.filter(st.svg, p.filter || "piece") };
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
        a["font-family"] = p.font || "Newsreader"; a["font-size"] = p.size || 30; a["font-weight"] = p.weight || 600;
        if (p.tracking) a["letter-spacing"] = p.tracking;
        a.fill = hex(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
      }
      else { a.d = p.d; if (p.evenodd) a["fill-rule"] = "evenodd"; e = S("path", a, parent); }
      if (p.name) parts[p.name] = e;
    });
    return parts;
  }
  // transform proxy: { outer, g, x, y, s, p:{dx,dy,r,ds,sy,o}, set() }
  function obj(parent, o) {
    o = o || {};
    var outer = S("g", null, parent), inner = S("g", null, outer);
    var px = o.pivot ? o.pivot[0] : 0, py = o.pivot ? o.pivot[1] : 0;
    var api = { outer: outer, g: inner, x: o.x != null ? o.x : px, y: o.y != null ? o.y : py, s: o.s || 1,
      p: { dx: 0, dy: 0, r: 0, ds: 1, sy: 1, o: o.hidden ? 0 : 1 } };
    api.set = function () {
      var p = api.p, s = api.s * p.ds;
      outer.setAttribute("transform", "translate(" + f2(api.x + p.dx) + "," + f2(api.y + p.dy) + ") rotate(" + f2(p.r) + ") scale(" + f2(s) + "," + f2(s * p.sy) + ") translate(" + (-px) + "," + (-py) + ")");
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

  // ------------------------------------------------------------ geometry
  function catmull(pts, n) {
    if (pts.length < 3) return pts.slice();
    var out = [];
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      for (var k = 0; k < n; k++) {
        var t = k / n, t2 = t * t, t3 = t2 * t;
        out.push([0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
          0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
      }
    }
    out.push(pts[pts.length - 1]);
    return out;
  }
  function polyLen(pts) { var L = 0; for (var i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); return L; }
  function toD(pts) { return pts.map(function (p, i) { return (i ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join(""); }
  // a sine wiggle along a polyline (the "dotted wave" of the imagined path)
  function wavePts(pts, amp, wl) {
    var out = [], acc = 0;
    for (var i = 0; i < pts.length - 1; i++) {
      var a = pts[i], b = pts[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(2, Math.ceil(L / 6));
      var nx = -(b[1] - a[1]) / L, ny = (b[0] - a[0]) / L;
      for (var k = 0; k < n; k++) {
        var u = k / n, s = acc + u * L, w = Math.sin(s / wl * Math.PI * 2) * amp;
        out.push([a[0] + (b[0] - a[0]) * u + nx * w, a[1] + (b[1] - a[1]) * u + ny * w]);
      }
      acc += L;
    }
    out.push(pts[pts.length - 1]);
    return out;
  }

  // ------------------------------------------------------------ drawings (origin-centred piece lists)
  var SKIN = "#D9A27A", SKIN_D = "#B9825C", SLEEVE = "#4A6A86", STEEL = COL.armour || "#8B9196", STEEL_D = COL.armourDark || "#5E656B";
  function phone() {
    return [
      { d: rr(-38, -70, 76, 140, 13), fill: "#2A2F35" },
      { d: rr(-31, -59, 62, 112, 6), fill: "#5E8E96", flat: true, name: "screen" },
      { d: "M-10,-64 H10", stroke: "#11151A", sw: 3, flat: true },
      { circle: [0, 61, 4], fill: "#11151A", solid: true, flat: true }
    ];
  }
  // a hand holding the phone from below (draw the phone between hand.back and hand.front)
  function handBack() {
    return [
      { d: "M-70,190 C-74,140 -66,90 -46,52 L42,52 C58,90 62,140 58,190 Z", fill: SLEEVE },
      { d: "M-52,70 C-60,40 -50,6 -34,-4 L36,-4 C50,10 54,44 44,72 C20,86 -26,86 -52,70 Z", fill: SKIN }
    ];
  }
  function handFront() {
    return [
      { d: "M30,-34 C46,-36 52,-26 48,-18 L36,-14 C30,-20 26,-28 30,-34 Z", fill: SKIN },
      { d: "M32,-8 C50,-10 56,0 52,8 L38,12 C30,6 28,-2 32,-8 Z", fill: SKIN },
      { d: "M32,18 C48,16 54,26 50,34 L36,38 C28,32 28,24 32,18 Z", fill: SKIN },
      { d: "M-40,30 C-56,10 -58,-14 -48,-26 C-40,-30 -34,-24 -36,-14 C-38,0 -30,16 -20,28 Z", fill: SKIN_D }
    ];
  }
  function hand() { return handBack().concat(phone(), handFront()); }
  // a lattice cell tower, base at y=0, top at y=-h, three antenna panels
  function tower(h) {
    h = h || 420;
    var p = [], legs = "M-46,0 L-12," + (-h + 40) + " L12," + (-h + 40) + " L46,0 L38,0 L8," + (-h + 52) + " L-8," + (-h + 52) + " L-38,0 Z";
    p.push({ d: "M-70,0 H70 V18 H-70 Z", fill: "#A9A18E" });
    p.push({ d: legs, fill: STEEL });
    var br = "";
    for (var i = 0; i < 6; i++) {
      var y0 = -i * (h - 40) / 6, y1 = -(i + 1) * (h - 40) / 6;
      var w0 = 42 - 32 * (i / 6), w1 = 42 - 32 * ((i + 1) / 6);
      br += "M" + f2(-w0) + "," + f2(y0) + " L" + f2(w1) + "," + f2(y1) + " M" + f2(w0) + "," + f2(y0) + " L" + f2(-w1) + "," + f2(y1) + " ";
    }
    p.push({ d: br, stroke: STEEL_D, sw: 3, flat: true });
    p.push({ d: "M-3," + (-h + 44) + " V" + (-h - 30) + " H3 V" + (-h + 44) + " Z", fill: STEEL_D });
    [-30, 0, 30].forEach(function (x) { p.push({ d: rr(x - 9, -h - 4, 18, 58, 4), fill: "#E9E4D6" }); });
    p.push({ d: "M-30," + (-h + 40) + " H30", stroke: STEEL_D, sw: 4, flat: true });
    p.push({ circle: [0, -h - 34, 6], fill: "#C03F27" });
    return p;
  }
  function satellite() {
    var grid = "";
    for (var i = 1; i < 4; i++) grid += "M" + (-150 + i * 25) + ",-26 V26 M" + (50 + i * 25) + ",-26 V26 ";
    return [
      { d: "M-150,-26 H-50 V26 H-150 Z M50,-26 H150 V26 H50 Z", fill: "#2F5477" },
      { d: grid + "M-150,0 H-50 M50,0 H150", stroke: "#8FB0C8", sw: 2, flat: true },
      { d: "M-50,-4 H-34 V4 H-50 Z M34,-4 H50 V4 H34 Z", fill: STEEL_D },
      { d: rr(-34, -40, 68, 80, 6), fill: "#C9A24E" },
      { d: "M-34,-14 H34 M-34,12 H34", stroke: "#A47E34", sw: 2, flat: true },
      { d: "M-24,40 Q0,74 24,40 Z", fill: "#E9E4D6" },
      { d: "M0,46 V60", stroke: STEEL_D, sw: 3, flat: true }
    ];
  }
  function soundArcs() {
    return [16, 30, 44].map(function (r, i) {
      return { d: "M" + f2(r * Math.cos(-1.0)) + "," + f2(r * Math.sin(-1.0)) + " A" + r + "," + r + " 0 0 1 " + f2(r * Math.cos(1.0)) + "," + f2(r * Math.sin(1.0)), stroke: "ink", sw: 5, flat: true, name: "arc" + i };
    });
  }
  // the street in section: asphalt strip, kerb, three soil layers with stones; y=0 is the street surface
  function groundSection(w, h) {
    var p = [
      { d: "M0,0 H" + w + " V" + h + " H0 Z", fill: "#8A6A48" },
      { d: "M0,120 C" + w * 0.3 + ",110 " + w * 0.6 + ",135 " + w + ",118 V" + h + " H0 Z", fill: "#76583A", flat: true },
      { d: "M0,300 C" + w * 0.35 + ",290 " + w * 0.7 + ",318 " + w + ",296 V" + h + " H0 Z", fill: "#644A30", flat: true },
      { d: "M0,-6 H" + w + " V26 H0 Z", fill: "#55585C" },
      { d: "M0,10 H" + w, stroke: "#E9E4D6", sw: 3, dash: "34 30", flat: true }
    ];
    var r = Kit.rng("c1-stones"), st = "";
    for (var i = 0; i < 60; i++) {
      var x = r() * w, y = 50 + r() * (h - 70), rx = 5 + r() * 9, ry = rx * (0.5 + r() * 0.3);
      p.push({ ellipse: [f2(x), f2(y), f2(rx), f2(ry)], fill: i % 3 ? "#9C8466" : "#5A4430", solid: true, flat: true, opacity: 0.75 });
    }
    return p;
  }
  // the cable close up, cut open: coat bands top/bottom, dark interior, torn left edge; spans x 0..w, top..top+h
  function cableCloseup(w, top, h, cutX) {
    var b = 30, y1 = top + h, tear = "";
    var r = Kit.rng("c1-tear");
    for (var y = top + b; y <= y1 - b; y += 14) tear += " L" + f2(cutX + (r() - 0.5) * 16) + "," + y;
    return [
      { d: "M-60," + top + " H" + (w + 60) + " V" + y1 + " H-60 Z", fill: "#D8D2C2" },
      { d: "M" + cutX + "," + (top + b) + tear + " L" + cutX + "," + (y1 - b) + " H" + (w + 60) + " V" + (top + b) + " Z", fill: "#22333A", flat: true },
      { d: "M-60," + (top + 8) + " H" + (w + 60), stroke: "#F1ECDF", sw: 4, flat: true, opacity: 0.8 },
      { d: "M" + cutX + "," + (top + b) + " H" + (w + 60) + " M" + cutX + "," + (y1 - b) + " H" + (w + 60), stroke: "#A89F8A", sw: 3, flat: true }
    ];
  }
  function hair(len) {
    var pts = [];
    for (var x = 0; x <= len; x += 8) pts.push([x, Math.sin(x / 90) * 6 + Math.sin(x / 37) * 2]);
    return [{ d: toD(pts), stroke: "#D9B98C", sw: 5, flat: true }];
  }
  function station() {
    return [
      { d: "M-38,0 V-40 H38 V0 Z", fill: "#F1ECDF" },
      { d: "M-46,-38 L0,-66 L46,-38 Z", fill: "#7A4E2D" },
      { d: "M-10,0 V-22 H10 V0 Z", fill: "#3A4550", flat: true },
      { d: "M-30,-30 H-18 V-18 H-30 Z M18,-30 H30 V-18 H18 Z", fill: "#E2AF51", solid: true, flat: true }
    ];
  }
  // a schematic coastal map: sand land on the left, navy sea on the right; returns pieces + road polylines
  function coastMap(w, h, coastX) {
    var r = Kit.rng("c1-coast"), coast = [[coastX + 40, -20]];
    for (var y = 0; y <= h; y += 40) coast.push([coastX + Math.sin(y / 70) * 30 + (r() - 0.5) * 24, y]);
    coast.push([coastX - 10, h + 20]);
    var land = "M-20,-20 " + coast.map(function (p) { return "L" + f2(p[0]) + "," + f2(p[1]); }).join(" ") + " L-20," + (h + 20) + " Z";
    var pieces = [
      { d: "M-20,-20 H" + (w + 20) + " V" + (h + 20) + " H-20 Z", fill: "#24384A" },
      { d: land, fill: "#D8C79A", filter: "cut" },
      { d: "M" + (coastX + 60) + "," + (h * 0.25) + " q40,-10 80,0 M" + (coastX + 120) + "," + (h * 0.7) + " q40,-10 80,0", stroke: "#3A5268", sw: 3, flat: true }
    ];
    return { pieces: pieces };
  }
  // side profile of the shelf: beach, water bands, seabed under the cable; cablePts = the cable resting on the bed
  function depthProfile(cablePts, w, bottom) {
    var bed = cablePts.map(function (p) { return [p[0], p[1] + 8]; });
    var bedD = "M-200," + (bed[0][1]) + " " + bed.map(function (p) { return "L" + f2(p[0]) + "," + f2(p[1]); }).join(" ") + " L" + (w + 200) + "," + bed[bed.length - 1][1] + " V" + bottom + " H-200 Z";
    // the sand beach overlays the dark bed near the shore, its lower edge slanting back under the land
    var shore = bed.filter(function (p) { return p[0] <= 560; });
    var last = shore[shore.length - 1];
    var beachD = "M-200," + bed[0][1] + " " + shore.map(function (p) { return "L" + f2(p[0]) + "," + f2(p[1]); }).join(" ") +
      " L" + f2(last[0] - 420) + "," + bottom + " H-200 Z";
    return [
      { d: "M250,430 H" + (w + 200) + " V" + bottom + " H250 Z", fill: "#3E6E84", flat: true },
      { d: "M250,560 H" + (w + 200) + " V" + bottom + " H250 Z", fill: "#2A4E63", flat: true },
      { d: "M250,760 H" + (w + 200) + " V" + bottom + " H250 Z", fill: "#17293A", flat: true },
      { d: "M250,430 H" + (w + 200), stroke: "#9AB3BE", sw: 3, flat: true },
      { d: bedD, fill: "#5E4E3C", filter: "cut" },
      { d: beachD, fill: "#C9B48A", filter: "piece" }
    ];
  }
  // cross-section of today's cable: armour, plastic coat, glass threads (radius r)
  function crossSection(r) {
    var p = [
      { circle: [0, 0, r], fill: "#22272B" },
      { circle: [0, 0, r * 0.84], fill: STEEL, flat: true }
    ];
    for (var i = 0; i < 18; i++) {
      var a = i / 18 * Math.PI * 2;
      p.push({ circle: [f2(Math.cos(a) * r * 0.84), f2(Math.sin(a) * r * 0.84), f2(r * 0.12)], fill: STEEL_D, solid: true, flat: true });
    }
    p.push({ circle: [0, 0, r * 0.68], fill: "#E8E2D2", flat: true });
    p.push({ circle: [0, 0, r * 0.4], fill: "#C9A24E", flat: true });
    p.push({ circle: [0, 0, r * 0.3], fill: "#22333A", flat: true });
    [[0, 0], [-0.13, -0.1], [0.13, -0.1], [-0.13, 0.11], [0.13, 0.11], [0, -0.2], [0, 0.2]].forEach(function (q) {
      p.push({ circle: [f2(q[0] * r), f2(q[1] * r), f2(r * 0.055)], fill: COL.tealLight || "#6FD8C8", solid: true, flat: true });
    });
    return p;
  }
  // a garden hose end seen head on, with a loop of hose behind (radius r)
  function hose(r) {
    return [
      { d: "M0," + (-r * 0.7) + " C" + r * 2.6 + "," + (-r * 1.4) + " " + r * 3.4 + "," + r * 1.6 + " " + r * 0.8 + "," + r * 1.3, stroke: "#4F8A3A", sw: r * 1.1, flat: false },
      { d: "M0," + (-r * 0.7) + " C" + r * 2.6 + "," + (-r * 1.4) + " " + r * 3.4 + "," + r * 1.6 + " " + r * 0.8 + "," + r * 1.3, stroke: "#6FA852", sw: r * 0.35, flat: true, opacity: 0.6 },
      { circle: [0, 0, r], fill: "#4F8A3A" },
      { circle: [0, 0, r * 0.8], fill: "#6FA852", flat: true },
      { circle: [0, 0, r * 0.55], fill: "#1D2A22", flat: true }
    ];
  }
  function clock(r) {
    var ticks = "";
    for (var i = 0; i < 12; i++) { var a = i / 12 * Math.PI * 2; ticks += "M" + f2(Math.cos(a) * r * 0.78) + "," + f2(Math.sin(a) * r * 0.78) + " L" + f2(Math.cos(a) * r * 0.9) + "," + f2(Math.sin(a) * r * 0.9) + " "; }
    return [
      { circle: [0, 0, r], fill: "#F1ECDF" },
      { circle: [0, 0, r * 0.95], stroke: "ink", sw: 3, flat: true },
      { d: ticks, stroke: "ink", sw: 3, flat: true },
      { d: "M0,0 V" + (-r * 0.45), stroke: "ink", sw: 6, flat: true, name: "hour" },
      { d: "M0,0 V" + (-r * 0.75), stroke: "#C03F27", sw: 3.5, flat: true, name: "minute" },
      { circle: [0, 0, 5], fill: "ink", solid: true, flat: true }
    ];
  }

  // ------------------------------------------------------------ light line: teal light dashes racing along a path
  // opts: { width (6), dash ([22, 26]), glass (true: pale thread under it), color, glow (true) }
  function lightLine(st, parent, pts, opts) {
    opts = opts || {};
    var w = opts.width || 6, dash = opts.dash || [22, 26], L = polyLen(pts), d = toD(pts);
    var id = "c1ll" + (++lightLine.n) + "-" + Math.round(L);
    var g = S("g", null, parent);
    var defs = S("defs", null, g), mask = S("mask", { id: id, maskUnits: "userSpaceOnUse", x: -4000, y: -4000, width: 12000, height: 12000 }, defs);
    var mp = S("path", { d: d, fill: "none", stroke: "#fff", "stroke-width": w * 6 + 20, "stroke-linecap": "round", "stroke-linejoin": "round",
      "stroke-dasharray": f2(L + 2) + " " + f2(L + 4000), "stroke-dashoffset": f2(L + 2) }, mask);
    var inner = S("g", { mask: "url(#" + id + ")" }, g);
    if (opts.glass !== false) {
      S("path", { d: d, fill: "none", stroke: COL.glassEdge || "#B9CCCA", "stroke-width": w + 5, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0.9 }, inner);
      S("path", { d: d, fill: "none", stroke: COL.glass || "#E4EEEC", "stroke-width": w + 1, "stroke-linecap": "round", "stroke-linejoin": "round" }, inner);
    }
    var glow = null;
    if (opts.glow !== false) glow = S("path", { d: d, fill: "none", stroke: opts.color || COL.tealLight || "#6FD8C8", "stroke-width": w * 3.2, "stroke-linecap": "round",
      "stroke-dasharray": dash.join(" "), filter: Kit.filter(st.svg, "glow"), opacity: 0.5 }, inner);
    var line = S("path", { d: d, fill: "none", stroke: opts.color || COL.tealLight || "#6FD8C8", "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round",
      "stroke-dasharray": dash.join(" ") }, inner);
    var api = { g: g, len: L, line: line, glow: glow, d: d };
    // reveal(tl, t, dur, ease, from = 0, to = 1): draw the line on (optionally only part of it)
    api.reveal = function (tl, t, dur, ease, from, to) {
      var o = { k: from || 0 };
      tl.fromTo(o, { k: from || 0 }, { k: to == null ? 1 : to, duration: dur || 1, ease: ease || "power2.inOut", immediateRender: false, lazy: false,
        onUpdate: function () { mp.setAttribute("stroke-dashoffset", f2((L + 2) * (1 - o.k))); } }, t);
      return api;
    };
    api.show = function () { mp.setAttribute("stroke-dashoffset", 0); return api; };
    // dashes move forward along the path at `speed` px/s with a gentle shimmer on the glow
    api.flow = function (tl, t, dur, speed) {
      var o = { s: 0 }, sp = speed || 400;
      tl.fromTo(o, { s: 0 }, { s: dur, duration: dur, ease: "none", immediateRender: false, lazy: false,
        onUpdate: function () {
          var off = -(sp * o.s) % (dash[0] + dash[1]);
          line.setAttribute("stroke-dashoffset", f2(off));
          if (glow) { glow.setAttribute("stroke-dashoffset", f2(off)); glow.setAttribute("opacity", f2(0.42 + 0.16 * Math.sin((t + o.s) * 7.3))); }
        } }, t);
      return api;
    };
    return api;
  }
  lightLine.n = 0;

  // ------------------------------------------------------------ 1/0 tokens
  function token(parent, ch, size) {
    size = size || 34;
    var g = S("g", null, parent), w = size * 0.86, h = size * 1.16;
    S("rect", { x: f2(-w / 2), y: f2(-h / 2), width: f2(w), height: f2(h), rx: 4, fill: "#F4F0E6", stroke: "#CFC6B0", "stroke-width": 1.5 }, g);
    var t = S("text", { x: 0, y: f2(size * 0.36), "text-anchor": "middle", "font-family": MONO, "font-size": size, "font-weight": 600, fill: COL.teal || "#2E8C80" }, g);
    t.textContent = ch;
    return g;
  }
  // tokenStream: tokens leave x0 in lanes, travel right at D(t) distance, snap at snapX into light dashes in the
  // thread at threadY, and the dashes race on at `dashGain` times the token speed. All positions come from time.
  // opts: { x0, threadY, lanes:[dy...], snapX, endX, emitFrom, emitTo, every, D(t) (distance function), dashGain, size, seed, snapFrom }
  function tokenStream(st, parent, o) {
    var r = Kit.rng(o.seed || "c1-stream"), toks = [], every = o.every || 0.12;
    var gDash = S("g", null, parent), gGlow = S("g", { filter: Kit.filter(st.svg, "glow"), opacity: 0.65 }, gDash), gCrisp = S("g", null, gDash);
    var gTok = S("g", { filter: Kit.filter(st.svg, "pinlift") }, parent);
    var n = Math.floor((o.emitTo - o.emitFrom) / every);
    for (var i = 0; i < n; i++) {
      var e = o.emitFrom + i * every + (r() - 0.5) * every * 0.5;
      var ch = r() < 0.5 ? "0" : "1";
      var lane = o.lanes[i % o.lanes.length] + (r() - 0.5) * 8;
      var g = token(gTok, ch, o.size || 34);
      g.setAttribute("opacity", 0);
      var dl = o.dashLen || 30;
      var dG = S("rect", { x: -dl / 2, y: -5, width: dl, height: 10, rx: 5, fill: COL.tealLight || "#6FD8C8", opacity: 0 }, gGlow);
      var dC = S("rect", { x: -dl / 2, y: -3.5, width: dl, height: 7, rx: 3.5, fill: COL.tealLight || "#6FD8C8", opacity: 0 }, gCrisp);
      toks.push({ e: e, De: o.D(e), lane: lane, g: g, dG: dG, dC: dC, ph: r() * 6.28, snapAt: null });
    }
    // time each token reaches snapX (for sound cues and the first-snap check)
    function update(t) {
      var Dt = o.D(t);
      toks.forEach(function (k) {
        if (t < k.e) { k.g.setAttribute("opacity", 0); k.dG.setAttribute("opacity", 0); k.dC.setAttribute("opacity", 0); return; }
        var tx = o.x0 + Dt - k.De, Dsnap = k.De + (o.snapX - o.x0);
        if (Dt < Dsnap) {
          var near = Math.max(0, Math.min(1, (tx - (o.snapX - 140)) / 140));
          var y = o.threadY + k.lane * (1 - near * near) + Math.sin(t * 5 + k.ph) * 2.2;
          var appear = Math.min(1, (t - k.e) / 0.18);
          var sc = (0.6 + 0.4 * appear) * (1 - 0.45 * near * near);
          k.g.setAttribute("transform", "translate(" + f2(tx) + "," + f2(y) + ") scale(" + f2(sc) + ")");
          k.g.setAttribute("opacity", f2(appear));
          k.dG.setAttribute("opacity", 0); k.dC.setAttribute("opacity", 0);
          return;
        }
        // snapped: token shrinks into the thread (0.16 s), a light dash races on
        var sinceD = Dt - Dsnap, q = Math.min(1, sinceD / 26);
        var dx = o.snapX + sinceD * (o.dashGain || 3);
        if (q < 1) {
          k.g.setAttribute("transform", "translate(" + f2(o.snapX) + "," + f2(o.threadY) + ") scale(" + f2(0.55 * (1 - 0.6 * q)) + "," + f2(0.55 * (1 - 0.8 * q)) + ")");
          k.g.setAttribute("opacity", f2(1 - q));
        } else k.g.setAttribute("opacity", 0);
        var vis = dx < o.endX ? 1 : 0, sh = 0.72 + 0.28 * Math.sin(t * 11 + k.ph);
        k.dC.setAttribute("x", f2(dx - 15)); k.dC.setAttribute("y", f2(o.threadY - 3.5));
        k.dG.setAttribute("x", f2(dx - 15)); k.dG.setAttribute("y", f2(o.threadY - 5));
        k.dC.setAttribute("opacity", f2(vis * Math.min(1, q * 1.5) * sh));
        k.dG.setAttribute("opacity", f2(vis * Math.min(1, q * 1.5)));
      });
    }
    return { g: gTok, dashes: gDash, toks: toks, update: update };
  }

  // ------------------------------------------------------------ the rising-number chip (1b, 5b, 6b look the same)
  // rows: the era lines in order; row(tl, t, i) shows row i and moves the highlight to it.
  function rateChip(st, parent, rows, opts) {
    opts = opts || {};
    // default position is bottom-left inside the 5% title-safe area (x >= 96, bottom <= 1020)
    var x = opts.x != null ? opts.x : 100, w = opts.w || 620, rowH = 44, head = 50, h = head + rows.length * rowH + 14;
    var y = opts.y != null ? opts.y : 1020 - h;
    var g = S("g", { opacity: 0 }, S("g", { transform: "translate(" + x + "," + y + ")" }, parent));
    S("path", { d: rr(0, 0, w, h, 4), fill: Kit.paperFill(st.svg, "#E9E1CC"), filter: Kit.filter(st.svg, "cut") }, g);
    var hd = S("text", { x: 20, y: 33, "font-family": MONO, "font-size": 19, "font-weight": 600, "letter-spacing": "0.12em", fill: "#5A5242" }, g);
    hd.textContent = "ONE MESSAGE ACROSS THE ATLANTIC";
    S("path", { d: "M20," + (head - 2) + " H" + (w - 20), stroke: "#B9AE94", "stroke-width": 1.5 }, g);
    var hl = S("rect", { x: 12, y: head + 4, width: w - 24, height: rowH - 6, rx: 3, fill: "#F2D48A", opacity: 0 }, g);
    var rowEls = rows.map(function (txt, i) {
      var t = S("text", { x: 20, y: head + 4 + i * rowH + 28, "font-family": MONO, "font-size": 25, "font-weight": 500, "letter-spacing": "0.06em", fill: "#242018", opacity: 0 }, g);
      t.textContent = txt;
      return t;
    });
    var api = { g: g, rows: rowEls, h: h };
    api.in = function (tl, t) { tl.fromTo(g, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out", immediateRender: true }, t); return api; };
    api.row = function (tl, t, i) {
      tl.fromTo(rowEls[i], { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power1.out", immediateRender: true }, t);
      for (var j = 0; j < i; j++) tl.to(rowEls[j], { opacity: 0.55, duration: 0.3 }, t);
      if (i === 0) tl.fromTo(hl, { opacity: 0, attr: { y: head + 4 } }, { opacity: 1, duration: 0.3, immediateRender: true }, t);
      else tl.to(hl, { attr: { y: head + 4 + i * rowH }, duration: 0.35, ease: "power2.inOut" }, t);
      return api;
    };
    return api;
  }

  // ------------------------------------------------------------ round 2: camera with parallax layers
  // camera([{ el, f }], { x, y, s, center:[cx,cy] }) -> { state, apply(), key(tl, t, dur, to, ease), track(tl, t, dur, fn, ease) }
  // The state {x, y, s} puts world point (x, y) at `center` at scale s. A layer with factor f follows a fraction of
  // the move (f 0.3 = far background, 1 = subject, 1.3 = foreground). Keys are fromTo tweens and must be added in
  // time order (each starts from the previous key's values, so seeking in any order is safe).
  function camera(layers, o) {
    o = o || {};
    var c = o.center || [960, 540], x0 = o.x != null ? o.x : c[0], y0 = o.y != null ? o.y : c[1];
    var st = { x: x0, y: y0, s: o.s || 1 }, last = { x: st.x, y: st.y, s: st.s };
    function apply() {
      layers.forEach(function (L) {
        var f = L.f == null ? 1 : L.f, s = 1 + (st.s - 1) * f, x = x0 + (st.x - x0) * f, y = y0 + (st.y - y0) * f;
        L.el.setAttribute("transform", "translate(" + c[0] + "," + c[1] + ") scale(" + f2(s * 1000) / 1000 + ") translate(" + f2(-x) + "," + f2(-y) + ")");
      });
      if (o.onApply) o.onApply(st);
    }
    apply();
    var api = { state: st, apply: apply };
    api.key = function (tl, t, dur, to, ease) {
      var from = { x: last.x, y: last.y, s: last.s }, end = { x: to.x != null ? to.x : last.x, y: to.y != null ? to.y : last.y, s: to.s != null ? to.s : last.s };
      tl.fromTo(st, from, { x: end.x, y: end.y, s: end.s, duration: dur, ease: ease || "power3.inOut", immediateRender: false, lazy: false, onUpdate: apply }, t);
      last = end;
      return api;
    };
    // fn(u) -> {x, y, s} for u in 0..1 (follow a moving thing); ends where fn(1) is
    api.track = function (tl, t, dur, fn, ease) {
      var p = { u: 0 };
      tl.fromTo(p, { u: 0 }, { u: 1, duration: dur, ease: ease || "none", immediateRender: false, lazy: false,
        onUpdate: function () { var v = fn(p.u); st.x = v.x; st.y = v.y; st.s = v.s; apply(); } }, t);
      var e = fn(1); last = { x: e.x, y: e.y, s: e.s };
      return api;
    };
    api.last = function () { return { x: last.x, y: last.y, s: last.s }; };
    return api;
  }

  // a modern phone, 160 x 320, on a call: caller disc, pulse rings, end-call button (parts: screen, rings, glow)
  function phoneCall() {
    return [
      { d: rr(-80, -160, 160, 320, 26), fill: "#23282E" },
      { d: rr(-71, -150, 142, 300, 18), fill: "#2E5560", flat: true, name: "screen" },
      { d: rr(-24, -146, 48, 12, 6), fill: "#11151A", solid: true, flat: true },
      { group: [
        { circle: [0, -40, 62], stroke: "#7FD3C6", sw: 3, opacity: 0.35 },
        { circle: [0, -40, 48], stroke: "#7FD3C6", sw: 3, opacity: 0.6 }
      ], flat: true, name: "rings" },
      { circle: [0, -40, 34], fill: "#E7DEC8", flat: true },
      { circle: [0, -50, 12], fill: "#8FA6AE", solid: true, flat: true },
      { d: "M-20,-14 Q0,-36 20,-14 Z", fill: "#8FA6AE", solid: true, flat: true },
      { d: rr(-46, 30, 92, 8, 4), fill: "#E7DEC8", solid: true, flat: true, opacity: 0.85 },
      { d: rr(-30, 46, 60, 6, 3), fill: "#E7DEC8", solid: true, flat: true, opacity: 0.5 },
      { circle: [0, 112, 22], fill: "#C03F27", flat: true },
      { d: "M-11,114 Q0,104 11,114", stroke: "#F4F0E6", sw: 4, flat: true }
    ];
  }
  // a hand for phoneCall (back = palm and sleeve behind the phone; front = fingers and thumb over its edges)
  function bigHandBack() {
    return [
      { d: "M-120,420 C-126,330 -110,250 -80,190 L84,190 C110,250 120,330 116,420 Z", fill: SLEEVE },
      { d: "M-80,206 H84", stroke: "#3A5670", sw: 8, flat: true },
      { d: "M-96,150 C-110,90 -100,30 -74,6 L76,6 C104,30 110,96 94,170 C50,206 -50,206 -96,150 Z", fill: SKIN }
    ];
  }
  function bigHandFront() {
    return [
      { d: "M70,-70 C102,-76 112,-56 104,-42 L76,-34 C64,-44 60,-60 70,-70 Z", fill: SKIN },
      { d: "M72,-22 C106,-26 116,-6 108,8 L78,16 C64,6 62,-12 72,-22 Z", fill: SKIN },
      { d: "M72,30 C104,26 114,44 106,58 L78,66 C64,56 62,40 72,30 Z", fill: SKIN },
      { d: "M70,80 C98,78 106,94 98,106 L74,112 C62,102 62,88 70,80 Z", fill: SKIN },
      { d: "M-86,70 C-120,30 -124,-24 -102,-50 C-86,-58 -74,-46 -78,-26 C-82,4 -66,38 -46,62 Z", fill: SKIN_D }
    ];
  }
  // background skyline (pale), 0..w wide, ground line at y=0
  function skyline(w, seed) {
    var r = Kit.rng(seed || "c1-sky"), p = [], x = 0;
    while (x < w) {
      var bw = 70 + r() * 120, bh = 120 + r() * 260;
      p.push({ d: "M" + f2(x) + ",0 V" + f2(-bh) + " H" + f2(x + bw) + " V0 Z", fill: r() < 0.5 ? "#D9CFB8" : "#D2C7AE", flat: true });
      if (r() < 0.3) p.push({ d: "M" + f2(x + bw * 0.4) + "," + f2(-bh) + " V" + f2(-bh - 40), stroke: "#C9BD9F", sw: 3, flat: true });
      x += bw + 6;
    }
    return p;
  }
  // middle row: small houses and round trees along the street, ground at y=0
  function streetRow(w, seed) {
    var r = Kit.rng(seed || "c1-row"), p = [], x = 0;
    while (x < w) {
      if (r() < 0.55) {
        var hw = 110 + r() * 70, hh = 90 + r() * 60, col = ["#B9A27E", "#A88F6E", "#C2AF8C"][Math.floor(r() * 3)];
        p.push({ d: "M" + f2(x) + ",0 V" + f2(-hh) + " L" + f2(x + hw / 2) + "," + f2(-hh - 50) + " L" + f2(x + hw) + "," + f2(-hh) + " V0 Z", fill: col });
        p.push({ d: "M" + f2(x + hw * 0.2) + "," + f2(-hh * 0.6) + " h22 v22 h-22 Z M" + f2(x + hw * 0.62) + "," + f2(-hh * 0.6) + " h22 v22 h-22 Z", fill: "#7A6A52", flat: true });
        x += hw + 20 + r() * 30;
      } else {
        var tr = 34 + r() * 18;
        p.push({ d: "M" + f2(x + tr - 4) + ",0 V" + f2(-tr) + " h8 V0 Z", fill: "#6E5234" });
        p.push({ circle: [f2(x + tr), f2(-tr * 2), f2(tr)], fill: r() < 0.5 ? "#7E9460" : "#6F8655" });
        x += tr * 2 + 30;
      }
    }
    return p;
  }
  function cloud(w) {
    return [{ d: "M0,0 C" + w * 0.05 + "," + (-w * 0.25) + " " + w * 0.3 + "," + (-w * 0.3) + " " + w * 0.4 + "," + (-w * 0.15) + " C" + w * 0.5 + "," + (-w * 0.38) + " " + w * 0.85 + "," + (-w * 0.32) + " " + w * 0.85 + "," + (-w * 0.08) + " C" + w + "," + (-w * 0.1) + " " + w + ",0 " + w * 0.95 + ",0 Z", fill: "#F1ECDF" }];
  }
  // a paper steamship, side view facing right, ~220 long, waterline y=0
  function steamship() {
    return [
      { d: "M-110,-10 L104,-10 Q96,14 80,18 L-96,18 Q-108,8 -110,-10 Z", fill: "#2C3136" },
      { d: "M-100,-10 H96 V-24 H-100 Z", fill: "#F1ECDF" },
      { d: "M-14,-24 V-70 H12 V-24 Z", fill: "#3A4550" },
      { d: "M-14,-62 H12", stroke: "#C03F27", sw: 5, flat: true },
      { d: "M-70,-24 V-96 M60,-24 V-90", stroke: "#5E4630", sw: 4, flat: true },
      { d: "M-66,-90 L-30,-40 H-66 Z M64,-84 L92,-40 H64 Z", fill: "#E7DEC8" },
      { circle: [-10, -84, 10], fill: "#B9B3A3", opacity: 0.8 },
      { circle: [-24, -100, 13], fill: "#C9C3B3", opacity: 0.6 }
    ];
  }

  window.SIG = {
    camera: camera, phoneCall: phoneCall, bigHandBack: bigHandBack, bigHandFront: bigHandFront,
    skyline: skyline, streetRow: streetRow, cloud: cloud, steamship: steamship,
    S: S, f2: f2, rr: rr, hex: hex, draw: draw, obj: obj, tw: tw, place: place, pop: pop,
    catmull: catmull, polyLen: polyLen, toD: toD, wavePts: wavePts,
    phone: phone, hand: hand, handBack: handBack, handFront: handFront, tower: tower, satellite: satellite, soundArcs: soundArcs,
    groundSection: groundSection, cableCloseup: cableCloseup, hair: hair, station: station, coastMap: coastMap,
    depthProfile: depthProfile, crossSection: crossSection, hose: hose, clock: clock,
    lightLine: lightLine, token: token, tokenStream: tokenStream, rateChip: rateChip,
    colors: COL
  };
})();
