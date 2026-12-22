/* WHITE GOLD (ep-003) v7 shared art. Global: window.WG.
 * Load AFTER gsap and assets/kit/kit.js. Every recurring motif of the film is drawn here ONCE; builders position and
 * animate the returned objects, never redraw them. Docs: STYLE.md (same folder). Snapshots: sheet/snapshots/.
 * Deterministic: no Math.random, no timers. All motion goes on the scene's paused timeline. */
(function () {
  "use strict";
  if (window.WG) return;
  var NS = "http://www.w3.org/2000/svg";

  // ------------------------------------------------------------------ palette (meaning in STYLE.md)
  var P = {
    chalk: "#F3EFE3", chalkShade: "#E6DFCF", chalkDeep: "#C9BFA9",
    gold: "#E2AF51", goldBright: "#F4C45C", goldCore: "#FCE59E", goldDeep: "#B9862E",
    rock: "#6E675D", rockDark: "#4F4A43", rockGrey: "#8D8A83", rockGreyDark: "#6B6962", rockFar: "#4E6175",
    sea: "#192733", seaLight: "#2A4256", surf: "#C9D6DC",
    bird: "#24211D", flyer: "#E4DFD3",
    ink: "#242018", ink2: "#625949", inkLight: "#EFE9D9", paper: "#E7DEC8", ivory: "#F4EFE2", card: "#EFE9D9",
    red: "#C03F27", coral: "#DF716B",
    burlap: "#C9A877", burlapDark: "#A9885A", burlapLine: "#7E6240",
    ledger: "#EEE6CC", ledgerRule: "#A9BCC8", ledgerMargin: "#C77A6B",
    slate: "#2A3037", slateCorner: "#1D2126", slateLight: "#3B434C",
    interest: "#8F8C86", tube: "#2E2A24",
    oil: "#1C1B1A", oilSheen: "#6B6B74", steel: "#8F959B", steelDark: "#5C6168", steelLight: "#B9BEC3",
    wheat: "#D9A84E", wheatDark: "#A9782F", leaf: "#6E7F45",
    loaf: "#C98F45", loafLight: "#E2B267", loafDark: "#8A5A2A",
    wood: "#9A6B3F", woodDark: "#6A4528", woodLight: "#B78450",
    figDark: "#3A342B", figDarkAccent: "#6A604F", figLight: "#D8CFB8", figLightAccent: "#A89E88",
    sun: "#FDFBF4", sunRay: "#F3E9C6", sunRim: "#E3D5AA",
    day: ["#B4C7D0", "#C7D5D9", "#D9E1DE"],
    dusk: ["#26304A", "#47425E", "#7E5A6B", "#BF7C67", "#E5AE78"],
    glass: "#D9E2E3", sand: "#D9C9A0", sandDark: "#C2A971"
  };
  function col(c) { if (c == null) return null; return P[c] || (window.Kit && Kit.C[c]) || c; }

  // ------------------------------------------------------------------ low-level
  function S(tag, a, parent) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function f2(n) { return Math.round(n * 100) / 100; }
  function poly(pts, closed) { return pts.map(function (p, i) { return (i ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join("") + (closed ? "Z" : ""); }
  function tf(x, y, r, s) { return "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(r || 0) + ") scale(" + f2(s == null ? 1 : s) + ")"; }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function easeOut(t) { return 1 - (1 - t) * (1 - t); }
  function easeInOut(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  var UID = 0; function uid(k) { return "wg-" + k + "-" + (++UID); }

  // Draws pieces (same format as the kit's cutouts) into parent. Every non-flat piece is a textured paper sheet with
  // the kit's rough cut edge ("piece" filter). parts collects named elements.
  function draw(parent, pieces, parts) {
    parts = parts || {};
    pieces.forEach(function (p) {
      if (!p) return;
      var e;
      if (p.group) {
        e = S("g", { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(parent, "piece") }, parent);
        draw(e, p.group.map(function (q) { return Object.assign({ flat: true }, q); }), parts);
      } else {
        var fill = p.fill ? (p.solid ? col(p.fill) : Kit.paperFill(parent, col(p.fill))) : "none";
        var a = { fill: fill, transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(parent, p.filter || "piece") };
        if (p.stroke) {
          a.stroke = col(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = p.cap || "round"; a["stroke-linejoin"] = "round";
          if (p.dash) a["stroke-dasharray"] = p.dash;
        }
        if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; e = S("circle", a, parent); }
        else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; e = S("ellipse", a, parent); }
        else if (p.rect) { a.x = p.rect[0]; a.y = p.rect[1]; a.width = p.rect[2]; a.height = p.rect[3]; if (p.rect[4]) a.rx = p.rect[4]; e = S("rect", a, parent); }
        else if (p.text != null) {
          a.filter = null; a.x = p.x || 0; a.y = p.y || 0; a["text-anchor"] = p.anchor || "middle";
          a["font-family"] = p.font === "mono" ? "IBM Plex Mono" : "Newsreader"; a["font-size"] = p.size || 40;
          a["font-weight"] = p.weight || (p.font === "mono" ? 600 : 700);
          if (p.tracking) a["letter-spacing"] = p.tracking;
          a.fill = col(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
        }
        else { a.d = p.d; if (p.evenodd) a["fill-rule"] = "evenodd"; e = S("path", a, parent); }
      }
      if (p.name) { if (p.multi) (parts[p.name] = parts[p.name] || []).push(e); else parts[p.name] = e; }
    });
    return parts;
  }

  function parentOf(st, o) {
    if (o && o.parent) return o.parent;
    if (st && st.namespaceURI === NS) return st;
    return Kit.svg(st, "top");
  }

  // Generic cut-out object, compatible with Kit.place / Kit.exit / Kit.wobble / Kit.dim.
  function mk(st, kind, o, nominal, build) {
    o = o || {};
    var parent = parentOf(st, o);
    var sc = o.scale != null ? o.scale : (o.size ? o.size / nominal : 1);
    var x = o.x || 0, y = o.y || 0, rot = o.rotate || 0;
    var outer = S("g", { class: "wg wg-" + kind, transform: tf(x, y, rot, sc) }, parent);
    if (o.id) outer.id = o.id;
    var body = S("g", null, outer), wob = S("g", null, body);
    var art = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: outer, body: body, wob: wob, art: art, parts: {}, x: x, y: y, scale: sc, rotate: rot, kind: kind, opts: o };
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.in = ob.place;
    ob.out = function (tl, t, eo) { Kit.exit(tl, t, ob, Object.assign({ style: "lift" }, eo || {})); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    // Move/scale/rotate the whole object (build these calls in time order). The label does not follow.
    ob.moveTo = function (tl, t, to, dur, ease) {
      var from = { x: ob.x, y: ob.y, s: ob.scale, r: ob.rotate };
      var end = { x: to.x != null ? to.x : ob.x, y: to.y != null ? to.y : ob.y, s: to.scale != null ? to.scale : ob.scale, r: to.rotate != null ? to.rotate : ob.rotate };
      var px = Object.assign({}, from);
      tl.fromTo(px, from, Object.assign({}, end, { duration: dur || 1, ease: ease || "power2.inOut", immediateRender: false,
        onUpdate: function () { outer.setAttribute("transform", tf(px.x, px.y, px.r, px.s)); } }), t);
      ob.x = end.x; ob.y = end.y; ob.scale = end.s; ob.rotate = end.r;
      return ob;
    };
    build(ob, art, o);
    if (o.label) {
      var lab = Kit.label(parent, [x, y + (o.labelDy != null ? o.labelDy : nominal * 0.62 * sc)], o.label,
        Object.assign({ anchor: "middle", halo: false, size: 32 }, o.labelOpts || {}));
      ob.label = lab; body.__label = lab;
    }
    return ob;
  }

  // Swap an SVG text's content at t (deterministic under seeking), with a short fade-up.
  function swapText(tl, t, el, text, prev) {
    var px = { v: 0 };
    tl.fromTo(px, { v: 0 }, { v: 1, duration: 0.02, ease: "none", immediateRender: false,
      onUpdate: function () { el.textContent = px.v >= 0.5 ? text : prev; } }, t);
    tl.fromTo(el, { opacity: 0.15 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t);
  }

  // Small positioned wrapper + animatable inner group (GSAP never touches the wrapper's transform attribute).
  function slot(parent, x, y, s, r) {
    var w = S("g", { transform: tf(x, y, r || 0, s == null ? 1 : s) }, parent);
    var inner = S("g", null, w);
    return { wrap: w, g: inner };
  }

  // ------------------------------------------------------------------ shared pieces
  function nTokenPieces(r) {
    r = r || 28;
    return [
      { circle: [0, 0, r], fill: P.gold },
      { circle: [0, 0, r - 3.5], stroke: P.goldDeep, sw: 2.5, flat: true },
      { text: "N", y: r * 0.45, size: r * 1.3, weight: 700, fill: P.ink }
    ];
  }
  function birdPieces() { // standing seabird, facing right, feet at 0, ~16 tall
    return [
      { ellipse: [0, -6.5, 4.4, 6.5], fill: P.bird, solid: true, flat: true },
      { ellipse: [1.6, -5, 2.4, 4.3], fill: P.chalk, solid: true, flat: true },
      { circle: [1.4, -14, 2.9], fill: P.bird, solid: true, flat: true },
      { d: "M4,-14.6 L8.2,-13.6 L4,-12.8Z", fill: P.goldDeep, solid: true, flat: true }
    ];
  }
  var WING_A = "M-9,0 Q-4.5,-6 0,0 Q4.5,-6 9,0", WING_B = "M-9,-3 Q-4.5,2 0,0 Q4.5,2 9,-3";

  // ------------------------------------------------------------------ figures (anonymous paper silhouettes)
  function tone(t) { return t === "light" ? [P.figLight, P.figLightAccent] : t === "red" ? [P.red, "#8E2E1C"] : [P.figDark, P.figDarkAccent]; }
  var TORSO = "M-17,-84 C-22,-82 -24,-76 -24,-66 L-22,-30 L-17,0 L-4,0 L0,-34 L4,0 L17,0 L22,-30 L24,-66 C24,-76 22,-82 17,-84 C9,-88 -9,-88 -17,-84Z";
  var BODY_STAND = "M-20,-84 C-26,-82 -29,-75 -29,-66 L-27,-28 C-27,-23 -23,-21 -20,-23 L-17,0 L-4,0 L0,-34 L4,0 L17,0 L20,-23 C23,-21 27,-23 27,-28 L29,-66 C29,-75 26,-82 20,-84 C11,-88 -11,-88 -20,-84Z";
  function personPieces(pose, tn) {
    var c = tone(tn), main = c[0], acc = c[1];
    var head = { circle: [0, -102, 14], fill: main, name: "head" };
    var belt = { d: "M-23,-46 L23,-46 L22.6,-40 L-22.6,-40Z", fill: acc, flat: true };
    if (pose === "arms") return [
      { d: "M-17,-78 L-33,-114", stroke: main, sw: 11, name: "armL" },
      { d: "M17,-78 L31,-116", stroke: main, sw: 11, name: "armR" },
      { d: TORSO, fill: main }, belt, head
    ];
    if (pose === "lecture") return [
      { d: "M-17,-78 L-22,-40", stroke: main, sw: 11 },
      { d: "M17,-78 L46,-100", stroke: main, sw: 11, name: "armR" },
      { d: TORSO, fill: main }, belt, head,
      { d: "M14,-62 L76,-62 L68,0 L22,0Z", fill: P.wood },
      { d: "M8,-70 L82,-70 L80,-60 L10,-60Z", fill: P.woodDark },
      { d: "M30,-76 L62,-80 L64,-72 L32,-70Z", fill: P.ivory, flat: true }
    ];
    if (pose === "seated") return [
      { d: "M-30,-30 L-4,-30 L-4,-24 L-30,-24Z M-28,-24 L-26,0 M-6,-24 L-8,0", fill: P.woodDark, stroke: P.woodDark, sw: 4 },
      { d: "M-20,-30 L22,-34 L24,-22 L-20,-20Z", fill: main },
      { d: "M14,-32 L24,-2 L14,0 L8,-28Z", fill: main },
      { d: "M-24,-74 C-30,-60 -30,-38 -24,-24 L6,-26 C8,-46 2,-62 -6,-74Z", fill: main },
      { d: "M-8,-66 L30,-48", stroke: main, sw: 10, name: "armR" },
      { circle: [-10, -88, 13], fill: main, name: "head" },
      { d: "M18,-52 L96,-52 L96,-44 L18,-44Z", fill: P.wood },
      { d: "M24,-44 L24,0 M90,-44 L90,0", stroke: P.woodDark, sw: 5 },
      { d: "M40,-58 L76,-60 L78,-53 L42,-52Z", fill: P.ivory, flat: true },
      { d: "M32,-50 L52,-78", stroke: P.ink2, sw: 2.5, flat: true }
    ];
    if (pose === "barrow") return [
      { group: [
        { d: "M-17,-78 L36,-50", stroke: main, sw: 11 },
        { d: TORSO, fill: main }, belt, { circle: [0, -102, 14], fill: main }
      ], transform: "rotate(18 0 0)", flat: true },
      { d: "M30,-50 L84,-38", stroke: P.woodDark, sw: 6 },
      { d: "M70,-46 L150,-46 L138,-14 L80,-14Z", fill: P.wood },
      { d: "M70,-46 C82,-80 136,-80 150,-46Z", fill: P.chalk },
      { d: "M70,-46 C82,-80 136,-80 150,-46", stroke: P.gold, sw: 2.5, flat: true },
      { circle: [132, -10, 12], fill: P.woodDark },
      { circle: [132, -10, 3.5], fill: P.ink, solid: true, flat: true }
    ];
    return [{ d: BODY_STAND, fill: main }, belt, head];
  }

  // ------------------------------------------------------------------ backdrops, sky, sun
  function backdrop(st, kind, o) {
    o = o || {};
    var el = document.createElement("div");
    el.className = "wg-backdrop wg-backdrop-" + kind;
    var tex = Kit.texture("fibre");
    var s = el.style;
    s.position = "absolute"; s.left = "0"; s.top = "0"; s.width = "1920px"; s.height = "1080px"; s.pointerEvents = "none";
    if (kind === "ledger") {
      s.backgroundColor = P.ledger;
      s.backgroundImage = "linear-gradient(90deg, transparent 176px, " + P.ledgerMargin + " 176px, " + P.ledgerMargin + " 179px, transparent 179px, transparent 186px, " + P.ledgerMargin + " 186px, " + P.ledgerMargin + " 188px, transparent 188px)," +
        "repeating-linear-gradient(180deg, transparent 0px, transparent 52px, " + P.ledgerRule + " 52px, " + P.ledgerRule + " 54px), url(" + tex + ")";
      s.backgroundSize = "auto, auto, 256px 256px";
    } else if (kind === "slate") {
      s.backgroundColor = P.slate;
      s.backgroundImage = "radial-gradient(ellipse 70% 70% at 50% 48%, rgba(255,255,255,0.05), rgba(0,0,0,0) 60%, rgba(0,0,0,0.28) 100%), url(" + tex + ")";
      s.backgroundSize = "auto, 256px 256px"; s.backgroundBlendMode = "normal, soft-light";
    } else throw new Error("WG.backdrop: kind is 'ledger' or 'slate'");
    var stg = st.el || st;
    stg.insertBefore(el, st.svg || stg.firstChild);
    el.style.opacity = o.visible === false ? "0" : "1";
    return { el: el,
      show: function (tl, t, dur) { tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: dur || 0.3, ease: "power2.inOut", immediateRender: false }, t); return this; },
      hide: function (tl, t, dur) { tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: dur || 0.3, ease: "power2.inOut", immediateRender: false }, t); return this; } };
  }

  function sky(st, o) {
    o = o || {};
    var parent = o.parent || st.svg, hz = o.horizon != null ? o.horizon : 760;
    var g = S("g", { class: "wg-sky" }, null);
    parent.insertBefore(g, parent.firstChild);
    var bands = o.kind === "dusk" ? P.dusk : P.day;
    var n = bands.length, r = Kit.rng(o.seed || 7);
    bands.forEach(function (c, i) {
      var y = i === 0 ? -20 : hz * (i / n) + (o.kind === "dusk" ? hz * 0.12 * (i / n) : 0), pts = [];
      var amp = i === 0 ? 0 : 6;
      for (var k = 0; k <= 24; k++) pts.push([-20 + k * 82, y + Math.sin(k * 0.9 + r() * 2) * amp]);
      pts.push([1940, hz + 30]); pts.push([-20, hz + 30]);
      S("path", { d: poly(pts, true), fill: Kit.paperFill(parent, c), filter: i ? Kit.filter(parent, "piece") : null }, g);
    });
    if (o.opacity != null) g.setAttribute("opacity", o.opacity);
    return { el: g,
      show: function (tl, t, dur) { tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: dur || 0.5, ease: "power2.inOut", immediateRender: false }, t); return this; },
      hide: function (tl, t, dur) { tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: dur || 0.5, ease: "power2.inOut", immediateRender: false }, t); return this; } };
  }

  function sun(st, o) {
    return mk(st, "sun", o, 200, function (ob, art) {
      var pcs = [];
      for (var i = 0; i < 16; i++) {
        var a = i / 16 * Math.PI * 2, da = 0.085;
        pcs.push({ d: poly([[Math.cos(a - da) * 74, Math.sin(a - da) * 74], [Math.cos(a) * 100, Math.sin(a) * 100], [Math.cos(a + da) * 74, Math.sin(a + da) * 74]], true), fill: P.sunRay, flat: true });
      }
      pcs.push({ circle: [0, 0, 66], fill: P.sun });
      pcs.push({ circle: [0, 0, 66], stroke: P.sunRim, sw: 3, flat: true });
      draw(art, [{ group: pcs.slice(0, 16), name: "rays" }].concat(pcs.slice(16)), ob.parts);
      // slow turn of the rays: life during long holds
      ob.turn = function (tl, t, dur, deg) {
        tl.fromTo(ob.parts.rays, { rotation: 0 }, { rotation: deg == null ? 8 : deg, svgOrigin: "0 0", duration: dur, ease: "none", immediateRender: false }, t);
        return ob;
      };
    });
  }

  // ------------------------------------------------------------------ THE THREE CHINCHA ISLANDS
  var ISL = [{ cx: -258, w: 340, c: 70, d: 118, s: 1 }, { cx: 92, w: 262, c: 58, d: 96, s: 2 }, { cx: 342, w: 170, c: 44, d: 66, s: 3 }];
  function rockH(I, u) { var a = Math.abs(u); if (a >= 1) return 0; return I.c * Math.sqrt(1 - Math.pow(a, 4)) * (0.78 + 0.22 * (1 - u * u)) * (1 + 0.06 * Math.sin(u * 6.3 + I.s * 1.7) + 0.035 * Math.sin(u * 13.1 + I.s * 2.3)); }
  function capOff(I) { return 0.07 * (I.s - 2); }
  function capT(I, u) { var v = (u - capOff(I)) / 0.84, q = 1 - Math.pow(Math.abs(v), 1.35); return q > 0 ? I.d * Math.pow(q, 1.15) * (1 + 0.07 * Math.sin(v * 9 + I.s)) : 0; }
  function ix(I, u) { return I.cx + u * I.w / 2; }
  function bandPath(I, u0, u1, topOff, botOff, n) {
    n = n || 44; var top = [], bot = [];
    for (var i = 0; i <= n; i++) { var u = u0 + (u1 - u0) * i / n, r = rockH(I, u); top.push([ix(I, u), -r - topOff(u)]); bot.push([ix(I, u), -r - botOff(u)]); }
    return { d: poly(top.concat(bot.slice().reverse()), true), edge: poly(top, false) };
  }
  var GROW = 15; // regrowth layer thickness (local units) — thick enough to read at 480p
  function growT(u, j) { var a = Math.abs(u) / 0.86; return a >= 1 ? 0 : GROW * j * (1 - Math.pow(a, 6)); }

  // A flock with no islands: birds rise off whatever is beneath (e.g. the monumental heap at the reveal).
  function flock(st, o) { return islands(st, Object.assign({}, o, { flockOnly: true, birds: 0 })); }
  function islands(st, o) {
    o = o || {};
    var K = 5, view = o.view || "close", state = o.state || "mystery", maxGrow = o.layers || 3;
    return mk(st, "islands", o, 860, function (ob, art) {
      var seed = o.seed || 11, r = Kit.rng(seed), far = view === "far";
      var P2 = ob.parts; P2.islands = [];
      ob.strataCount = (state === "mystery" || state === "revealed") ? K : 0;
      ob.grown = state === "regrowth" ? (o.grown != null ? o.grown : 1) : 0;
      var glowG = S("g", { opacity: ob.strataCount >= K ? (far ? 0.55 : 0.28) : 0 }, art);
      var islG = [];
      (o.flockOnly ? [] : ISL).forEach(function (I, i) {
        var g = S("g", { class: "wg-island" }, art), it = { g: g, strata: [], regrow: [], edges: [] };
        // rock
        var pts = [[ix(I, -1), 8]];
        for (var k = 0; k <= 60; k++) { var u = -1 + 2 * k / 60; pts.push([ix(I, u), -rockH(I, u)]); }
        pts.push([ix(I, 1), 8]);
        var rp = poly(pts, true);
        it.rock = S("path", { d: rp, fill: Kit.paperFill(art, far ? P.rockFar : P.rock), filter: Kit.filter(art, "piece") }, g);
        it.grey = S("path", { d: rp, fill: Kit.paperFill(art, P.rockGrey), filter: Kit.filter(art, "piece"), opacity: ob.strataCount ? 0 : 1 }, g);
        if (!far) { // cliff strata lines (close view)
          var lines = [0.3, 0.55, 0.78].map(function (fr) { var q = []; for (var k2 = 0; k2 <= 30; k2++) { var u2 = -0.93 + 1.86 * k2 / 30; q.push([ix(I, u2), -rockH(I, u2) * fr]); } return poly(q, false); }).join(" ");
          S("path", { d: lines, fill: "none", stroke: P.rockDark, "stroke-width": 2, opacity: 0.55 }, g);
          // surf at the waterline
          S("path", { d: "M" + f2(ix(I, -1.06)) + ",4 Q" + f2(ix(I, -0.5)) + ",-3 " + f2(ix(I, 0)) + ",4 T" + f2(ix(I, 1.06)) + ",4", fill: "none", stroke: P.surf, "stroke-width": 3, opacity: 0.7 }, g);
        }
        // glow under the caps (the "snow" gleam)
        var cr = [capOff(I) - 0.84, capOff(I) + 0.84];
        S("path", { d: bandPath(I, cr[0], cr[1], function (u) { return capT(I, u) + 4; }, function () { return 0; }).d, fill: P.goldCore, filter: Kit.filter(art, "glow") }, glowG);
        // regrowth layers (hidden until addLayer)
        for (var j = 0; j < maxGrow; j++) {
          var bp = bandPath(I, -0.86, 0.86, (function (jj) { return function (u) { return growT(u, jj + 1); }; })(j), (function (jj) { return function (u) { return growT(u, jj); }; })(j));
          var rg = S("g", { opacity: j < ob.grown ? 1 : 0 }, g);
          S("path", { d: bp.d, fill: Kit.paperFill(art, P.chalk), filter: Kit.filter(art, "piece") }, rg);
          var fl = S("path", { d: bp.edge, fill: "none", stroke: P.goldCore, "stroke-width": 8, opacity: 0, filter: Kit.filter(art, "glow") }, rg);
          S("path", { d: bp.edge, fill: "none", stroke: P.goldBright, "stroke-width": 3.5, "stroke-linecap": "round" }, rg);
          it.regrow.push({ g: rg, flash: fl });
        }
        // guano cap in K strata (white, faint gold edge on each)
        for (var k3 = 0; k3 < K; k3++) {
          var sp = bandPath(I, cr[0], cr[1], (function (kk) { return function (u) { return capT(I, u) * (kk + 1) / K; }; })(k3), (function (kk) { return function (u) { return capT(I, u) * kk / K; }; })(k3));
          var sg = S("g", { opacity: k3 < ob.strataCount ? 1 : 0 }, g);
          S("path", { d: sp.d, fill: Kit.paperFill(art, k3 % 2 ? P.chalkShade : P.chalk), filter: Kit.filter(art, "piece") }, sg);
          var ed = S("path", { d: sp.edge, fill: "none", stroke: P.gold, "stroke-width": k3 === K - 1 ? 2.6 : 1.6, opacity: far ? (k3 === K - 1 ? 0.6 : 0) : (k3 === K - 1 ? 0.8 : 0.28) }, sg);
          it.strata.push(sg); it.edges.push(ed);
        }
        // standing birds: on the cap top, and on the bare rock (for settle)
        var nb = far ? 0 : Math.round((o.birds != null ? o.birds : 48) * I.w / 772);
        it.birdsCap = S("g", { filter: Kit.filter(art, "piece") }, g); it.birdsRock = S("g", { filter: Kit.filter(art, "piece") }, g);
        it.capBirds = []; it.rockBirds = [];
        for (var b = 0; b < nb; b++) {
          var ub = lerp(cr[0] * 0.86 + capOff(I) * 0.14, cr[1] * 0.86 + capOff(I) * 0.14, r()), flip = r() < 0.5 ? -1 : 1, bs = 0.9 + r() * 0.35;
          var yb = -rockH(I, ub) - capT(I, ub) + 1;
          var e1 = S("g", { transform: "translate(" + f2(ix(I, ub)) + "," + f2(yb) + ") scale(" + f2(bs * flip) + "," + f2(bs) + ")", opacity: state === "revealed" ? 1 : 0 }, it.birdsCap);
          draw(e1, birdPieces());
          it.capBirds.push({ el: e1, x: ix(I, ub), y: yb - 8 });
          var ur = lerp(-0.8, 0.8, r()), yr = -rockH(I, ur) - growT(ur, Math.max(1, ob.grown || maxGrow)) + 1;
          var e2 = S("g", { transform: "translate(" + f2(ix(I, ur)) + "," + f2(yr) + ") scale(" + f2(bs * flip) + "," + f2(bs) + ")", opacity: 0 }, it.birdsRock);
          draw(e2, birdPieces());
          it.rockBirds.push({ el: e2, x: ix(I, ur), y: yr - 8 });
        }
        P2.islands.push(it); islG.push(g);
      });
      P2.glow = glowG;

      // ---- flying birds: one schedule, evaluated at absolute time, so seeking in any order is exact
      var nf = far ? 0 : (o.flyers != null ? o.flyers : 26);
      var flyG = S("g", { class: "wg-flyers", filter: Kit.filter(art, "pinlift") }, art); P2.flyers = flyG;
      var fl = [], segs = [];
      var allCap = [], allRock = [];
      P2.islands.forEach(function (it) { allCap = allCap.concat(it.capBirds); allRock = allRock.concat(it.rockBirds); });
      for (var f = 0; f < nf; f++) {
        var el = S("path", { d: WING_A, fill: "none", stroke: col(o.flyColor || P.flyer), "stroke-width": 2.6, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0 }, flyG);
        var home = allCap.length ? allCap[Math.floor(r() * allCap.length)] : { x: lerp(-430, 430, r()), y: -10 - r() * 60 };
        var rest = allRock.length ? allRock[f % allRock.length] : home;
        fl.push({ el: el, s: 0.9 + r() * 0.9, ph: r() * 6.283, d: r(), home: home, rest: rest,
          sky: { x: home.x + (r() - 0.5) * 360, y: -220 - r() * 260 } });
      }
      function hover(i, t) { var q = fl[i]; return [16 * Math.sin(0.9 * t + q.ph), 7 * Math.sin(1.3 * t + q.ph * 1.7)]; }
      function evalSeg(sg, i, s) { // returns [x, y, opacity]
        var q = fl[i], dl = q.d * sg.spread, mv = Math.max(0.3, sg.dur * sg.move);
        var e = clamp((s - dl) / mv, 0, 1), from = sg.from[i], to = sg.to[i], ee = easeInOut(e);
        var h = hover(i, sg.t0 + s), hx = h[0] * (sg.kind === "rise" ? ee : 1 - ee), hy = h[1] * (sg.kind === "rise" ? ee : 1 - ee);
        var x = lerp(from[0], to[0], ee) + hx, y = lerp(from[1], to[1], ee) + hy - Math.sin(ee * Math.PI) * (sg.kind === "land" ? 30 : 0);
        var op = sg.kind === "rise" ? (s >= dl ? 1 : from[2]) : (e >= 1 ? 0 : (from[2] ? 1 : clamp((s - dl) / 0.25, 0, 1)));
        return [x, y, op];
      }
      function render(t) {
        var sg = null; for (var k = 0; k < segs.length; k++) if (segs[k].t0 <= t) sg = segs[k];
        if (!sg) return;
        var s = clamp(t - sg.t0, 0, sg.dur);
        for (var i = 0; i < fl.length; i++) {
          var v = evalSeg(sg, i, s), q = fl[i];
          q.el.setAttribute("transform", "translate(" + f2(v[0]) + "," + f2(v[1]) + ") scale(" + f2(q.s) + ")");
          q.el.setAttribute("opacity", v[2]);
          q.el.setAttribute("d", (Math.floor((sg.t0 + s) * 7 + i * 0.5) % 2) ? WING_B : WING_A);
        }
      }
      function endState(sg) { return fl.map(function (q, i) { return evalSeg(sg, i, sg.dur); }); }
      function addSeg(tl, kind, t, dur, toFn, opts) {
        var prev = segs.length ? endState(segs[segs.length - 1]) : null;
        var sg = { kind: kind, t0: t, dur: dur, move: (opts && opts.move) || (kind === "rise" ? 0.45 : 0.7), spread: Math.min(dur * 0.35, 1.4) };
        sg.from = fl.map(function (q, i) { return prev ? prev[i] : (kind === "rise" ? [q.home.x, q.home.y, 0] : [q.sky.x, q.sky.y, 0]); });
        sg.to = fl.map(function (q, i) { return toFn(q, i); });
        segs.push(sg);
        var px = { s: 0 };
        tl.fromTo(px, { s: 0 }, { s: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { render(t + px.s); } }, t);
        return sg;
      }

      // ---- API
      // Standing birds land on the caps (the reveal). Revealed state only.
      ob.reveal = function (tl, t, dur) {
        dur = dur || 0.9; var all = []; P2.islands.forEach(function (it) { all = all.concat(it.capBirds); });
        all.forEach(function (b, i) { tl.fromTo(b.el, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none", immediateRender: false }, t + Kit.hash2(seed, i) * dur); });
        return ob;
      };
      // Flock rises off the islands and circles until t + dur (birds keep circling for the whole dur).
      ob.fly = function (tl, t, dur, fo) { addSeg(tl, "rise", t, dur || 6, function (q) { return [q.sky.x, q.sky.y, 1]; }, fo); return ob; };
      // Flock comes down and settles on the bare rock / regrowth layers (6c).
      ob.settle = function (tl, t, dur) {
        dur = dur || 3; var sg = addSeg(tl, "land", t, dur, function (q) { return [q.rest.x, q.rest.y, 0]; });
        var mv = Math.max(0.3, dur * sg.move), done = {};
        fl.forEach(function (q, i) {
          var b = q.rest; if (done[b.el.__id = b.el.__id || uid("b")]) return; done[b.el.__id] = 1;
          tl.fromTo(b.el, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none", immediateRender: false }, t + q.d * sg.spread + mv - 0.05);
        });
        return ob;
      };
      // Strip the caps layer by layer (top first) down to `to` layers (0 = bare grey rock).
      ob.strip = function (tl, t, dur, so) {
        var to = so && so.to != null ? so.to : 0, from = ob.strataCount; if (to >= from) return ob;
        dur = dur || 2.4; var n = from - to, step = dur / n;
        if (from === K) P2.islands.forEach(function (it, i) { tl.to(it.birdsCap, { opacity: 0, duration: 0.4, ease: "power1.in" }, t); });
        for (var k = from - 1, m = 0; k >= to; k--, m++) {
          var layer = P2.islands.map(function (it) { return it.strata[k]; });
          tl.fromTo(layer, { opacity: 1, y: 0 }, { opacity: 0, y: -10, duration: Math.min(0.5, step * 0.9), ease: "power2.in", immediateRender: false }, t + m * step);
        }
        tl.to(glowG, { opacity: 0, duration: Math.min(0.6, dur), ease: "power1.in" }, t);
        if (to === 0) tl.fromTo(P2.islands.map(function (it) { return it.grey; }), { opacity: 0 }, { opacity: 1, duration: Math.max(0.4, dur * 0.4), ease: "power1.inOut", immediateRender: false }, t + dur * 0.6);
        ob.strataCount = to;
        return ob;
      };
      // Add the next thin white-gold regrowth layer on all three rocks (6c "one layer, then two, then three").
      ob.addLayer = function (tl, t) {
        var j = ob.grown; if (j >= maxGrow) return ob;
        P2.islands.forEach(function (it) {
          var L = it.regrow[j];
          tl.fromTo(L.g, { opacity: 0, scaleY: 0.2, transformOrigin: "50% 100%" }, { opacity: 1, scaleY: 1, transformOrigin: "50% 100%", duration: 0.45, ease: "power2.out", immediateRender: false }, t);
          tl.fromTo(L.flash, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, t + 0.15);
          tl.to(L.flash, { opacity: 0.35, duration: 1.2, ease: "power1.inOut" }, t + 0.45);
        });
        ob.grown = j + 1; return ob;
      };
      // Soft gleam on the caps (the "snowy peaks" glint); life during holds. Ends where it started.
      ob.gleam = function (tl, t, dur, to) {
        dur = dur || 3; var base = far ? 0.55 : 0.28;
        tl.to(glowG, { opacity: to || 0.85, duration: dur / 2, ease: "sine.inOut" }, t);
        tl.to(glowG, { opacity: ob.strataCount >= K ? base : 0, duration: dur / 2, ease: "sine.inOut" }, t + dur / 2);
        return ob;
      };
      ob.island = function (i) { return P2.islands[i]; };
    });
  }

  // ------------------------------------------------------------------ GUANO HEAP / MOUNTAIN
  function heap(st, o) {
    o = o || {};
    var K = o.layers || 8;
    return mk(st, "heap", o, 1000, function (ob, art) {
      var seed = o.seed || 5, r = Kit.rng(seed), H = o.height || 560, n = 70;
      function prof(u) { var a = Math.abs(u - 0.06 * Math.sign(u)); return H * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u), 1.7)), 1.15) * (1 + 0.045 * Math.sin(u * 7 + seed) + 0.025 * Math.sin(u * 19 + seed * 2)); }
      ob.shown = o.shown != null ? o.shown : K;
      if (o.ground !== false) {
        var gc = o.ground === "sand" ? P.sandDark : P.rockDark;
        draw(art, [{ d: "M-540,2 C-300,-10 300,-10 540,2 L540,30 L-540,30Z", fill: gc }]);
      }
      var glow = S("path", { d: "", fill: P.goldCore, filter: Kit.filter(art, "glow"), opacity: ob.shown >= K ? 0.3 : 0 }, art);
      var gp = []; for (var i0 = 0; i0 <= n; i0++) { var u0 = -1 + 2 * i0 / n; gp.push([u0 * 500, -prof(u0) - 6]); }
      glow.setAttribute("d", poly([[-500, 4]].concat(gp, [[500, 4]]), true));
      ob.parts.glow = glow; ob.parts.strata = [];
      function level(u, k) { return H * k / K * (1 + 0.035 * Math.sin(u * 5 + k * 1.3)); }
      for (var k = 0; k < K; k++) {
        var top = [], bot = [];
        for (var i = 0; i <= n; i++) { var u = -1 + 2 * i / n, p = prof(u); top.push([u * 500, -Math.min(p, level(u, k + 1))]); bot.push([u * 500, -Math.min(p, level(u, k))]); }
        var g = S("g", { opacity: k < ob.shown ? 1 : 0 }, art);
        S("path", { d: poly(top.concat(bot.slice().reverse()), true), fill: Kit.paperFill(art, k % 2 ? P.chalkShade : P.chalk), filter: Kit.filter(art, "piece") }, g);
        S("path", { d: poly(top, false), fill: "none", stroke: P.gold, "stroke-width": k === K - 1 ? 3.2 : 2.4, opacity: k === K - 1 ? 0.9 : 0.6, "stroke-linecap": "round" }, g);
        ob.parts.strata.push(g);
      }
      // gold N tokens packed in the heap (nitrogen code); each sits in its stratum and leaves with it
      var nt = o.tokens || 0, placed = []; ob.parts.tokens = [];
      for (var t = 0; t < nt; t++) {
        var kk, uu, lo, hi, tries = 0, ok;
        do {
          kk = Math.floor(r() * Math.min(K, 6)); uu = (r() - 0.5) * 1.1; var pp = prof(uu);
          lo = level(uu, kk); hi = Math.min(pp, level(uu, kk + 1)); if (hi - lo < 30) { kk = 0; lo = 0; hi = Math.min(pp, level(uu, 1)); }
          ok = placed.every(function (q) { return Math.hypot(q[0] - uu * 500, q[1] + (lo + hi) / 2) > 80; });
        } while (!ok && ++tries < 30);
        placed.push([uu * 500, -(lo + hi) / 2]);
        var s = slot(ob.parts.strata[kk], uu * 500, -(lo + hi) / 2, (o.tokenSize || 48) / 56);
        draw(s.g, nTokenPieces(28)); ob.parts.tokens.push(s);
      }
      ob.shrink = function (tl, t, dur, so) {
        var to = so && so.to != null ? so.to : 0, from = ob.shown; if (to >= from) return ob;
        dur = dur || 3; var step = dur / (from - to);
        for (var k2 = from - 1, m = 0; k2 >= to; k2--, m++)
          tl.fromTo(ob.parts.strata[k2], { opacity: 1, y: 0 }, { opacity: 0, y: -14, duration: Math.min(0.55, step * 0.9), ease: "power2.in", immediateRender: false }, t + m * step);
        tl.to(glow, { opacity: 0, duration: Math.min(0.6, dur), ease: "power1.in" }, t);
        ob.shown = to; return ob;
      };
      ob.grow = function (tl, t, dur, go) {
        var to = go && go.to != null ? go.to : K, from = ob.shown; if (to <= from) return ob;
        dur = dur || 3; var step = dur / (to - from);
        for (var k3 = from, m2 = 0; k3 < to; k3++, m2++)
          tl.fromTo(ob.parts.strata[k3], { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: Math.min(0.5, step * 0.9), ease: "back.out(1.2)", immediateRender: false }, t + m2 * step);
        ob.shown = to; return ob;
      };
      ob.gleam = function (tl, t, dur) { dur = dur || 3; tl.to(glow, { opacity: 0.8, duration: dur / 2, ease: "sine.inOut" }, t); tl.to(glow, { opacity: ob.shown >= K ? 0.3 : 0, duration: dur / 2, ease: "sine.inOut" }, t + dur / 2); return ob; };
    });
  }

  // ------------------------------------------------------------------ GAUGES (Peru's budget, Norway's fund)
  var GEO = {
    full: { tw: 88, th: 440, cw: 360, ch: 540, tx: 30, ticks: true, vsize: 76, vy: 350, sy: 396, ty: -316, nominal: 800 },
    mini: { tw: 60, th: 200, cw: 150, ch: 262, tx: 0, ticks: false, vsize: 52, vy: 190, sy: 228, ty: -172, nominal: 450 }
  };
  function gauge(st, o) {
    o = o || {};
    var G = GEO[o.mini ? "mini" : "full"], kind = o.kind || "peru";
    var title = o.title || (kind === "norway" ? ["NORWAY'S", "OIL FUND"] : ["GUANO SHARE OF", "PERU'S BUDGET"]);
    if (typeof title === "string") title = [title];
    var dark = !!o.onDark, inkC = dark ? P.inkLight : P.ink, redC = dark ? P.coral : P.red;
    return mk(st, "gauge", o, G.nominal, function (ob, art) {
      var cx = G.tx, ix0 = cx - G.tw / 2 + 8, iw = G.tw - 16, iy0 = -G.th / 2 + 8, ih = G.th - 16, bottom = iy0 + ih;
      // title (tracked mono, >= 30 px)
      ob.parts.title = title.map(function (line, i) {
        var tt = S("text", { x: 0, y: G.ty - (title.length - 1 - i) * 38, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-size": 30, "font-weight": 600, "letter-spacing": "0.1em", fill: inkC }, art);
        tt.textContent = line; return tt;
      });
      // card + tube
      draw(art, [
        { rect: [-G.cw / 2, -G.ch / 2, G.cw, G.ch, 10], fill: P.card, filter: "cut", name: "card" },
        { rect: [cx - G.tw / 2, -G.th / 2, G.tw, G.th, G.tw / 2], fill: P.tube, name: "tube" }
      ], ob.parts);
      var cid = uid("gclip"), cp = S("clipPath", { id: cid }, art);
      S("rect", { x: ix0, y: iy0, width: iw, height: ih, rx: iw / 2 }, cp);
      var fg = S("g", { "clip-path": "url(#" + cid + ")" }, art);
      var gold = S("rect", { x: ix0, y: bottom, width: iw, height: 0, fill: Kit.paperFill(art, P.gold) }, fg);
      var grey = S("rect", { x: ix0, y: bottom, width: iw, height: 0, fill: Kit.paperFill(art, P.interest) }, fg);
      var shine = S("rect", { x: ix0, y: bottom, width: 0, height: 0, fill: P.goldCore, opacity: 0.55 }, fg); // bright top edge of the fill
      S("path", { d: "M" + (cx - G.tw / 2 + 16) + "," + (-G.th / 2 + G.tw / 2) + " L" + (cx - G.tw / 2 + 16) + "," + (G.th / 2 - G.tw / 2), stroke: "#FFFFFF", "stroke-width": 4, opacity: 0.22, "stroke-linecap": "round" }, art);
      ob.parts.gold = gold; ob.parts.grey = grey;
      // ticks: 0 / 50 / 100 % only, 30 px (full gauge only; the mini gauge has none)
      var tk = S("g", null, art); ob.parts.ticks = tk;
      if (G.ticks && o.ticks !== false) [[0, "0%"], [0.5, "50%"], [1, "100%"]].forEach(function (q) {
        var yy = bottom - q[0] * ih;
        S("path", { d: "M" + (cx - G.tw / 2 - 20) + "," + f2(yy) + " L" + (cx - G.tw / 2 - 6) + "," + f2(yy), stroke: P.ink, "stroke-width": 3, "stroke-linecap": "round" }, tk);
        var tt = S("text", { x: cx - G.tw / 2 - 28, y: f2(yy + 10), "text-anchor": "end", "font-family": "IBM Plex Mono", "font-size": 30, "font-weight": 600, fill: P.ink }, tk);
        tt.textContent = q[1];
      });
      // value + sub line
      var val = S("text", { x: 0, y: G.vy, "text-anchor": "middle", "font-family": "Newsreader", "font-size": G.vsize, "font-weight": 700, fill: inkC }, art);
      var sub = S("text", { x: 0, y: G.sy, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-size": 30, "font-weight": 600, "letter-spacing": "0.08em", fill: dark ? "#B9C2C9" : P.ink2 }, art);
      ob.parts.value = val; ob.parts.sub = sub;
      var state = { pct: o.value || 0, grey: 0 }, txt = { v: o.text || "", s: o.sub || "" };
      val.textContent = txt.v; sub.textContent = txt.s;
      function redraw() {
        var h = state.pct * ih;
        gold.setAttribute("y", f2(bottom - h)); gold.setAttribute("height", f2(h));
        grey.setAttribute("y", f2(bottom - h)); grey.setAttribute("height", f2(h * state.grey));
        shine.setAttribute("y", f2(bottom - h)); shine.setAttribute("height", h > 2 ? 3 : 0); shine.setAttribute("width", iw);
        shine.setAttribute("fill", state.grey > 0.02 ? "#B4B1AA" : P.goldCore);
      }
      redraw();
      ob.setNow = function (pct, text, subText) {
        state.pct = pct; redraw();
        if (text != null) { txt.v = text; val.textContent = text; }
        if (subText != null) { txt.s = subText; sub.textContent = subText; }
        return ob;
      };
      ob.setText = function (tl, t, text, subText) {
        if (text != null) { swapText(tl, t, val, text, txt.v); txt.v = text; }
        if (subText != null) { swapText(tl, t, sub, subText, txt.s); txt.s = subText; }
        return ob;
      };
      // Fill (or drain) to pct (0..1) over dur; the readout changes as the fill arrives.
      ob.fill = function (tl, t, pct, dur, fo) {
        dur = dur == null ? 1.2 : dur; var px = { v: state.pct };
        tl.fromTo(px, { v: state.pct }, { v: pct, duration: dur, ease: "power2.inOut", immediateRender: false, onUpdate: function () { state.pct = px.v; redraw(); } }, t);
        state.pct = pct;
        if (fo) ob.setText(tl, t + Math.max(0, dur - 0.25), fo.text, fo.sub);
        return ob;
      };
      ob.drain = function (tl, t, dur, fo) { return ob.fill(tl, t, 0, dur == null ? 1.6 : dur, fo); };
      // The gold turns grey from the top down, with a "→ INTEREST" label beside the tube.
      var intLab = S("text", { x: G.cw / 2 + 22, y: 0, "font-family": "IBM Plex Mono", "font-size": o.mini ? 30 : 36, "font-weight": 700, "letter-spacing": "0.08em", fill: redC, opacity: 0 }, art);
      intLab.textContent = o.interestText || "→ INTEREST"; ob.parts.interest = intLab;
      ob.toInterest = function (tl, t, dur, io) {
        dur = dur || 1.6; var px = { v: state.grey };
        intLab.setAttribute("y", f2(bottom - state.pct * ih + 46));
        tl.fromTo(px, { v: state.grey }, { v: (io && io.to != null) ? io.to : 1, duration: dur, ease: "power1.inOut", immediateRender: false, onUpdate: function () { state.grey = px.v; redraw(); } }, t);
        state.grey = (io && io.to != null) ? io.to : 1;
        tl.fromTo(intLab, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.4, ease: "power2.out", immediateRender: false }, t + 0.2);
        return ob;
      };
      // DEFAULT · 1876 stamp, seated across the middle of the drained card (the tick labels clear first).
      var stw = 0, stG = S("g", { transform: "translate(0," + (o.mini ? 0 : -20) + ") rotate(-7)" }, art), stI = S("g", { opacity: 0 }, stG);
      ob.stamp = function (tl, t, so) {
        var text = (so && so.text) || "DEFAULT · 1876", fs = o.mini ? 30 : 46;
        stw = text.length * fs * 0.66 + 44;
        if (!stI.firstChild) {
          S("rect", { x: -stw / 2, y: -fs * 0.95, width: stw, height: fs * 1.9, rx: 10, fill: P.ivory, opacity: 0.94 }, stI);
          S("rect", { x: -stw / 2 + 6, y: -fs * 0.95 + 6, width: stw - 12, height: fs * 1.9 - 12, rx: 7, fill: "none", stroke: P.red, "stroke-width": o.mini ? 4 : 6, filter: Kit.filter(art, "rough") }, stI);
          var tx = S("text", { x: 0, y: fs * 0.36, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-size": fs, "font-weight": 700, "letter-spacing": "0.08em", fill: P.red, filter: Kit.filter(art, "rough") }, stI);
          tx.textContent = text;
        }
        tl.to(tk, { opacity: 0, duration: 0.2, ease: "power1.in" }, t - 0.25);
        tl.to(intLab, { opacity: 0, duration: 0.2, ease: "power1.in" }, t - 0.25);
        tl.fromTo(stI, { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 0.97, svgOrigin: "0 0", duration: 0.14, ease: "power3.in", immediateRender: false }, t);
        tl.to(stI, { scale: 1, svgOrigin: "0 0", duration: 0.14, ease: "power2.out" }, t + 0.14);
        ob.parts.stamp = stI; return ob;
      };
      // Padlock drops onto the top of the tube (Norway, 2001).
      var lockW = S("g", { transform: "translate(" + cx + "," + (-G.th / 2 + (o.mini ? 22 : 36)) + ") scale(" + (o.mini ? 0.6 : 1) + ")" }, art), lockI = S("g", { opacity: 0 }, lockW);
      draw(lockI, [
        { d: "M-26,-40 L-26,-62 C-26,-96 26,-96 26,-62 L26,-40", stroke: P.steelDark, sw: 12, name: "shackle" },
        { rect: [-42, -46, 84, 62, 8], fill: P.steel },
        { rect: [-42, -46, 84, 10, 4], fill: P.steelLight, flat: true },
        { d: "M0,-24 m-7,0 a7,7 0 1,0 14,0 a7,7 0 1,0 -14,0 M-3,-20 L-5,0 L5,0 L3,-20Z", fill: P.ink, solid: true, flat: true }
      ]);
      ob.parts.lock = lockI;
      ob.lock = function (tl, t) {
        tl.fromTo(lockI, { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.32, ease: "power2.in", immediateRender: false }, t);
        tl.fromTo(lockI, { y: 0 }, { y: -4, duration: 0.09, ease: "power1.out", yoyo: true, repeat: 1, immediateRender: false }, t + 0.32);
        return ob;
      };
      // A thin gold trickle runs off the top lip while the column stays intact (the ≈3% spend rule).
      var x1 = cx + G.tw / 2 - 10, y1 = -G.th / 2 + 6, x2 = G.cw / 2 + 34;
      var trG = S("g", { opacity: 0 }, art);
      var trD = "M" + x1 + "," + y1 + " C" + (x1 + 30) + "," + (y1 - 40) + " " + (x2 - 6) + "," + (y1 - 30) + " " + x2 + "," + (y1 + 10) + " L" + x2 + "," + (G.ch / 2 - 10);
      S("path", { d: trD, fill: "none", stroke: P.goldDeep, "stroke-width": 7, "stroke-linecap": "round", opacity: 0.35 }, trG);
      var trF = S("path", { d: trD, fill: "none", stroke: P.goldBright, "stroke-width": 5, "stroke-linecap": "round", "stroke-dasharray": "4 14" }, trG);
      S("ellipse", { cx: x2, cy: G.ch / 2 - 4, rx: 22, ry: 6, fill: P.gold }, trG);
      var trL = null;
      if (o.trickleLabel) { trL = S("text", { x: x2 + 22, y: f2(y1 + 30), "font-family": "IBM Plex Mono", "font-size": 32, "font-weight": 700, fill: inkC }, trG); trL.textContent = o.trickleLabel; }
      ob.parts.trickle = trG;
      ob.trickle = function (tl, t, dur) {
        dur = dur || 6; var px = { v: 0 };
        tl.fromTo(trG, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, t);
        tl.fromTo(px, { v: 0 }, { v: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { trF.setAttribute("stroke-dashoffset", f2(-px.v * 44)); } }, t);
        return ob;
      };
    });
  }

  // ------------------------------------------------------------------ MALTHUS'S TWO ROWS
  function loafPieces() {
    return [
      { d: "M-40,14 C-46,-18 -22,-36 0,-36 C22,-36 46,-18 40,14 C26,19 -26,19 -40,14Z", fill: P.loaf },
      { d: "M-30,-12 C-22,-28 22,-28 30,-12 C16,-21 -16,-21 -30,-12Z", fill: P.loafLight, flat: true },
      { d: "M-20,-4 L-10,-20 M-2,-2 L8,-20 M16,-2 L24,-16", stroke: P.loafDark, sw: 3.5, flat: true }
    ];
  }
  function malthus(st, o) {
    o = o || {};
    var MAX = o.max || 32, gap = o.gap || 84;
    // perRow: people wrap into a second row above the first. smooth: count and new pieces fade in together, no drop.
    var perRow = o.perRow || MAX, SM = o.smooth ? { duration: 0.4, ease: "power2.out", immediateRender: false } : null;
    return mk(st, "malthus", o, 900, function (ob, art) {
      var tn = o.tone || "dark", inkC = tn === "light" ? P.inkLight : P.ink;
      ob.people = []; ob.loaves = [];
      var pg = S("g", { filter: Kit.filter(art, "piece") }, art), lg = S("g", { filter: Kit.filter(art, "piece") }, art);
      var counts = [1, 2, 4, 8, 16, 32];
      var pStep = o.peopleStep != null ? o.peopleStep : -1, lN = o.loafCount != null ? o.loafCount : 0;
      for (var i = 0; i < MAX; i++) {
        var s = slot(pg, 40 + (i % perRow) * gap, -Math.floor(i / perRow) * 112, 0.78); draw(s.g, personPieces("stand", tn).map(function (q) { return Object.assign({ flat: true }, q); }));
        s.wrap.setAttribute("opacity", pStep >= 0 && i < counts[pStep] ? 1 : 0); ob.people.push(s);
        var l = slot(lg, 40 + i * gap, 178, o.loafScale || 0.95); draw(l.g, loafPieces().map(function (q) { return Object.assign({ flat: true }, q); }));
        l.wrap.setAttribute("opacity", i < lN ? 1 : 0); ob.loaves.push(l);
      }
      function numText(x, y, txt0, colr) { var t = S("text", { x: x, y: y, "text-anchor": "end", "font-family": "Newsreader", "font-size": 92, "font-weight": 700, fill: colr }, art); t.textContent = txt0; return t; }
      var pNum = numText(-40, -14, pStep >= 0 ? String(counts[pStep]) : "", inkC), lNum = numText(-40, 178, lN ? String(lN) : "", tn === "light" ? P.loafLight : P.loafDark);
      if (o.labels !== false) {
        [["PEOPLE", 30, inkC], ["FOOD", 214, inkC]].forEach(function (q) { var t = S("text", { x: -40, y: q[1], "text-anchor": "end", "font-family": "IBM Plex Mono", "font-size": 30, "font-weight": 600, "letter-spacing": "0.12em", fill: q[2] }, art); t.textContent = q[0]; });
      }
      ob.parts.peopleNum = pNum; ob.parts.loafNum = lNum;
      var cur = { p: pStep >= 0 ? counts[pStep] : 0, l: lN, pt: pNum.textContent, lt: lNum.textContent };
      // smooth count: each value is its own text, so the old one fades out as the new one fades in (never a dip to blank)
      function fadeNum(tl, t, key, x, y, c, first, val) {
        var old = ob.parts[key], nw = numText(x, y, val, c);
        nw.setAttribute("opacity", 0);
        tl.fromTo(nw, { opacity: 0 }, Object.assign({ opacity: 1 }, SM), t);
        if (first) tl.fromTo(old, { opacity: 1 }, Object.assign({}, SM, { opacity: 0, duration: 0.2 }), t);
        ob.parts[key] = nw;
      }
      function fadeIn(tl, t, list, from, to) {
        for (var i = from; i < Math.min(to, MAX); i++) tl.fromTo(list[i].wrap, { opacity: 0 }, Object.assign({ opacity: 1 }, SM), t);
      }
      function showPeople(tl, t, n, stagger) {
        for (var i = cur.p; i < Math.min(n, MAX); i++) {
          var at = t + (i - cur.p) * stagger;
          tl.fromTo(ob.people[i].wrap, { opacity: 0 }, { opacity: 1, duration: 0.1, ease: "none", immediateRender: false }, at);
          tl.fromTo(ob.people[i].g, { y: -30 }, { y: 0, duration: 0.3, ease: "back.out(1.4)", immediateRender: false }, at);
        }
      }
      // Step i: 0 → 1 person, 1 → 2, 2 → 4, 3 → 8, 4 → 16, 5 → 32 (land each on its spoken word).
      ob.peopleStep = function (tl, t, i) {
        var n = counts[i]; if (n <= cur.p) return ob;
        if (SM) { fadeIn(tl, t, ob.people, cur.p, n); fadeNum(tl, t, "peopleNum", -40, -14, inkC, cur.p, String(n)); cur.pt = String(n); cur.p = n; return ob; }
        showPeople(tl, t, n, Math.min(0.06, 0.4 / Math.max(1, n - cur.p)));
        swapText(tl, t, pNum, String(n), cur.pt); cur.pt = String(n); cur.p = n; return ob;
      };
      // Loaves: add one at a time (n = 1..). For 5b's catch-up, call with a larger n.
      ob.loafTo = function (tl, t, n, stagger) {
        n = Math.min(n, MAX); if (n <= cur.l) return ob;
        if (SM) { fadeIn(tl, t, ob.loaves, cur.l, n); fadeNum(tl, t, "loafNum", -40, 178, tn === "light" ? P.loafLight : P.loafDark, cur.l, String(n)); cur.lt = String(n); cur.l = n; return ob; }
        for (var i = cur.l; i < n; i++) {
          var at = t + (i - cur.l) * (stagger || 0.06);
          tl.fromTo(ob.loaves[i].wrap, { opacity: 0 }, { opacity: 1, duration: 0.1, ease: "none", immediateRender: false }, at);
          tl.fromTo(ob.loaves[i].g, { y: -30 }, { y: 0, duration: 0.3, ease: "back.out(1.4)", immediateRender: false }, at);
        }
        swapText(tl, t, lNum, String(n), cur.lt); cur.lt = String(n); cur.l = n; return ob;
      };
      // "More mouths than bread": the people row keeps doubling, 16 then 32, and runs past the frame edge.
      ob.runOff = function (tl, t, dur) { dur = dur || 1.2; ob.peopleStep(tl, t, 4); ob.peopleStep(tl, t + dur * 0.5, 5); return ob; };
    });
  }

  // ------------------------------------------------------------------ objects
  function sackPieces(text) {
    var pcs = [
      { d: "M-50,-46 C-80,-16 -94,56 -82,86 C-72,102 72,102 82,86 C94,56 80,-16 50,-46 C30,-56 -30,-56 -50,-46Z", fill: P.burlap },
      { d: "M-40,-30 C-56,10 -60,50 -52,90 M48,-30 C58,10 60,50 54,90", stroke: P.burlapDark, sw: 6, flat: true, opacity: 0.55 },
      { d: "M-2,-46 C-4,0 -4,50 -2,98", stroke: P.burlapLine, sw: 2, flat: true, opacity: 0.5, dash: "6 6" },
      { d: "M-34,-46 C-30,-64 -22,-76 -18,-82 L18,-82 C22,-76 30,-64 34,-46 C14,-52 -14,-52 -34,-46Z", fill: P.burlapDark },
      { d: "M-24,-68 C-8,-72 8,-72 24,-68 L22,-59 C8,-63 -8,-63 -22,-59Z", fill: P.woodDark },
      { d: "M-18,-82 C-26,-98 -10,-104 0,-96 C10,-106 28,-98 18,-82Z", fill: P.burlap }
    ];
    if (text) pcs.push({ text: text, y: 46, size: 32, font: "mono", weight: 700, fill: "#4A3820", tracking: "0.04em" });
    return pcs;
  }
  function sack(st, o) { o = o || {}; return mk(st, "sack", o, 200, function (ob, art) { draw(art, sackPieces(o.text), ob.parts); }); }
  function sacks(st, o) {
    o = o || {};
    return mk(st, "sacks", o, 400, function (ob, art) {
      var rows = o.rows || [3, 2, 1], y = 0; ob.parts.sacks = [];
      rows.forEach(function (n, ri) {
        for (var i = 0; i < n; i++) { var s = slot(art, (i - (n - 1) / 2) * 140, -ri * 150, 1, (Kit.hash2(ri * 7 + i, 3) - 0.5) * 6); draw(s.g, sackPieces(o.text)); ob.parts.sacks.push(s); }
      });
    });
  }
  function ship(st, o) {
    o = o || {};
    return mk(st, "ship", o, 300, function (ob, art) {
      function sq(x, y, w, h) { var b = 7; return "M" + (x - w / 2) + "," + y + " L" + (x + w / 2) + "," + y + " C" + (x + w / 2 + b) + "," + (y + h * 0.4) + " " + (x + w / 2 + b) + "," + (y + h * 0.6) + " " + (x + w / 2) + "," + (y + h) + " L" + (x - w / 2) + "," + (y + h) + " C" + (x - w / 2 + b) + "," + (y + h * 0.6) + " " + (x - w / 2 + b) + "," + (y + h * 0.4) + " " + (x - w / 2) + "," + y + "Z"; }
      var masts = [{ x: 56, top: -116, sails: [[48, 34], [38, 26]] }, { x: 2, top: -150, sails: [[60, 40], [50, 32], [36, 22]] }, { x: -54, top: -110, sails: [[42, 30], [32, 22]] }];
      var pcs = [
        { d: "M-112,-34 L-104,-34 L-100,-50 L-70,-50 L-66,-26 L78,-26 C94,-26 104,-32 118,-44 L112,-22 C102,8 72,22 0,24 C-62,24 -98,12 -106,-8Z", fill: "#5E4129" },
        { d: "M-104,-16 C-60,-10 60,-10 112,-24 L110,-16 C60,-2 -60,-2 -102,-8Z", fill: P.ochre || "#C99A4B", flat: true },
        { d: masts.map(function (m) { return "M" + m.x + ",-26 L" + m.x + "," + (m.top - 14); }).join(" ") + " M112,-36 L160,-64", stroke: P.woodDark, sw: 3.5 },
        { d: "M116,-40 L156,-62 L96,-62Z", fill: P.ivory }
      ];
      masts.forEach(function (m) { var y = m.top; m.sails.forEach(function (s) { pcs.push({ d: sq(m.x, y, s[0], s[1]), fill: P.ivory }); y += s[1] + 4; }); });
      pcs.push({ d: "M2,-164 L2,-184 M2,-184 L30,-178 L2,-172", stroke: P.ink2, sw: 2.5, flat: true }); // plain pennant, no nation
      if (o.load) pcs.push({ d: "M-60,-26 C-48,-46 -14,-50 0,-30 C14,-50 48,-46 60,-26Z", fill: P.chalk }, { d: "M-60,-26 C-48,-46 -14,-50 0,-30 C14,-50 48,-46 60,-26", stroke: P.gold, sw: 2, flat: true });
      draw(art, pcs, ob.parts);
      // gentle rocking on the swell, stepped like stop-motion (life during holds)
      ob.bob = function (tl, t, dur, bo) {
        var px = { v: 0 }, amp = (bo && bo.deg) || 1.6, fps = (bo && bo.fps) || 8, ph = Kit.hash2(o.seed || 3, 1) * 6.28;
        tl.fromTo(px, { v: 0 }, { v: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () {
          var s = Math.floor(px.v * fps) / fps; art.setAttribute("transform", px.v >= dur ? "" : "translate(0," + f2(Math.sin(s * 1.7 + ph) * 2.5) + ") rotate(" + f2(Math.sin(s * 1.1 + ph) * amp) + ")"); } }, t);
        return ob;
      };
    });
  }
  function railway(st, o) {
    o = o || {};
    var W = o.w || 1100, H = o.h || 640;
    return mk(st, "railway", Object.assign({ nominal: 1 }, o), W, function (ob, art) {
      function X(f) { return f * W; } function Y(f) { return f * H; }
      draw(art, [
        { d: poly([[0, H], [X(0.0), Y(0.42)], [X(0.12), Y(0.3)], [X(0.24), Y(0.38)], [X(0.38), Y(0.16)], [X(0.5), Y(0.26)], [X(0.7), Y(0.12)], [X(0.84), Y(0.3)], [X(1), Y(0.2)], [W, H]], true), fill: "#7D8C99" },
        { d: poly([[0, H], [X(0.0), Y(0.7)], [X(0.18), Y(0.52)], [X(0.36), Y(0.34)], [X(0.6), Y(0.06)], [X(0.76), Y(0.3)], [X(0.9), Y(0.46)], [X(1), Y(0.56)], [W, H]], true), fill: P.stone || "#B7AD97", name: "peak" },
        { d: poly([[X(0.6), Y(0.06)], [X(0.66), Y(0.16)], [X(0.62), Y(0.2)], [X(0.68), Y(0.32)], [X(0.76), Y(0.3)]], false), stroke: "#8C836F", sw: 3, flat: true },
        { d: poly([[0, H], [X(0), Y(0.86)], [X(0.16), Y(0.76)], [X(0.32), Y(0.84)], [X(0.5), Y(0.8)], [X(0.7), Y(0.9)], [X(1), Y(0.84)], [W, H]], true), fill: "#A8916A" }
      ], ob.parts);
      var route = (o.route || [[0.04, 0.95], [0.3, 0.86], [0.16, 0.74], [0.4, 0.62], [0.26, 0.5], [0.5, 0.38], [0.38, 0.27], [0.56, 0.15], [0.6, 0.08]]).map(function (p) { return [X(p[0]), Y(p[1])]; });
      var ext = (o.extension || [[0.6, 0.08], [0.7, 0.24], [0.82, 0.4], [0.9, 0.52], [0.99, 0.66]]).map(function (p) { return [X(p[0]), Y(p[1])]; });
      function track(pts, ink) {
        var g = S("g", null, art), d = poly(pts, false);
        var mid = uid("rmask"), m = S("mask", { id: mid, maskUnits: "userSpaceOnUse", x: -50, y: -50, width: W + 100, height: H + 100 }, art);
        var mp = S("path", { d: d, fill: "none", stroke: "#fff", "stroke-width": 34, "stroke-linecap": "round", "stroke-linejoin": "round" }, m);
        var ties = S("path", { d: d, fill: "none", stroke: P.woodDark, "stroke-width": 20, "stroke-dasharray": "4 10", mask: "url(#" + mid + ")" }, g);
        var r1 = S("path", { d: d, fill: "none", stroke: col(ink), "stroke-width": 9, "stroke-linejoin": "round", "stroke-linecap": "round" }, g);
        var r2 = S("path", { d: d, fill: "none", stroke: P.ivory, "stroke-width": 2.5, "stroke-linejoin": "round", "stroke-linecap": "round" }, g);
        var L = r1.getTotalLength ? r1.getTotalLength() : 3000;
        [mp, r1, r2].forEach(function (p) { p.setAttribute("stroke-dasharray", L + " " + (L + 10)); p.setAttribute("stroke-dashoffset", L); });
        return { g: g, paths: [mp, r1, r2], L: L, at: 0, pts: pts };
      }
      var main = track(route, o.ink || P.ink), more = track(ext, o.extInk || (Kit.C.blue || "#24506C"));
      ob.parts.track = main; ob.parts.extension = more;
      function drawTo(tr, tl, t, dur, to) {
        var px = { v: tr.at };
        tl.fromTo(px, { v: tr.at }, { v: to, duration: dur, ease: "power1.inOut", immediateRender: false, onUpdate: function () { tr.paths.forEach(function (p) { p.setAttribute("stroke-dashoffset", f2(tr.L * (1 - px.v))); }); } }, t);
        tr.at = to;
      }
      ob.draw = function (tl, t, dur, d) { drawTo(main, tl, t, dur || 3, d && d.to != null ? d.to : 1); return ob; };
      ob.extend = function (tl, t, dur) { drawTo(more, tl, t, dur || 2.5, 1); return ob; };
      // the point along the main track at fraction f (for labels, the 1877 stop, a moving marker)
      ob.pointAt = function (f) { var p = main.paths[1].getPointAtLength(main.L * f); return [ob.x + p.x * ob.scale, ob.y + p.y * ob.scale]; };
      ob.summit = function () { return [ob.x + X(0.6) * ob.scale, ob.y + Y(0.06) * ob.scale]; };
    });
  }
  function iou(st, o) {
    o = o || {};
    return mk(st, "iou", o, 120, function (ob, art) {
      draw(art, [
        { rect: [-78, -46, 156, 92, 3], fill: P.ivory },
        { d: "M-60,14 L60,14 M-60,30 L40,30", stroke: P.ledgerRule, sw: 2, flat: true },
        { text: o.text || "IOU", y: 2, size: 40, weight: 700, fill: P.ink },
        { circle: [0, -40, 8], fill: P.red },
        { circle: [-2, -42, 2.5], fill: "#F2B5A8", solid: true, flat: true }
      ], ob.parts);
      // pinned in from above (a slip pushed onto the heap)
      ob.pin = function (tl, t) { Kit.place(tl, ob, t, { from: "top", dist: 50, dur: 0.4, rot: (Kit.hash2(o.seed || ob.x | 0, 2) - 0.5) * 8 }); return ob; };
    });
  }
  function nToken(st, o) { o = o || {}; return mk(st, "ntoken", o, 56, function (ob, art) { draw(art, nTokenPieces(28), ob.parts); }); }
  function n2(st, o) {
    o = o || {};
    return mk(st, "n2", o, 56, function (ob, art) {
      var a = slot(art, -33, 0), b = slot(art, 33, 0), bond = S("g", null, art);
      draw(a.g, nTokenPieces(28)); draw(b.g, nTokenPieces(28));
      draw(bond, [{ d: "M-8,-8 L8,-8 M-8,0 L8,0 M-8,8 L8,8", stroke: P.ink, sw: 3.2, flat: true }]);
      art.insertBefore(bond, a.wrap);
      ob.parts.a = a; ob.parts.b = b; ob.parts.bond = bond;
      // the pair is pulled apart (Haber): tokens move dx apart, the triple bond fades
      ob.split = function (tl, t, so) {
        var dx = (so && so.dx) || 40, dur = (so && so.dur) || 0.6;
        tl.fromTo(bond, { opacity: 1 }, { opacity: 0, duration: dur * 0.6, ease: "power1.in", immediateRender: false }, t);
        tl.fromTo(a.g, { x: 0 }, { x: -dx, duration: dur, ease: "power2.out", immediateRender: false }, t);
        tl.fromTo(b.g, { x: 0 }, { x: dx, duration: dur, ease: "power2.out", immediateRender: false }, t);
        return ob;
      };
    });
  }
  // A sky packed with locked N≡N pairs (the air, ≈78% nitrogen).
  function air(st, o) {
    o = o || {};
    var W = o.w || 900, H = o.h || 360, n = o.n || 14;
    return mk(st, "air", Object.assign({}, o), 1, function (ob, art) {
      var r = Kit.rng(o.seed || 21), cols = Math.ceil(Math.sqrt(n * W / H)), rows = Math.ceil(n / cols), sz = (o.pairSize || 56) / 56;
      ob.pairs = [];
      for (var i = 0; i < n; i++) {
        var cx = ((i % cols) + 0.5 + (r() - 0.5) * 0.5) * W / cols - W / 2, cy = (Math.floor(i / cols) + 0.5 + (r() - 0.5) * 0.4) * H / rows - H / 2;
        var p = n2(art, { x: cx, y: cy, scale: sz, rotate: (r() - 0.5) * 40, paper: false });
        p.ph = r() * 6.28; ob.pairs.push(p);
      }
      // slow drift of every pair (stepped at 10 fps; life during holds)
      ob.drift = function (tl, t, dur, amp) {
        amp = amp || 10; var px = { v: 0 };
        tl.fromTo(px, { v: 0 }, { v: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () {
          var s = Math.floor(px.v * 10) / 10;
          ob.pairs.forEach(function (p) { p.wob.setAttribute("transform", "translate(" + f2(Math.sin(s * 0.7 + p.ph) * amp) + "," + f2(Math.cos(s * 0.5 + p.ph) * amp * 0.6) + ") rotate(" + f2(Math.sin(s * 0.4 + p.ph) * 6) + ")"); });
        } }, t);
        return ob;
      };
    });
  }
  function hourglass(st, o) {
    o = o || {};
    return mk(st, "hourglass", o, 200, function (ob, art) {
      var cid1 = uid("hg"), cid2 = uid("hg");
      var up = "M-34,-86 C-34,-40 -6,-14 -4,0 L4,0 C6,-14 34,-40 34,-86Z", lo = "M-4,0 C-6,14 -34,40 -34,86 L34,86 C34,40 6,14 4,0Z";
      var c1 = S("clipPath", { id: cid1 }, art); S("path", { d: up }, c1);
      var c2 = S("clipPath", { id: cid2 }, art); S("path", { d: lo }, c2);
      draw(art, [{ d: up + lo, fill: P.glass, opacity: 0.95 }]);
      var sTop = S("rect", { x: -40, y: -86, width: 80, height: 86, fill: Kit.paperFill(art, P.wheat), "clip-path": "url(#" + cid1 + ")" }, art);
      var sBot = S("rect", { x: -40, y: 86, width: 80, height: 0, fill: Kit.paperFill(art, P.wheat), "clip-path": "url(#" + cid2 + ")" }, art);
      var stream = S("path", { d: "M0,0 L0,86", stroke: P.wheatDark, "stroke-width": 3, opacity: 0 }, art);
      draw(art, [
        { d: up + lo, stroke: P.ink2, sw: 2.5, flat: true },
        { d: "M-42,-86 L-42,86 M42,-86 L42,86", stroke: P.woodDark, sw: 6 },
        { rect: [-52, -100, 104, 16, 3], fill: P.wood },
        { rect: [-52, 84, 104, 16, 3], fill: P.wood }
      ], ob.parts);
      var lv = o.level != null ? o.level : 1;
      function set(v, running) {
        var topH = 86 * Math.sqrt(v), botH = 86 * (1 - v) * 0.62;
        sTop.setAttribute("y", f2(-topH)); sTop.setAttribute("height", f2(topH));
        sBot.setAttribute("y", f2(86 - botH)); sBot.setAttribute("height", f2(botH));
        stream.setAttribute("opacity", running && v > 0.001 ? 1 : 0); stream.setAttribute("d", "M0,0 L0," + f2(86 - botH));
      }
      set(lv, false);
      ob.setNow = function (v) { lv = v; set(v, false); return ob; };
      // sand falls from `from` (default: current level) to `to` (0 = empty top bulb) over dur
      ob.run = function (tl, t, dur, ro) {
        var to = ro && ro.to != null ? ro.to : 0, from = lv, px = { v: from };
        tl.fromTo(px, { v: from }, { v: to, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { set(px.v, px.v !== to); } }, t);
        lv = to; return ob;
      };
    });
  }
  function shovel(st, o) {
    o = o || {};
    return mk(st, "shovel", o, 200, function (ob, art) {
      draw(art, [
        { d: "M-14,-92 L-14,-102 C-14,-116 14,-116 14,-102 L14,-92", stroke: P.woodDark, sw: 7 },
        { rect: [-5, -94, 10, 136, 3], fill: P.wood },
        { rect: [-10, 36, 20, 12, 2], fill: P.steelDark },
        { d: "M-30,44 L30,44 L28,80 C22,98 -22,98 -28,80Z", fill: P.steel },
        { d: "M-26,78 C-14,70 14,70 26,78 C22,96 -22,96 -26,78Z", fill: P.chalk, flat: true }
      ], ob.parts);
    });
  }
  function seal(st, o) {
    o = o || {};
    return mk(st, "seal", o, 200, function (ob, art) {
      var pts = []; for (var i = 0; i < 96; i++) { var a = i / 96 * Math.PI * 2, rr = 96 + (i % 4 < 2 ? 4 : -2); pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); }
      draw(art, [
        { d: poly(pts, true), fill: P.parchment || "#EADFC0", filter: "cut" },
        { circle: [0, 0, 82], stroke: P.ink, sw: 3, flat: true },
        { circle: [0, 0, 72], stroke: P.ink, sw: 1.5, flat: true },
        { text: o.text || "PERU", y: 15, size: 44, weight: 700, fill: P.ink, tracking: "0.08em" }
      ], ob.parts);
    });
  }
  function derrick(st, o) {
    o = o || {};
    return mk(st, "derrick", o, 200, function (ob, art) {
      function frame(c) {
        return [
          { d: "M-46,96 L-10,-90 M46,96 L10,-90 M-10,-90 L10,-90", stroke: c, sw: 7 },
          { d: "M-39,60 L39,60 M-32,24 L32,24 M-25,-12 L25,-12 M-18,-50 L18,-50 M-39,60 L32,24 M39,60 L-32,24 M-32,24 L25,-12 M32,24 L-25,-12 M-25,-12 L18,-50 M25,-12 L-18,-50", stroke: c, sw: 3.5, flat: true },
          { rect: [-18, -104, 36, 16, 2], fill: c },
          { rect: [-62, 92, 124, 12, 2], fill: c }
        ];
      }
      var faint = S("g", { opacity: o.state === "solid" ? 0 : 0.32 }, art), solid = S("g", { opacity: o.state === "solid" ? 1 : 0 }, art);
      draw(faint, frame(P.ink2)); draw(solid, frame(P.oil));
      ob.parts.faint = faint; ob.parts.solid = solid;
      ob.solidify = function (tl, t, dur) {
        tl.fromTo(solid, { opacity: 0 }, { opacity: 1, duration: dur || 0.6, ease: "power2.inOut", immediateRender: false }, t);
        tl.fromTo(faint, { opacity: 0.32 }, { opacity: 0, duration: dur || 0.6, ease: "power2.inOut", immediateRender: false }, t);
        return ob;
      };
    });
  }
  function loaf(st, o) { o = o || {}; return mk(st, "loaf", o, 100, function (ob, art) { draw(art, loafPieces(), ob.parts); }); }

  // ------------------------------------------------------------------ figures
  function person(st, o) {
    o = o || {};
    return mk(st, "person", o, 200, function (ob, art) {
      var s = slot(art, 0, 100, 1.6); // feet at local y=100 so x,y is the figure's centre (like Kit.figure)
      draw(s.g, personPieces(o.pose || "stand", o.tone), ob.parts);
      ob.inner = s.g;
    });
  }
  // Crowd pressing at a door (food riots): two ranks, some arms raised. press() pushes it forward in stop-motion.
  function crowd(st, o) {
    o = o || {};
    return mk(st, "crowd", o, 600, function (ob, art) {
      var n = o.n || 11, r = Kit.rng(o.seed || 9), w = o.w || 560, face = o.facing || 1;
      ob.figs = [];
      var back = S("g", { filter: Kit.filter(art, "piece") }, art), front = S("g", { filter: Kit.filter(art, "piece") }, art);
      for (var i = 0; i < n; i++) {
        var rank = i % 2, x = -w / 2 + (i + 0.5) * w / n + (r() - 0.5) * 16, sc = (rank ? 0.86 : 1.02) + (r() - 0.5) * 0.1;
        var pose = r() < (o.armsUp != null ? o.armsUp : 0.6) ? "arms" : "stand";
        var s = slot(rank ? back : front, x, rank ? 70 : 100, sc * 1.1);
        s.wrap.setAttribute("transform", s.wrap.getAttribute("transform").replace(/scale\(([^)]+)\)/, function (m, v) { return "scale(" + f2(v * face) + "," + v + ")"; }));
        var parts = draw(s.g, personPieces(pose, rank ? (o.tone === "light" ? "light" : o.backTone || "dark") : (o.tone || "dark")).map(function (q) { return Object.assign({ flat: true }, q); }));
        if (rank && o.tone !== "light") s.g.setAttribute("opacity", 0.82);
        ob.figs.push({ s: s, parts: parts, ph: r() * 6.28, pose: pose });
      }
      ob.press = function (tl, t, dur, po) {
        var dx = (po && po.dx != null) ? po.dx : 40, fps = (po && po.fps) || 6, px = { v: 0 };
        tl.fromTo(px, { v: 0 }, { v: dur, duration: dur, ease: "none", immediateRender: false, onUpdate: function () {
          var s = Math.floor(px.v * fps) / fps, k = easeOut(clamp(px.v / dur, 0, 1));
          ob.figs.forEach(function (f, i) {
            var bob = px.v >= dur ? 0 : -Math.abs(Math.sin(s * 3 + f.ph)) * 4;
            f.s.g.setAttribute("transform", "translate(" + f2(dx * k * (0.7 + 0.3 * Math.sin(f.ph))) + "," + f2(bob) + ")");
            if (f.pose === "arms" && f.parts.armL) {
              var a = px.v >= dur ? 0 : Math.sin(s * 4 + f.ph) * 14;
              f.parts.armL.setAttribute("transform", "rotate(" + f2(a) + " -17 -78)"); f.parts.armR.setAttribute("transform", "rotate(" + f2(-a) + " 17 -78)");
            }
          });
        } }, t);
        return ob;
      };
    });
  }

  // ------------------------------------------------------------------ reason-bar icons (Kit.reasonBar piece functions)
  var icons = {
    wheat: function () {
      var p = [{ d: "M2,44 C0,20 -2,0 0,-38", stroke: P.wheatDark, sw: 4, flat: true },
        { d: "M1,24 C-14,16 -24,4 -26,-6 C-12,0 -4,8 1,18Z", fill: P.leaf }];
      for (var i = 0; i < 4; i++) {
        var y = -30 + i * 12;
        p.push({ ellipse: [-8, y, 6, 10], fill: P.wheat, transform: "rotate(-28 -8 " + y + ")" });
        p.push({ ellipse: [8, y + 5, 6, 10], fill: P.wheat, transform: "rotate(28 8 " + (y + 5) + ")" });
      }
      p.push({ ellipse: [0, -42, 5.5, 10], fill: P.wheat });
      return p;
    },
    rock: function () {
      return [
        { d: "M-42,28 L-34,0 L-20,-18 L-2,-28 L18,-22 L34,-4 L42,28Z", fill: P.chalk, stroke: "#8C836F", sw: 2.5 },
        { d: "M18,-22 L34,-4 L42,28 L14,28 L8,0Z", fill: P.chalkDeep, flat: true, opacity: 0.8 },
        { d: "M-46,30 L46,30", stroke: "#6B6962", sw: 4, flat: true }
      ];
    },
    hourglass: function () {
      return [
        { d: "M-20,-36 C-20,-14 -4,-6 -3,0 C-4,6 -20,14 -20,36 L20,36 C20,14 4,6 3,0 C4,-6 20,-14 20,-36Z", fill: P.glass, stroke: P.ink2, sw: 2 },
        { d: "M-14,-22 C-10,-10 -3,-5 0,-2 C3,-5 10,-10 14,-22Z", fill: P.wheat, flat: true },
        { d: "M-16,34 C-12,22 -4,18 0,17 C4,18 12,22 16,34Z", fill: P.wheat, flat: true },
        { rect: [-28, -44, 56, 9, 2], fill: P.wood }, { rect: [-28, 35, 56, 9, 2], fill: P.wood },
        { d: "M-24,-36 L-24,36 M24,-36 L24,36", stroke: P.woodDark, sw: 4, flat: true }
      ];
    },
    rings: function () {
      var l = "M-13,-20 a20,20 0 1,0 0.01,0", rr = "M13,-20 a20,20 0 1,0 0.01,0";
      function arc(cx, a0, a1) { var p0 = [cx + 20 * Math.cos(a0 * Math.PI / 180), 20 * Math.sin(a0 * Math.PI / 180)], p1 = [cx + 20 * Math.cos(a1 * Math.PI / 180), 20 * Math.sin(a1 * Math.PI / 180)]; return "M" + f2(p0[0]) + "," + f2(p0[1]) + " A20,20 0 0,1 " + f2(p1[0]) + "," + f2(p1[1]); }
      return [
        { d: l, stroke: P.goldDeep, sw: 10 }, { d: l, stroke: P.gold, sw: 5, flat: true },
        { d: rr, stroke: P.goldDeep, sw: 10 }, { d: rr, stroke: P.gold, sw: 5, flat: true },
        { d: arc(-13, 30, 70), stroke: P.goldDeep, sw: 10, flat: true, cap: "butt" }, { d: arc(-13, 26, 74), stroke: P.gold, sw: 5, flat: true, cap: "butt" }
      ];
    },
    oil: function () {
      return [
        { d: "M0,-40 C10,-22 28,-4 28,14 C28,30 15,40 0,40 C-15,40 -28,30 -28,14 C-28,-4 -10,-22 0,-40Z", fill: P.oil },
        { d: "M-14,8 C-14,20 -8,28 2,30", stroke: P.oilSheen, sw: 4, flat: true }
      ];
    }
  };
  var reasons = [
    { icon: icons.wheat, label: "The hungry soil" }, { icon: icons.rock, label: "The mountain" },
    { icon: icons.hourglass, label: "The warning" }, { icon: icons.rings, label: "The air" },
    { icon: icons.oil, label: "The other treasure" }
  ];
  // Any icon as a stand-alone cut-out (e.g. the hourglass card, a rock icon in a sentence)
  function icon(st, name, o) { o = o || {}; return mk(st, "icon-" + name, o, 100, function (ob, art) { draw(art, icons[name](), ob.parts); }); }

  // ------------------------------------------------------------------ text helpers (sizes >= 30 px)
  function label(target, xy, text, o) { return Kit.label(target, xy, text, Object.assign({ size: 32, haloColor: "bg", haloWidth: 6 }, o || {})); }
  function card(st, o) {
    var c = Kit.card(st, o);
    if (c.parts.eyebrow) { c.parts.eyebrow.style.fontSize = "30px"; c.parts.eyebrow.style.opacity = "0.85"; }
    if (c.parts.small) { c.parts.small.style.fontSize = "30px"; c.parts.small.style.opacity = "0.85"; }
    return c;
  }
  function readHold(text) { var w = String(text).split(/\s+/).filter(Boolean).length; return Math.max(4, Math.round(w / 3.2 * 2 * 10) / 10); }
  function quote(st, o) {
    o = o || {};
    var c = card(st, { x: o.x, y: o.y, w: o.w || 900, big: "“" + o.text + "”", small: o.source, bigSize: o.size || 54, bigColor: "ink" });
    c.parts.big.style.fontWeight = "600"; c.parts.big.style.lineHeight = "1.14";
    c.hold = readHold(o.text);
    return c;
  }

  // ------------------------------------------------------------------ camera (slow push, drift, parallax)
  var CAM = typeof WeakMap !== "undefined" ? new WeakMap() : null;
  function camState(el) { var s = CAM.get(el); if (!s) { s = { x: 0, y: 0, s: 1 }; CAM.set(el, s); } return s; }
  function isRootish(el) { return !(el instanceof SVGElement) || el.tagName.toLowerCase() === "svg"; }
  function world(st) { return [st.svg, st.top, st.layer]; }
  function cam(tl, targets, t, dur, to, ease) {
    (Array.isArray(targets) ? targets : [targets]).forEach(function (el) {
      if (el && el.el && el.el.nodeType) el = el.el;
      var s = camState(el), from = { x: s.x, y: s.y, scale: s.s }, end = { x: to.x != null ? to.x : s.x, y: to.y != null ? to.y : s.y, scale: to.scale != null ? to.scale : s.s };
      var orig = isRootish(el) ? { transformOrigin: to.origin || "50% 50%" } : { svgOrigin: to.svgOrigin || "960 540" };
      tl.fromTo(el, Object.assign({}, from, orig), Object.assign({}, end, orig, { duration: dur, ease: ease || "sine.inOut", immediateRender: false }), t);
      s.x = end.x; s.y = end.y; s.s = end.scale;
    });
  }
  function push(tl, targets, t, dur, o) { o = o || {}; cam(tl, targets, t, dur, { scale: o.scale || 1.06, x: o.x, y: o.y, origin: o.origin, svgOrigin: o.svgOrigin }, o.ease); }
  function drift(tl, targets, t, dur, o) {
    o = o || {}; (Array.isArray(targets) ? targets : [targets]).forEach(function (el) {
      if (el && el.el && el.el.nodeType) el = el.el;
      var s = camState(el); cam(tl, el, t, dur, { x: s.x + (o.dx || 0), y: s.y + (o.dy || 0), svgOrigin: o.svgOrigin }, o.ease || "none");
    });
  }
  function parallax(tl, layers, t, dur, o) {
    o = o || {}; layers.forEach(function (L) { drift(tl, L.el, t, dur, { dx: (o.dx || 60) * L.depth, dy: (o.dy || 0) * L.depth, ease: o.ease || "sine.inOut" }); });
  }
  function group(st, o) { o = o || {}; var p = o.parent || (o.layer === "map" ? st.svg : st.top); return S("g", { class: "wg-group" }, p); }

  window.WG = {
    version: "7.0.0", P: P, col: col, draw: draw,
    // places and things
    islands: islands, flock: flock, heap: heap, gauge: gauge, malthus: malthus,
    sack: sack, sacks: sacks, ship: ship, railway: railway, iou: iou,
    nToken: nToken, n2: n2, air: air, hourglass: hourglass, shovel: shovel, seal: seal, derrick: derrick, loaf: loaf,
    // people
    person: person, crowd: crowd,
    // sky and grounds
    sun: sun, sky: sky, backdrop: backdrop,
    // chrome
    icons: icons, reasons: reasons, icon: icon,
    // text
    label: label, card: card, quote: quote, readHold: readHold,
    // camera
    world: world, push: push, drift: drift, parallax: parallax, group: group
  };
})();
