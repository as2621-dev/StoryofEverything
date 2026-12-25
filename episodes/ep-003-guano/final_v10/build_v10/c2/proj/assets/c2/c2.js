/* c2 ("The hungry soil") one-off art, drawn in the same cut-paper style as shared/art.js (WG.draw pieces,
 * Kit paper fill + rough edge + lift shadow). Load after kit.js and shared/art.js. Global: window.C2. */
(function () {
  "use strict";
  if (window.C2) return;
  var NS = "http://www.w3.org/2000/svg";
  var P = WG.P;
  function S(tag, a, parent) { var e = document.createElementNS(NS, tag); if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; }
  function f2(n) { return Math.round(n * 100) / 100; }
  function tf(x, y, r, s) { return "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(r || 0) + ") scale(" + f2(s == null ? 1 : s) + ")"; }

  var SOIL = "#7A5B3E", SOIL_TOP = "#94704A", SOIL_DARK = "#604630", ROOT = "#D8C7A0";
  var BONE = "#E4D7B4", BONE_SHADE = "#B5A47F";

  // Generic cut-out (same contract as WG objects: place / out / moveTo / wobble, Kit.exit-compatible).
  function cut(st, o, pieces) {
    o = o || {};
    var parent = o.parent || st.top;
    var sc = o.scale != null ? o.scale : 1, x = o.x || 0, y = o.y || 0, rot = o.rotate || 0;
    var outer = S("g", { class: "c2-cut", transform: tf(x, y, rot, sc) }, parent);
    var body = S("g", null, outer), wob = S("g", null, body);
    var art = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: outer, body: body, wob: wob, art: art, parts: {}, x: x, y: y, scale: sc, rotate: rot };
    WG.draw(art, typeof pieces === "function" ? pieces() : pieces, ob.parts);
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.out = function (tl, t, eo) { Kit.exit(tl, t, ob, Object.assign({ style: "lift" }, eo || {})); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    ob.moveTo = function (tl, t, to, dur, ease) {
      var from = { x: ob.x, y: ob.y, s: ob.scale, r: ob.rotate };
      var end = { x: to.x != null ? to.x : ob.x, y: to.y != null ? to.y : ob.y, s: to.scale != null ? to.scale : ob.scale, r: to.rotate != null ? to.rotate : ob.rotate };
      var px = Object.assign({}, from);
      tl.fromTo(px, from, Object.assign({}, end, { duration: dur || 1, ease: ease || "power2.inOut", immediateRender: false,
        onUpdate: function () { outer.setAttribute("transform", tf(px.x, px.y, px.r, px.s)); } }), t);
      ob.x = end.x; ob.y = end.y; ob.scale = end.s; ob.rotate = end.r;
      return ob;
    };
    return ob;
  }

  // Generic "moveTo" for any WG object too (they already have it); helper to fade an object's art.
  function fade(tl, ob, t, to, dur) { tl.fromTo(ob.art, { opacity: to ? 0 : 1 }, { opacity: to, duration: dur || 0.3, ease: "power1.inOut", immediateRender: false }, t); }

  // ---------------------------------------------------------------- soil cutaway block (top surface at y = 0)
  function soil(w, h, seed) {
    var r = Kit.rng(seed || 3), top = [], k, n = Math.max(8, Math.round(w / 40));
    for (k = 0; k <= n; k++) top.push([-w / 2 + w * k / n, (k === 0 || k === n) ? 0 : (r() - 0.5) * 8]);
    var d = "M" + top.map(function (p) { return f2(p[0]) + "," + f2(p[1]); }).join(" L") + " L" + f2(w / 2) + "," + h + " L" + f2(-w / 2) + "," + h + "Z";
    var band = "M" + top.map(function (p) { return f2(p[0]) + "," + f2(p[1]); }).join(" L") + " L" + f2(w / 2) + ",30 L" + f2(-w / 2) + ",30Z";
    var pcs = [{ d: d, fill: SOIL }, { d: band, fill: SOIL_TOP, flat: true }];
    for (k = 0; k < Math.round(w / 90); k++) pcs.push({ ellipse: [-w / 2 + 30 + r() * (w - 60), 50 + r() * (h - 70), 6 + r() * 8, 4 + r() * 4], fill: SOIL_DARK, flat: true, opacity: 0.7 });
    return pcs;
  }
  // roots spreading down from (0,0)
  function roots(depth, spread, seed) {
    var r = Kit.rng(seed || 9), pcs = [], i;
    pcs.push({ d: "M0,0 C2," + f2(depth * 0.35) + " -2," + f2(depth * 0.7) + " 0," + f2(depth), stroke: ROOT, sw: 6, flat: true });
    for (i = 0; i < 7; i++) {
      var y0 = depth * (0.1 + i * 0.12), dir = i % 2 ? 1 : -1, len = spread * (0.5 + r() * 0.5) * (1 - i * 0.08);
      pcs.push({ d: "M0," + f2(y0) + " C" + f2(dir * len * 0.4) + "," + f2(y0 + 10) + " " + f2(dir * len * 0.8) + "," + f2(y0 + 30) + " " + f2(dir * len) + "," + f2(y0 + 60 + r() * 40), stroke: ROOT, sw: 4, flat: true });
    }
    return [{ group: pcs }];
  }
  // wooden hand cart, side view, wheels on y = 0
  function cart() {
    var spokes = [];
    for (var i = 0; i < 6; i++) { var a = i * Math.PI / 6; spokes.push("M" + f2(Math.cos(a) * 34) + "," + f2(-46 + Math.sin(a) * 34) + " L" + f2(-Math.cos(a) * 34) + "," + f2(-46 - Math.sin(a) * 34)); }
    return [
      { d: "M-150,-128 L-262,-96", stroke: P.woodDark, sw: 12 },
      { d: "M120,-70 L124,-2", stroke: P.woodDark, sw: 10 },
      { d: "M-150,-150 L150,-150 L140,-72 L-140,-72Z", fill: P.wood },
      { d: "M-146,-124 L146,-124 M-143,-98 L143,-98", stroke: P.woodDark, sw: 3, flat: true, opacity: 0.7 },
      { d: "M-70,-150 L-68,-72 M10,-150 L10,-72 M90,-150 L88,-72", stroke: P.woodDark, sw: 3, flat: true, opacity: 0.5 },
      { circle: [-30, -46, 46], fill: P.woodDark },
      { circle: [-30, -46, 36], fill: P.woodLight, flat: true },
      { d: spokes.join(" "), stroke: P.woodDark, sw: 5, flat: true, transform: "translate(-30,0)" },
      { circle: [-30, -46, 9], fill: P.woodDark, flat: true }
    ];
  }
  // manure heap sitting on y = 0
  function manure() {
    return [
      { d: "M-100,4 C-88,-30 -46,-66 0,-68 C46,-66 88,-30 100,4Z", fill: "#5C4330" },
      { d: "M-60,-22 C-44,-40 -20,-46 0,-44 C-18,-36 -40,-30 -60,-22Z M10,-52 C30,-50 52,-38 64,-20 C46,-30 28,-38 10,-52Z", fill: "#7A5A40", flat: true },
      { ellipse: [-30, -10, 12, 6], fill: "#46331F", flat: true }, { ellipse: [34, -6, 14, 6], fill: "#46331F", flat: true }
    ];
  }
  // clover patch on y = 0, with nodule roots below
  function clover() {
    var pcs = [], xs = [-80, 0, 80];
    xs.forEach(function (x, i) {
      var h = 46 + (i % 2) * 14;
      pcs.push({ d: "M" + x + ",0 C" + (x + 2) + "," + (-h * 0.5) + " " + (x - 2) + "," + (-h * 0.8) + " " + x + "," + (-h), stroke: "#4F6A33", sw: 4, flat: true });
      [[-14, -6], [14, -6], [0, -22]].forEach(function (q) { pcs.push({ circle: [x + q[0], -h + q[1], 15], fill: "#5E7A3E" }); });
      pcs.push({ circle: [x, -h - 9, 5], fill: "#87A85C", flat: true });
      // roots with small nodules
      pcs.push({ d: "M" + x + ",4 C" + (x - 6) + ",40 " + (x + 8) + ",70 " + (x - 4) + ",104 M" + x + ",30 C" + (x + 20) + ",44 " + (x + 30) + ",60 " + (x + 34) + ",82 M" + x + ",36 C" + (x - 22) + ",50 " + (x - 30) + ",64 " + (x - 34) + ",84", stroke: ROOT, sw: 3.5, flat: true });
      pcs.push({ circle: [x - 4, 104, 6], fill: "#E8D2A8", flat: true }, { circle: [x + 34, 82, 5], fill: "#E8D2A8", flat: true }, { circle: [x - 34, 84, 5], fill: "#E8D2A8", flat: true });
    });
    return pcs;
  }
  // thin wheat stalk (for the tired field); colour given; base at (0,0)
  function thinStalk(h, colr, earColr) {
    return [
      { d: "M0,0 C2," + f2(-h * 0.4) + " -1," + f2(-h * 0.75) + " 0," + f2(-h), stroke: colr, sw: 4, flat: true },
      { d: "M0," + f2(-h * 0.35) + " C-14," + f2(-h * 0.45) + " -22," + f2(-h * 0.55) + " -26," + f2(-h * 0.62), stroke: colr, sw: 3.5, flat: true },
      { ellipse: [0, -h - 14, 6, 16], fill: earColr }
    ];
  }
  // a folded newspaper sheet, no legible text (columns of rules)
  function newspaper() {
    var pcs = [{ rect: [-210, -270, 420, 540, 3], fill: "#F1EBDC" },
      { rect: [-180, -244, 360, 50], fill: P.ink, flat: true },
      { d: "M-180,-180 L180,-180 M-180,-172 L180,-172", stroke: P.ink, sw: 2.5, flat: true },
      { rect: [-180, -156, 360, 26], fill: "#7D7462", flat: true },
      { rect: [-180, -116, 170, 120], fill: "#CFC6B2", flat: true }];
    var lines = [];
    for (var c = 0; c < 3; c++) {
      var x0 = -180 + c * 124, y0 = c === 0 ? 24 : -116;
      for (var y = y0; y < 240; y += 20) lines.push("M" + x0 + "," + y + " L" + (x0 + 108 - ((y * 7 + c * 13) % 30 === 0 ? 40 : 0)) + "," + y);
    }
    pcs.push({ d: lines.join(" "), stroke: "#9A917F", sw: 5, flat: true });
    return pcs;
  }
  // front page (owner note 2b-2): a printed masthead only; the two stories are drawn into their own groups so they land
  // one by one. Illustrative page, not a real paper: generic masthead, wording from the narration, no quotation.
  function frontPage() {
    return [{ rect: [-215, -280, 430, 530, 3], fill: "#F1EBDC" },
      { text: "THE GAZETTE", y: -220, size: 46, weight: 800 },
      { d: "M-190,-201 L190,-201 M-190,-195 L190,-195", stroke: P.ink, sw: 2, flat: true },
      { text: "EUROPE \u00B7 1820s", y: -172, size: 18, font: "mono", tracking: "0.12em" },
      { d: "M-190,-160 L190,-160", stroke: P.ink, sw: 2, flat: true }];
  }
  // one story: headline, three short lines on the left, room for a cut-out picture on the right (y = top of the story)
  function story(y, head, size, lines) {
    return [{ text: head, x: 0, y: y + 42, size: size, weight: 800 }, { rect: [40, y + 62, 148, 100], fill: "#BCA878", flat: true }].concat(lines.map(function (t, i) {
      return { text: t, x: -188, y: y + 84 + i * 31, size: 24, weight: 500, anchor: "start" };
    }));
  }
  // paper battlefield map (Waterloo): fields, a road, a ridge, two lines of troop blocks
  function battleMap(name) {
    return [
      { rect: [-320, -220, 640, 440, 4], fill: P.sand },
      { d: "M-300,-120 L-120,-150 L-80,-40 L-300,-20Z M60,40 L300,10 L300,200 L80,200Z M-280,60 L-60,40 L-40,200 L-290,200Z", fill: P.sandDark, flat: true, opacity: 0.8 },
      { d: "M-40,-210 C-20,-100 10,0 0,100 C-6,150 10,190 20,214", stroke: "#8A7A5A", sw: 7, flat: true },
      { d: "M-300,-60 C-180,-80 -60,-70 60,-60 C160,-52 240,-66 300,-80", stroke: P.ink2, sw: 3, flat: true, dash: "10 8" },
      { group: [-170, -120, -70, 30, 130].map(function (x, i) { return { rect: [x, -110 + (i % 2) * 8, 46, 20], fill: P.red }; }) },
      { group: [-150, -50, 50, 150].map(function (x, i) { return { rect: [x, 0 + (i % 2) * 8, 46, 20], fill: "#24506C" }; }) },
      { text: name, y: 176, size: 44, font: "mono", weight: 700, tracking: "0.14em", fill: P.ink }
    ];
  }
  // bones: real shapes, never dog-bones (femur with ball head and condyles, ribs, vertebra, horse jaw)
  function femur() {
    // ball head on an angled neck, tapered shaft, broad flat knee end (one notch): reads as a thigh bone
    return [{ group: [
      { d: "M-44,-7 C-10,-11 24,-10 46,-12 L48,12 C24,9 -10,8 -42,7Z", fill: BONE },
      { d: "M-46,-6 L-66,-30 L-54,-38 L-34,-8Z", fill: BONE },
      { circle: [-66, -40, 16], fill: BONE },
      { d: "M-44,-2 L-58,12 L-38,8Z", fill: BONE },
      { d: "M42,-14 L70,-22 C80,-14 82,14 72,24 L42,14Z", fill: BONE },
      { d: "M80,0 L70,2", stroke: BONE_SHADE, sw: 3 },
      { d: "M-30,2 C0,3 24,3 40,2", stroke: BONE_SHADE, sw: 3 }
    ] }];
  }
  function rib() {
    return [{ group: [
      { d: "M-70,26 C-52,-28 26,-44 74,-14", stroke: BONE, sw: 13, cap: "round" },
      { d: "M-58,18 C-40,-22 22,-34 62,-12", stroke: BONE_SHADE, sw: 2.5 }
    ] }];
  }
  function vertebra() {
    return [{ group: [
      { rect: [-24, -16, 48, 34, 9], fill: BONE },
      { d: "M-8,-14 L-2,-56 L8,-56 L10,-14Z", fill: BONE },
      { d: "M-22,-6 L-50,-14 L-50,-2 L-22,8Z M22,-6 L50,-14 L50,-2 L22,8Z", fill: BONE },
      { ellipse: [0, 1, 9, 7], fill: BONE_SHADE }
    ] }];
  }
  function jaw() {
    var teeth = [];
    for (var i = 0; i < 6; i++) teeth.push({ rect: [-84 + i * 18, -24, 14, 12, 2], fill: "#F1EAD6" });
    return [{ group: [
      { d: "M-96,2 C-60,-12 20,-14 58,-12 C76,-12 88,-34 84,-70 L70,-72 C70,-40 62,-30 46,-28 L-90,-14Z", fill: BONE },
      { d: "M-96,2 C-60,6 20,6 58,0", stroke: BONE_SHADE, sw: 3 }
    ].concat(teeth) }];
  }

  window.C2 = { cut: cut, fade: fade, soil: soil, roots: roots, cart: cart, manure: manure, clover: clover, thinStalk: thinStalk,
    newspaper: newspaper, frontPage: frontPage, story: story, battleMap: battleMap, femur: femur, rib: rib, vertebra: vertebra, jaw: jaw,
    COL: { SOIL: SOIL, ROOT: ROOT, BONE: BONE } };
})();
