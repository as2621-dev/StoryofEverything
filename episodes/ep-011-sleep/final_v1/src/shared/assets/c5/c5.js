// c5 helpers for ep-004 "The Cable", chapter c5 "The ship".
// Piece renderer in the kit's cut-paper style, transform proxies, and this chapter's own drawings:
//   greatEastern() (side view, facing right, waterline y=0, x -505..505), holdInterior(), holdPanel(), cableCoil(),
//   coalHeap(), warship(), ticket(), cabin(), galvanometer(), grapnel() (pivot = the ring, hangs down ~120 units),
//   depthProfile({w, surf, floor}) (full-width sea cross-section), rope/cable path helpers, the Atlantic map,
//   the rising-number chip and a plain quote card.
// c6 reuses the hook: C5.grapnel() returns kit pieces; draw them with C5.draw(st, group, pieces).
// Load after kit.js and assets/c1/icons.js.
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
        a["font-family"] = p.font || "Newsreader"; a["font-size"] = p.size || 30; a["font-weight"] = p.weight || 700;
        if (p.italic) a["font-style"] = "italic";
        if (p.tracking) a["letter-spacing"] = p.tracking;
        a.fill = hex(p.fill || "#242018"); e = S("text", a, parent); e.textContent = p.text;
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
    var api = { outer: outer, g: inner, x: o.x || 0, y: o.y || 0, s: o.s || 1, fx: o.flip ? -1 : 1,
      p: { dx: 0, dy: 0, r: 0, ds: 1, sy: 1, o: o.hidden ? 0 : 1 } };
    if (o.filter) inner.setAttribute("filter", o.filter);
    api.set = function () {
      var p = api.p, s = api.s * p.ds;
      outer.setAttribute("transform", "translate(" + f2(api.x + p.dx) + "," + f2(api.y + p.dy) + ") rotate(" + f2(p.r) + ") scale(" + f2(s * api.fx) + "," + f2(s * p.sy) + ") translate(" + (-px) + "," + (-py) + ")");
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
    tw(tl, o, t, { o: 0 }, { o: 1 }, 0.14, "none");
  }
  function pop(tl, o, t, dur) { tw(tl, o, t, { ds: 0.3, o: 0 }, { ds: 1, o: 1 }, dur || 0.28, "back.out(1.6)"); }
  // Kit.exit-style lift for our own proxies (they own their transform attribute, so Kit.exit must not touch them)
  function lift(tl, t, objs, stagger) {
    objs.forEach(function (o, i) {
      var r = Kit.hash2("lift", i) < 0.5 ? -3.5 : 3.5;
      tw(tl, o, t + i * (stagger || 0), { dy: 0, r: 0, ds: 1, o: o.liftFrom != null ? o.liftFrom : 1 }, { dy: -26, r: r, ds: 1.03, o: 0 }, 0.5, "power2.in");
    });
  }
  // a free-form tween of a plain state object; fn(state) draws it
  function drive(tl, t, state, from, to, dur, ease, fn) {
    tl.fromTo(state, Object.assign({}, from), Object.assign({ duration: dur, ease: ease || "power2.inOut", immediateRender: false, lazy: false, onUpdate: function () { fn(state); } }, to), t);
  }

  var COL = (window.CABLE_ICONS && CABLE_ICONS.colors) || {
    copper: "#C8743A", copperDark: "#8E4A22", copperLight: "#E39A5C", hemp: "#5A3E26", armour: "#8B9196", armourDark: "#5E656B",
    hull: "#7D858A", hullDark: "#4F575C", bigHull: "#2C3136", funnel: "#4A5258", funnelBand: "#C03F27", cream: "#F4F0E6", ink: "#242018"
  };
  var DEADCOPPER = "#5C4B3E", DEADPROFILE = "#A47B57", ROPE = "#BFA274", ROPEDARK = "#8A7148";

  // ------------------------------------------------------------ the Great Eastern (side view, bow right)
  var FUNNELS = [-300, -215, 45, 135, 225], MASTS = [-455, -385, -140, -20, 320, 430];
  function greatEastern() {
    var p = [];
    // rigging behind everything
    var rig = "";
    MASTS.forEach(function (x, i) { var top = i === 2 || i === 4 ? -400 : -370; rig += "M" + x + "," + top + " L" + (x + (i < 3 ? -70 : 70)) + ",-104 "; });
    rig += "M430,-370 L505,-104 M-455,-370 L-500,-100";
    p.push({ d: rig, stroke: "#8B8F8C", sw: 1.6, flat: true, opacity: 0.75 });
    // masts and yards
    MASTS.forEach(function (x, i) {
      var top = i === 2 || i === 4 ? -400 : -370;
      p.push({ d: "M" + x + ",-104 V" + top, stroke: "#9A8468", sw: 7 });
      if (i === 1 || i === 3 || i === 4) p.push({ d: "M" + (x - 48) + "," + (top + 60) + " H" + (x + 48) + " M" + (x - 34) + "," + (top + 22) + " H" + (x + 34), stroke: "#9A8468", sw: 4, flat: true });
    });
    // funnels
    FUNNELS.forEach(function (x) {
      p.push({ d: "M" + (x - 14) + ",-102 L" + (x - 13) + ",-236 H" + (x + 13) + " L" + (x + 14) + ",-102Z", fill: COL.funnel });
      p.push({ d: "M" + (x - 13) + ",-212 H" + (x + 13) + " V-202 H" + (x - 13) + "Z", fill: COL.funnelBand, flat: true });
      p.push({ d: "M" + (x - 15) + ",-240 H" + (x + 15) + " V-230 H" + (x - 15) + "Z", fill: "#1C2023", flat: true });
    });
    // deck houses
    p.push({ d: "M-470,-104 V-118 H-410 V-104Z M-120,-104 V-116 H-60 V-104Z M260,-104 V-118 H300 V-104Z M380,-104 V-114 H470 V-104Z", fill: "#B7AC94" });
    // hull
    p.push({ d: "M-492,-106 L500,-106 Q508,-106 506,-98 L476,24 L-462,24 Q-500,12 -505,-60 Q-506,-98 -492,-106Z", fill: COL.bigHull });
    p.push({ d: "M-470,4 H486 L480,24 H-462 Q-472,16 -470,4Z", fill: "#7A3324", flat: true });
    p.push({ d: "M-494,-106 H502 L500,-97 H-498Z", fill: COL.cream, flat: true });
    // portholes (the hold section 0..420 is carried by the panel)
    var ph = "";
    for (var x = -470; x <= 470; x += 26) { if ((x > -160 && x < -20) || (x > -6 && x < 424)) continue; ph += "M" + (x - 3) + ",-74 a3,3 0 1,0 6,0 a3,3 0 1,0 -6,0 "; }
    p.push({ d: ph, fill: "#D8CDB2", solid: true, flat: true, opacity: 0.85 });
    // paddle box and wheel
    p.push({ d: "M-156,-40 A66,66 0 0 1 -24,-40 Z", fill: "#5E656B" });
    var sp = "";
    for (var k = 0; k <= 8; k++) { var a = Math.PI + (k / 8) * Math.PI; sp += "M-90,-40 L" + f2(-90 + 60 * Math.cos(a)) + "," + f2(-40 + 60 * Math.sin(a)) + " "; }
    p.push({ d: sp, stroke: "#8B9196", sw: 3, flat: true });
    p.push({ d: "M-150,-40 A60,60 0 0 1 -30,-40", stroke: "#8B9196", sw: 4, flat: true });
    p.push({ d: "M-160,-38 H-20", stroke: "#4F575C", sw: 6, flat: true });
    return p;
  }
  // the hold behind the side panel (0..420, deck -97 .. y -8)
  function holdInterior() {
    var planks = "";
    for (var y = -86; y < -10; y += 14) planks += "M6," + y + " H414 ";
    return [
      { d: "M2,-96 H418 V-8 H2Z", fill: "#6E5A43", flat: true },
      { d: planks, stroke: "#5A4834", sw: 2, flat: true },
      { d: "M2,-96 H418 V-88 H2Z", fill: "#4A3C2E", flat: true }
    ];
  }
  function holdPanel() {
    var ph = "";
    for (var x = 8; x <= 414; x += 26) ph += "M" + (x - 3) + ",-74 a3,3 0 1,0 6,0 a3,3 0 1,0 -6,0 ";
    return [
      { d: "M0,-97 H420 V-6 H0Z", fill: COL.bigHull },
      { d: ph, fill: "#D8CDB2", solid: true, flat: true, opacity: 0.85 },
      { d: "M4,-93 H416 V-10 H4Z", stroke: "#4F575C", sw: 2, flat: true }
    ];
  }
  // a giant coil of cable, base centre (0,0), about 230 wide, 76 tall
  function cableCoil() {
    var wind = "";
    for (var y = -66; y <= -6; y += 8) wind += "M-112," + y + " Q0," + (y + 5) + " 112," + y + " ";
    return [
      { d: "M-114,-70 V-2 Q0,8 114,-2 V-70Z", fill: "#3B3026" },
      { d: wind, stroke: "#5E4D3A", sw: 2.4, flat: true },
      { ellipse: [0, -70, 114, 15], fill: "#4B3D2F" },
      { ellipse: [0, -70, 90, 11], stroke: "#7E6A52", sw: 2.4, flat: true },
      { ellipse: [0, -70, 64, 8], stroke: "#7E6A52", sw: 2.4, flat: true },
      { ellipse: [0, -70, 36, 4.6], stroke: COL.copper, sw: 3, flat: true },
      { ellipse: [0, -70, 16, 2.2], fill: "#241C15", solid: true, flat: true }
    ];
  }
  function coalHeap() {
    return [
      { d: "M-62,0 C-50,-26 -22,-50 2,-52 C26,-50 50,-26 62,0Z", fill: "#2A2C2E" },
      { d: "M-30,-20 a6,5 0 1,0 12,0 a6,5 0 1,0 -12,0 M6,-36 a5,4 0 1,0 10,0 a5,4 0 1,0 -10,0 M20,-14 a7,5 0 1,0 14,0 a7,5 0 1,0 -14,0 M-8,-8 a5,4 0 1,0 10,0 a5,4 0 1,0 -10,0", fill: "#45494C", solid: true, flat: true }
    ];
  }
  // a small 1858 warship (grey hull, 3 masts, one funnel), waterline 0, x -150..150, bow right
  function warship() {
    return [
      { d: "M-110,-36 L-112,-150 M-20,-36 L-20,-170 M80,-36 L80,-150 M-112,-150 L-150,-34 M80,-150 L150,-36", stroke: "#3A2E24", sw: 4 },
      { d: "M-140,-110 H-84 M-50,-130 H10 M52,-110 H108", stroke: "#3A2E24", sw: 3, flat: true },
      { d: "M24,-36 V-96 H42 V-36Z", fill: COL.funnel },
      { d: "M-150,-40 L148,-40 L128,10 L-136,10 Q-150,-8 -150,-40Z", fill: COL.hull },
      { d: "M-148,-40 H148 L146,-34 H-148Z", fill: COL.cream, flat: true },
      { d: "M-142,-4 H136 L132,6 H-138Z", fill: COL.hullDark, flat: true }
    ];
  }
  // paper passenger ticket centred (0,0), 400 x 190
  function ticket() {
    return [
      { d: "M-200,-95 H200 V95 H-200Z", fill: "#EEE4CB" },
      { d: "M-188,-83 H188 V83 H-188Z", stroke: "#8A7A5E", sw: 2, flat: true },
      { d: "M-120,-83 V83", stroke: "#8A7A5E", sw: 2, dash: "4 6", flat: true },
      { text: "PASSENGER", x: 40, y: -30, size: 22, font: "IBM Plex Mono", weight: 600, tracking: "0.22em", fill: "#4A4234", flat: true },
      { text: "Great Eastern", x: 40, y: 30, size: 46, italic: true, fill: "#242018", flat: true },
      { text: "TICKET", x: 40, y: 66, size: 18, font: "IBM Plex Mono", weight: 600, tracking: "0.22em", fill: "#4A4234", flat: true },
      { d: "M-178,-40 L-130,-40 M-178,0 H-130 M-178,40 H-130", stroke: "#B5A684", sw: 3, flat: true }
    ];
  }
  // jagged tear line through x=0, as clip polygons for the two halves
  var TEAR = [[0, -110], [12, -80], [-8, -52], [10, -22], [-10, 6], [8, 34], [-8, 62], [6, 88], [0, 110]];
  function tearClip(side) {
    var far = side < 0 ? -230 : 230;
    return "M" + far + ",-115 L" + TEAR.map(function (q) { return q[0] + "," + q[1]; }).join(" L") + " L" + far + ",115Z";
  }

  // ------------------------------------------------------------ cabin and the mirror galvanometer
  function cabin() {
    var planks = "";
    for (var x = -440; x < 440; x += 48) planks += "M" + x + ",-280 V280 ";
    return [
      { d: "M-450,-290 H450 V290 H-450Z", fill: "#8A6440" },
      { d: planks, stroke: "#6F4F31", sw: 3, flat: true },
      { d: "M-450,170 H450 V290 H-450Z", fill: "#5E432A", flat: true },
      { circle: [-372, -196, 52], fill: "#B08A4A" },
      { circle: [-372, -196, 40], fill: "#3E5866", flat: true },
      { d: "M-410,-188 Q-391,-198 -372,-188 T-334,-188", stroke: "#7E9AA6", sw: 3, flat: true },
      // table
      { d: "M-360,150 H360 V172 H-360Z", fill: "#4C3622" },
      { d: "M-330,172 V250 M330,172 V250", stroke: "#4C3622", sw: 14, cap: "butt" }
    ];
  }
  // the instrument on the table: a box with a tiny mirror; origin = mirror centre
  function galvanometer() {
    return [
      { d: "M-70,104 H70 V122 H-70Z", fill: "#3A2E24" },
      { d: "M-50,104 V20 Q-50,-8 -22,-8 H22 Q50,-8 50,20 V104Z", fill: "#B08A4A" },
      { d: "M-36,30 a36,36 0 1,0 72,0 a36,36 0 1,0 -72,0", fill: "#2C3136" },
      { d: "M-9,0 a9,9 0 1,0 18,0 a9,9 0 1,0 -18,0", fill: "#E9EEF0", solid: true },
      { d: "M0,-8 V-40", stroke: "#2C3136", sw: 2, flat: true }
    ];
  }

  // ------------------------------------------------------------ the grapnel (pivot = ring at 0,0; hangs to ~ y 120)
  function grapnel() {
    var A = COL.armour, D = COL.armourDark;
    var arms = "M0,104 C-8,120 -30,122 -42,104 L-46,88 M0,104 C8,120 30,122 42,104 L46,88";
    return [
      { circle: [0, 0, 11], stroke: D, sw: 7 },
      { d: "M0,12 V106", stroke: D, sw: 14 },
      { d: "M0,12 V106", stroke: A, sw: 8, flat: true },
      { d: arms, stroke: D, sw: 13 },
      { d: arms, stroke: A, sw: 7, flat: true },
      { d: "M-46,86 L-56,100 L-40,98Z M46,86 L56,100 L40,98Z", fill: D, solid: true },
      { d: "M0,106 C2,118 6,124 14,124", stroke: D, sw: 10, flat: true },
      { d: "M-8,24 H8", stroke: D, sw: 5, flat: true }
    ];
  }

  // ------------------------------------------------------------ depth profile (sea cross-section)
  function wave(x0, x1, y, amp, step, seed) {
    var r = Kit.rng(seed), d = "M" + x0 + "," + y;
    for (var x = x0; x < x1; x += step) d += " Q" + f2(x + step / 2) + "," + f2(y - amp * (0.6 + 0.8 * r())) + " " + f2(x + step) + "," + y;
    return d;
  }
  function floorLine(x0, x1, y, seed) {
    var r = Kit.rng(seed), pts = [];
    for (var x = x0; x <= x1; x += 80) pts.push([x, y + (r() - 0.5) * 22]);
    return pts;
  }
  function depthProfile(o) {
    o = o || {};
    var w = o.w || 1920, s = o.surf || 380, fl = o.floor || 900, H = o.bottom || 1500;
    var fp = floorLine(-40, w + 80, fl, "floor");
    var fd = "M" + fp.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L") + " L" + (w + 80) + "," + H + " L-40," + H + "Z";
    var strata = "M-40," + (fl + 70) + " " + floorLine(-40, w + 80, fl + 70, "strata").map(function (q) { return "L" + f2(q[0]) + "," + f2(q[1]); }).join(" ") + " L" + (w + 80) + "," + H + " L-40," + H + "Z";
    var b1 = s + (fl - s) * 0.34, b2 = s + (fl - s) * 0.68;
    return [
      { d: wave(-40, w + 40, s, 9, 60, "surf") + " L" + (w + 40) + "," + H + " L-40," + H + "Z", fill: o.c1 || "#3D525C" },
      { d: wave(-40, w + 40, b1, 5, 140, "b1") + " L" + (w + 40) + "," + H + " L-40," + H + "Z", fill: o.c2 || "#30414A", flat: true },
      { d: wave(-40, w + 40, b2, 5, 160, "b2") + " L" + (w + 40) + "," + H + " L-40," + H + "Z", fill: o.c3 || "#222E35", flat: true },
      { d: fd, fill: "#5A5043" },
      { d: strata, fill: "#463E35", flat: true },
      { d: wave(-40, w + 40, s + 1, 9, 60, "surf"), stroke: "#93ABB4", sw: 3, flat: true, opacity: 0.8 }
    ];
  }
  // the floor's height at x (matches depthProfile's floor line)
  function floorY(x, fl) {
    var fp = floorLine(-40, 2000, fl || 900, "floor");
    for (var i = 0; i < fp.length - 1; i++) if (x >= fp[i][0] && x <= fp[i + 1][0]) {
      var k = (x - fp[i][0]) / (fp[i + 1][0] - fp[i][0]); return fp[i][1] + (fp[i + 1][1] - fp[i][1]) * k;
    }
    return fl || 900;
  }
  // a cable lying on the floor from xRight to the touchdown, then rising in a curve to the end point E
  function cableToEnd(E, xRight, fl, slack) {
    var gap = Math.max(0, floorY(E.x, fl) - 6 - E.y), xT = E.x + gap * (slack || 1.0), d = "M" + xRight + "," + f2(floorY(xRight, fl) - 6);
    for (var x = xRight - 40; x > xT; x -= 40) d += " L" + f2(x) + "," + f2(floorY(x, fl) - 6);
    var yT = floorY(xT, fl) - 6;
    d += " L" + f2(xT) + "," + f2(yT);
    if (gap > 1) d += " Q" + f2(E.x + gap * 0.18) + "," + f2(yT) + " " + f2(E.x) + "," + f2(E.y);
    else d += " L" + f2(E.x) + "," + f2(Math.min(E.y, yT));
    return d;
  }

  // ------------------------------------------------------------ the Atlantic map (Valentia - Newfoundland)
  var VALENTIA = [-10.32, 51.93], HEARTS = [-53.37, 47.88];
  function atlantic(st, o) {
    o = o || {};
    var map = Kit.flatMap(st.svg, { projection: "equirect", fitBounds: [[-64, 32], [0, 68]], land: "50m", graticuleStep: 10,
      landColor: o.land || "#D6C6A0", seaColor: o.sea || "#192D3E" });
    var r65 = Kit.route(st.svg, map, [VALENTIA, [-22, 51.0], [-36, 50.2], [-47, 49.0], HEARTS], { color: COL.copper, width: 6, dash: false, greatCircle: false, smooth: true });
    var r66 = Kit.route(st.svg, map, [VALENTIA, HEARTS], { color: COL.copper, width: 6, dash: false, greatCircle: true });
    return { map: map, r65: r65, r66: r66, project: map.project };
  }
  // a small Great Eastern marker that rides a route heading west (mirrored)
  function shipMarker(st, parent, scale) {
    var o = obj(parent, { s: scale || 0.17, flip: true, hidden: true, filter: Kit.filter(st.svg, "lift") });
    draw(st, o.g, greatEastern());
    return o;
  }
  function ride(tl, t, dur, marker, route, from, to, ease, lift) {
    var stt = { p: from };
    drive(tl, t, stt, { p: from }, { p: to }, dur, ease || "power1.inOut", function (s) {
      route.draw(s.p);
      var q = Kit.pathPoint(route, s.p);
      marker.x = q.x; marker.y = q.y - (lift || 8); marker.set();
    });
    return stt;
  }
  // a copper pulse dot (the 1858/1866 signal) on a route
  function pulseDot(st, parent) {
    var g = S("g", { opacity: 0 }, parent);
    S("circle", { r: 18, fill: COL.copperLight, opacity: 0.35, filter: Kit.filter(st.svg, "glow") }, g);
    S("circle", { r: 8.5, fill: COL.copperLight, stroke: COL.copper, "stroke-width": 2 }, g);
    return g;
  }
  function runDot(tl, t, dur, dot, route) {
    var s = { p: 0 };
    tl.fromTo(dot, { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "none", immediateRender: false }, t);
    drive(tl, t, s, { p: 0 }, { p: 1 }, dur, "power1.inOut", function (z) {
      var q = Kit.pathPoint(route, z.p); dot.setAttribute("transform", "translate(" + f2(q.x) + "," + f2(q.y) + ")");
    });
    tl.to(dot, { opacity: 0, duration: 0.2, ease: "none" }, t + dur - 0.05);
  }

  // ------------------------------------------------------------ rising-number chip and quote card (HTML)
  function D(tag, cls, parent, css) { var e = document.createElement(tag); if (cls) e.className = cls; if (css) Object.assign(e.style, css); if (parent) parent.appendChild(e); return e; }
  // lines: [{ text, newest? }]; returns { el, rows, in(tl,t) }
  function rateChip(st, lines, o) {
    o = o || {};
    var e = D("div", "c5-chip", st.layer, { left: "66px", bottom: (o.bottom || 44) + "px", width: (o.w || 620) + "px" });
    D("div", "kit-sheet", e, { backgroundColor: "#EFE7D2", backgroundImage: "url(" + Kit.texture("fibre") + ")", filter: Kit.filter(st.svg, "cut") });
    var body = D("div", "c5-chip-body", e);
    var head = D("div", "c5-chip-head kit-mono", body); head.textContent = "ONE MESSAGE ACROSS THE ATLANTIC";
    var rows = lines.map(function (l) {
      var r = D("div", "c5-chip-row kit-mono", body);
      var hl = D("div", "c5-chip-hl", r); var tx = D("span", "c5-chip-txt", r); tx.textContent = l.text;
      return { el: r, hl: hl, txt: tx };
    });
    e.setAttribute("data-layout-allow-overlap", "");
    return { el: e, rows: rows,
      in: function (tl, t) {
        tl.fromTo(e, { opacity: 0, y: 34, rotation: -2.5 }, { opacity: 1, y: 0, rotation: 0, duration: 0.55, ease: "back.out(1.2)", immediateRender: true }, t);
        return this;
      } };
  }
  function quoteCard(st, o) {
    var e = D("div", "c5-quote", st.layer, { left: o.x + "px", top: o.y + "px", width: o.w + "px" });
    e.setAttribute("data-hold", "");
    D("div", "kit-sheet", e, { backgroundColor: "#EFE7D2", backgroundImage: "url(" + Kit.texture("fibre") + ")", filter: Kit.filter(st.svg, "cut") });
    var b = D("div", "c5-quote-body", e);
    var q = D("div", "c5-quote-text", b); q.textContent = o.quote;
    var s = D("div", "c5-quote-src kit-mono", b); s.textContent = o.source;
    return { el: e };
  }

  // ------------------------------------------------------------ camera (round 2)
  // Moves the scene's world layers (st.svg + st.top, plus any extra elements) together; chrome stays fixed.
  // State { s, cx, cy }: world point (cx, cy) sits at the frame centre at scale s. Clamped so the frame never shows
  // past the 1920x1080 world when s >= 1. Parallax layers: cam.layer(el, rate) shifts el so it moves at `rate` of the
  // camera's travel (rate 1 = with the world).
  function camera(st, extra, init) {
    var els = [st.svg, st.top].concat(extra || []);
    els.forEach(function (e) { e.style.transformOrigin = "0 0"; });
    var cur = Object.assign({ s: 1, cx: 960, cy: 540 }, init || {}), base = { cx: 960, cy: 540 }, layers = [];
    function clamp(v) {
      var s = v.s, hw = 960 / s, hh = 540 / s;
      if (s >= 1) { v.cx = Math.max(hw, Math.min(1920 - hw, v.cx)); v.cy = Math.max(hh, Math.min(1080 - hh, v.cy)); }
      return v;
    }
    function apply(v) {
      var tx = 960 - v.s * v.cx, ty = 540 - v.s * v.cy, tr = "translate(" + f2(tx) + "px," + f2(ty) + "px) scale(" + Math.round(v.s * 10000) / 10000 + ")";
      els.forEach(function (e) { e.style.transform = tr; });
      layers.forEach(function (L) { L.el.setAttribute("transform", "translate(" + f2((1 - L.r) * (v.cx - base.cx)) + "," + f2((1 - L.r) * (v.cy - base.cy)) + ")"); });
    }
    var api = {
      layer: function (el, r) { layers.push({ el: el, r: r }); apply(cur); return api; },
      move: function (tl, t, to, dur, ease) {
        var from = { s: api._s, cx: api._cx, cy: api._cy }, v = clamp(Object.assign({}, from, to));
        var st8 = { s: from.s, cx: from.cx, cy: from.cy };
        tl.fromTo(st8, { s: from.s, cx: from.cx, cy: from.cy }, { s: v.s, cx: v.cx, cy: v.cy, duration: dur, ease: ease || "power3.inOut", immediateRender: false, lazy: false,
          onUpdate: function () { apply(st8); } }, t);
        api._s = v.s; api._cx = v.cx; api._cy = v.cy; return api;
      },
      jump: function (tl, t, to) {
        var v = clamp(Object.assign({ s: api._s, cx: api._cx, cy: api._cy }, to)), st8 = { s: v.s, cx: v.cx, cy: v.cy };
        tl.fromTo(st8, { s: v.s }, { s: v.s, duration: 0.001, immediateRender: false, lazy: false, onUpdate: function () { apply(st8); } }, t);
        api._s = v.s; api._cx = v.cx; api._cy = v.cy; return api;
      }
    };
    // v3: drive the camera from a function of time, fn(seconds since t) -> { s, cx, cy }, not clamped; ends on `end`
    api.track = function (tl, t, dur, fn, end) {
      var c = { u: 0 };
      tl.fromTo(c, { u: 0 }, { u: dur, duration: dur, ease: "none", immediateRender: false, lazy: false, onUpdate: function () { apply(fn(c.u)); } }, t);
      api._s = end.s; api._cx = end.cx; api._cy = end.cy; return api;
    };
    var v0 = clamp(Object.assign({}, cur)); api._s = v0.s; api._cx = v0.cx; api._cy = v0.cy; apply(v0);
    return api;
  }
  // an un-cameraed SVG overlay above the world (under the vignette and chrome) for HUD pieces: ticket, rate chip
  function hud(st) {
    var h = S("svg", { class: "kit-svg kit-top", viewBox: "0 0 1920 1080", width: 1920, height: 1080 });
    st.el.insertBefore(h, st.chrome);
    return h;
  }
  // parallax dressing for the depth profile: drifting marine snow and a far ridge (draw into a group, register with cam.layer)
  function marineSnow(surf, floor, seed) {
    var r = Kit.rng(seed || "snow"), d = "";
    for (var i = 0; i < 140; i++) { var x = -200 + r() * 2320, y = surf + 30 + r() * (floor - surf + 300), rr = 1.2 + r() * 2.4; d += "M" + f2(x - rr) + "," + f2(y) + " a" + f2(rr) + "," + f2(rr) + " 0 1,0 " + f2(2 * rr) + ",0 a" + f2(rr) + "," + f2(rr) + " 0 1,0 " + f2(-2 * rr) + ",0 "; }
    return [{ d: d, fill: "#B9CCD2", solid: true, flat: true, opacity: 0.22 }];
  }
  function farRidge(floor, seed) {
    var r = Kit.rng(seed || "ridge"), d = "M-300," + (floor + 400);
    for (var x = -300; x <= 2300; x += 120) d += " L" + x + "," + f2(floor - 40 - r() * 110);
    d += " L2300," + (floor + 400) + "Z";
    return [{ d: d, fill: "#26333B", flat: true }];
  }

  window.C5 = { S: S, f2: f2, draw: draw, obj: obj, tw: tw, place: place, pop: pop, drive: drive, lift: lift, COL: COL,
    DEADCOPPER: DEADCOPPER, DEADPROFILE: DEADPROFILE, ROPE: ROPE, ROPEDARK: ROPEDARK, FUNNELS: FUNNELS,
    greatEastern: greatEastern, holdInterior: holdInterior, holdPanel: holdPanel, cableCoil: cableCoil, coalHeap: coalHeap,
    warship: warship, ticket: ticket, tearClip: tearClip, cabin: cabin, galvanometer: galvanometer, grapnel: grapnel,
    depthProfile: depthProfile, floorY: floorY, cableToEnd: cableToEnd, atlantic: atlantic, shipMarker: shipMarker,
    ride: ride, camera: camera, hud: hud, marineSnow: marineSnow, farRidge: farRidge, pulseDot: pulseDot, runDot: runDot, rateChip: rateChip, quoteCard: quoteCard,
    VALENTIA: VALENTIA, HEARTS: HEARTS,
    reasons: function () { return window.CABLE_ICONS ? CABLE_ICONS.reasons : null; } };
})();
