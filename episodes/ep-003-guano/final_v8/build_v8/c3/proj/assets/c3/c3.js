/* c3 one-off art (things the shared art does not cover), drawn in the same cut-paper style with WG.draw.
 * Global: window.C3. Load after kit.js and assets/shared/art.js. Deterministic. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", P = WG.P;
  function S(tag, a, parent) { var e = document.createElementNS(NS, tag); for (var k in a || {}) if (a[k] != null) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; }
  function f2(n) { return Math.round(n * 100) / 100; }
  function tf(x, y, r, s) { return "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(r || 0) + ") scale(" + f2(s == null ? 1 : s) + ")"; }

  // Generic cut-out (same contract as WG objects: el/body/wob/art, place, moveTo, wobble, label).
  function cut(st, pieces, o) {
    o = o || {};
    var parent = o.parent || st.top, sc = o.scale != null ? o.scale : 1, x = o.x || 0, y = o.y || 0, rot = o.rotate || 0;
    var outer = S("g", { transform: tf(x, y, rot, sc) }, parent), body = S("g", null, outer), wob = S("g", null, body);
    var art = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: outer, body: body, wob: wob, art: art, parts: {}, x: x, y: y, scale: sc, rotate: rot };
    if (pieces) WG.draw(art, typeof pieces === "function" ? pieces() : pieces, ob.parts);
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    ob.moveTo = function (tl, t, to, dur, ease) {
      var from = { x: ob.x, y: ob.y, s: ob.scale, r: ob.rotate };
      var end = { x: to.x != null ? to.x : ob.x, y: to.y != null ? to.y : ob.y, s: to.scale != null ? to.scale : ob.scale, r: to.rotate != null ? to.rotate : ob.rotate };
      var px = Object.assign({}, from);
      tl.fromTo(px, from, Object.assign({}, end, { duration: dur || 1, ease: ease || "power2.inOut", immediateRender: false,
        onUpdate: function () { outer.setAttribute("transform", tf(px.x, px.y, px.r, px.s)); } }), t);
      ob.x = end.x; ob.y = end.y; ob.scale = end.s; ob.rotate = end.r; return ob;
    };
    if (o.label) { ob.label = WG.label(parent, [x, y + (o.labelDy || 0)], o.label, Object.assign({ anchor: "middle" }, o.labelOpts || {})); body.__label = ob.label; }
    return ob;
  }

  // Lift finished things off (paper lifts up and fades). Works on WG/C3 objects (lifts .art + label), kit cards,
  // labels and stamps (lifts .el). Explicit fromTo so seeking is exact.
  function gone(tl, t, list, o) {
    o = o || {}; var st = o.stagger || 0.05;
    (Array.isArray(list) ? list : [list]).forEach(function (it, i) {
      if (!it) return; var at = t + i * st, els = [];
      if (it.art) { els.push(it.art); if (it.label) els.push(it.label.el); }
      else if (it.el) els.push(it.el); else els.push(it);
      els.forEach(function (e, k) {
        var sgn = (Kit.hash2(i * 7 + k, 5) < 0.5) ? -1 : 1;
        tl.fromTo(e, { opacity: 1, y: 0, rotation: 0 }, { opacity: 0, y: -26, rotation: sgn * 3, duration: o.dur || 0.5, ease: "power2.in", immediateRender: false, transformOrigin: "50% 50%" }, at);
      });
    });
  }
  // Fade an element or object in (no slide), explicit.
  function fadeIn(tl, t, el, dur) { el = el.el || el; tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: dur || 0.4, ease: "power2.out" }, t); }
  function fadeOut(tl, t, el, dur) { el = el.el || el; tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: dur || 0.4, ease: "power2.in", immediateRender: false }, t); }

  // Label with a pop-in (fadeUp) at t. o.halo false on slate.
  function lbl(st, x, y, text, t, tl, o) {
    o = Object.assign({ anchor: "middle", size: 34 }, o || {});
    var L = WG.label(o.parent || st.top, [x, y], text, o);
    if (tl != null && t != null) Kit.enter(tl, L.el, t, "fadeUp");
    return L;
  }
  // SCHEMATIC chip at a readable 30 px.
  function schematic(st, tl, t) {
    var c = Kit.chip(st, "Schematic · not to scale");
    var tx = c.el.querySelector(".kit-chip-text"); if (tx) { tx.style.fontSize = "30px"; tx.style.letterSpacing = "0.1em"; }
    c.el.style.padding = "12px 18px 10px";
    if (tl) c.in(tl, t);
    return c;
  }

  // ------------------------------------------------------------- art
  var DARK = "#3B3A44", WHITE = "#F1EDE4";
  var BIRDS = {
    cormorant: function () { return [
      { d: "M-30,-50 L-80,-18 L-72,-6 L-24,-32Z", fill: DARK },
      { d: "M-8,-14 L-10,0 M8,-14 L11,0", stroke: "#D98A5A", sw: 6 },
      { ellipse: [-4, -72, 36, 60], fill: DARK },
      { ellipse: [12, -70, 21, 47], fill: WHITE },
      { d: "M-34,-104 C-12,-108 14,-84 12,-44 C-2,-32 -30,-42 -38,-74Z", fill: "#55535E" },
      { d: "M2,-118 C0,-140 4,-150 12,-160 L30,-154 C22,-140 22,-128 26,-110Z", fill: DARK },
      { d: "M16,-142 C20,-130 22,-120 24,-110 L32,-112 C30,-124 28,-134 26,-146Z", fill: WHITE, flat: true },
      { circle: [18, -162, 15], fill: DARK },
      { circle: [24, -164, 5], fill: "#C0503A", flat: true },
      { d: "M30,-166 L64,-160 L62,-154 L30,-157Z", fill: "#7A7064" }
    ]; },
    booby: function () { return [
      { d: "M-34,-40 L-76,-22 L-68,-10 L-30,-28Z", fill: "#7A5E44" },
      { d: "M-8,-16 L-11,0 M8,-16 L12,0", stroke: "#7C93A6", sw: 7 },
      { ellipse: [-2, -66, 35, 52], fill: WHITE },
      { d: "M-40,-92 C-10,-100 24,-78 20,-40 C4,-26 -32,-34 -42,-62Z", fill: "#7A5E44" },
      { d: "M4,-106 L26,-106 L28,-140 L6,-140Z", fill: WHITE },
      { circle: [17, -148, 17], fill: WHITE },
      { circle: [22, -151, 3.2], fill: P.ink, solid: true, flat: true },
      { d: "M30,-154 L66,-146 L62,-139 L30,-143Z", fill: "#7C93A6" }
    ]; },
    pelican: function () { return [
      { d: "M-58,-56 L-96,-34 L-88,-22 L-52,-40Z", fill: "#5F574C" },
      { d: "M-14,-18 L-16,0 M8,-18 L11,0", stroke: "#4A4540", sw: 8 },
      { ellipse: [-10, -80, 50, 66], fill: "#857B6C" },
      { d: "M-58,-112 C-20,-124 30,-98 26,-46 C6,-30 -42,-40 -62,-82Z", fill: "#5F574C" },
      { d: "M8,-130 C2,-160 10,-182 26,-198 L42,-190 C30,-172 28,-152 34,-126Z", fill: WHITE },
      { circle: [34, -198, 18], fill: WHITE },
      { circle: [38, -201, 3.4], fill: P.ink, solid: true, flat: true },
      { d: "M46,-204 L128,-180 L124,-172 L46,-190Z", fill: "#D9A84E" },
      { d: "M46,-190 L124,-172 C108,-150 76,-150 48,-172Z", fill: "#B5874A" }
    ]; }
  };
  function bird(st, kind, o) { return cut(st, BIRDS[kind], o); }

  function cloud() { var c = "#DDE3E5"; return [{ group: [
    { circle: [-70, 0, 48], fill: c }, { circle: [-10, -28, 66], fill: c }, { circle: [60, -6, 52], fill: c }, { circle: [112, 14, 36], fill: c },
    { rect: [-118, 0, 266, 50, 25], fill: c } ] }]; }

  function fish() { return [
    { d: "M-24,0 C-12,-9 12,-9 20,0 C12,9 -12,9 -24,0Z", fill: "#D5DDE1" },
    { d: "M20,0 L32,-8 L30,0 L32,8Z", fill: "#AEBAC1" },
    { d: "M-12,-1 L12,-1", stroke: "#8FA0AA", sw: 2, flat: true },
    { circle: [-16, -1.5, 2], fill: P.ink, solid: true, flat: true }
  ]; }

  // 15-storey block: floors are separate parts (parts.floor[i], i = 0 bottom), each H/15 tall; base at 0.
  function tower(H, Wd) {
    Wd = Wd || 200; var fh = H / 15, pcs = [];
    for (var i = 0; i < 15; i++) {
      var y = -fh * (i + 1), g = [{ rect: [-Wd / 2, y, Wd, fh, 0], fill: i % 2 ? "#B7AE9F" : "#C4BBAC" }];
      for (var k = 0; k < 4; k++) g.push({ rect: [-Wd / 2 + 16 + k * (Wd - 32) / 4 + 4, y + fh * 0.26, (Wd - 32) / 4 - 10, fh * 0.48, 0], fill: "#4E6175" });
      pcs.push({ group: g, name: "floor", multi: true });
    }
    pcs.push({ rect: [-Wd / 2 - 8, -H - 10, Wd + 16, 12, 2], fill: "#8D8A83", name: "roof" });
    return pcs;
  }

  function terraces() { // Andean coastal field, terraced, ~600 wide, base at 0
    var bands = [["#6E8A44", 0, 70, 600], ["#7E9A4E", -70, 64, 520], ["#8DA958", -134, 58, 440]], pcs = [];
    bands.forEach(function (b) {
      pcs.push({ d: "M" + (-b[3] / 2) + "," + b[1] + " L" + (-b[3] / 2 + 14) + "," + (b[1] - b[2]) + " L" + (b[3] / 2 - 14) + "," + (b[1] - b[2]) + " L" + (b[3] / 2) + "," + b[1] + "Z", fill: b[0] });
      var rows = ""; for (var x = -b[3] / 2 + 40; x < b[3] / 2 - 30; x += 34) rows += "M" + x + "," + (b[1] - 10) + " L" + (x + 2) + "," + (b[1] - b[2] + 16) + " ";
      pcs.push({ d: rows, stroke: "#4F6A30", sw: 4, flat: true, opacity: 0.7 });
    });
    return pcs;
  }
  function sprouts() { var d = ""; for (var x = -250; x <= 250; x += 50) d += "M" + x + ",-150 C" + (x - 6) + ",-180 " + (x - 14) + ",-190 " + (x - 20) + ",-196 M" + x + ",-150 C" + (x + 4) + ",-182 " + (x + 12) + ",-192 " + (x + 20) + ",-200 "; return [{ d: d, stroke: "#4F7A2E", sw: 7 }]; }

  // v8 (owner note 3a-3) crops and an Andean poncho; every plant grows up from (0,0)
  function maize() { return [
    { d: "M0,4 C1,-30 -1,-60 0,-92", stroke: "#4F7A34", sw: 6, flat: true },
    { d: "M0,-22 C-16,-46 -34,-46 -44,-30 C-28,-34 -14,-26 0,-10Z", fill: "#5F8F3C" }, { d: "M0,-34 C16,-60 34,-60 44,-42 C28,-48 14,-38 0,-22Z", fill: "#6C9C45" },
    { d: "M0,-58 C-12,-80 -26,-80 -34,-68 C-22,-70 -10,-62 0,-48Z", fill: "#6C9C45" },
    { ellipse: [9, -50, 7, 16], fill: "#E8B04A" }, { d: "M0,-90 L-8,-110 M0,-90 L0,-114 M0,-90 L8,-110", stroke: "#C99A3A", sw: 4, flat: true }
  ]; }
  function potato() { return [
    { ellipse: [-34, 34, 21, 15], fill: "#C79A5E" }, { ellipse: [8, 46, 24, 17], fill: "#B98A4E" }, { ellipse: [42, 28, 17, 13], fill: "#C79A5E" },
    { d: "M0,8 C-2,-20 0,-44 0,-66 M0,-10 C-16,-26 -28,-34 -36,-44 M0,-10 C16,-26 28,-34 36,-44", stroke: "#4F7A34", sw: 6, flat: true },
    { ellipse: [-40, -52, 22, 14], fill: "#5F8F3C" }, { ellipse: [40, -52, 22, 14], fill: "#5F8F3C" }, { ellipse: [-18, -78, 20, 13], fill: "#6C9C45" }, { ellipse: [20, -80, 20, 13], fill: "#6C9C45" }, { ellipse: [0, -56, 20, 13], fill: "#7CAA52" }
  ]; }
  function poncho() { return [
    { d: "M-30,-38 C-14,-46 14,-46 30,-38 L62,38 C30,50 -30,50 -62,38Z", fill: "#A5482F" },
    { d: "M-52,16 C-26,26 26,26 52,16 M-57,28 C-28,38 28,38 57,28", stroke: "#E8B04A", sw: 5, flat: true },
    { d: "M-14,-42 L0,-18 L14,-42Z", fill: "#7C3222", flat: true }
  ]; }
  function basket() { return [
    { d: "M-34,0 C-24,-26 24,-26 34,0Z", fill: P.chalk },
    { d: "M-34,0 C-24,-26 24,-26 34,0", stroke: P.gold, sw: 2.5, flat: true },
    { d: "M-36,0 L36,0 L28,30 L-28,30Z", fill: P.wood },
    { d: "M-30,10 L30,10 M-28,20 L28,20", stroke: P.woodDark, sw: 2.5, flat: true }
  ]; }

  function manure() { return [
    { d: "M-260,0 C-210,-120 -80,-200 0,-206 C90,-200 210,-120 260,0Z", fill: "#7A5A3A" },
    { d: "M-180,-80 C-110,-150 110,-150 180,-80 C110,-118 -110,-118 -180,-80Z", fill: "#8E6B47", flat: true },
    { d: "M-120,-60 L-90,-80 M-30,-120 L10,-112 M60,-70 L100,-90 M130,-40 L160,-58 M-60,-30 L-30,-40", stroke: "#C9A877", sw: 4, flat: true }
  ]; }

  function cart() { return [
    { d: "M200,-90 L330,-70", stroke: P.woodDark, sw: 12 },
    { d: "M-230,-160 C-170,-290 170,-290 230,-160Z", fill: "#7A5A3A" },
    { d: "M-150,-200 L-110,-220 M-40,-250 L0,-240 M60,-230 L100,-246 M130,-190 L170,-205", stroke: "#C9A877", sw: 4, flat: true },
    { rect: [-240, -170, 480, 110, 6], fill: P.wood },
    { d: "M-240,-130 L240,-130 M-240,-95 L240,-95", stroke: P.woodDark, sw: 3, flat: true },
    { circle: [-140, -40, 56], fill: P.woodDark }, { circle: [-140, -40, 18], fill: P.wood },
    { circle: [140, -40, 56], fill: P.woodDark }, { circle: [140, -40, 18], fill: P.wood }
  ]; }

  function turnip() { return [
    { d: "M0,-30 C-8,-58 -18,-66 -16,-76 M0,-30 C4,-62 10,-70 18,-78 M0,-30 C0,-60 -2,-70 2,-82", stroke: P.leaf, sw: 7 },
    { d: "M0,-30 C28,-30 36,-6 24,12 C16,24 6,30 0,42 C-6,30 -16,24 -24,12 C-36,-6 -28,-30 0,-30Z", fill: "#EFE6EE" },
    { d: "M-26,-12 C-22,-32 22,-32 26,-12 C10,-20 -10,-20 -26,-12Z", fill: "#8E4E8A", flat: true }
  ]; }
  function soil(w) { return [{ d: "M" + (-w / 2) + ",0 C" + (-w / 4) + ",-14 " + (w / 4) + ",-14 " + (w / 2) + ",0 L" + (w / 2) + ",44 L" + (-w / 2) + ",44Z", fill: "#7A5A3A" }]; }

  function moneyBag() { return [
    { d: "M-50,-40 C-82,-10 -86,50 -62,72 C-30,86 30,86 62,72 C86,50 82,-10 50,-40Z", fill: P.burlap },
    { d: "M-34,-44 C-30,-62 -22,-72 -18,-78 L18,-78 C22,-72 30,-62 34,-44 C14,-50 -14,-50 -34,-44Z", fill: P.burlapDark },
    { d: "M-24,-58 C-8,-62 8,-62 24,-58 L22,-50 C8,-54 -8,-54 -22,-50Z", fill: P.woodDark },
    { text: "£", y: 46, size: 72, fill: "#4A3820" }
  ]; }
  function coin(r) { r = r || 22; return [{ circle: [0, 0, r], fill: P.gold }, { circle: [0, 0, r - 4], stroke: P.goldDeep, sw: 2.5, flat: true }]; }

  // Tyntesfield (Gothic Revival country house): parts appear in order (wingL, wingR, main, tower, spire).
  function house() {
    var stone = "#CDB48E", stone2 = "#BFA57E", slate = "#5B6670", win = "#3E4A55";
    function wins(x0, x1, y, n, h) { var d = [], st = (x1 - x0) / n; for (var i = 0; i < n; i++) { var x = x0 + st * (i + 0.5); d.push({ d: "M" + (x - 11) + "," + y + " L" + (x - 11) + "," + (y - h + 12) + " Q" + x + "," + (y - h - 4) + " " + (x + 11) + "," + (y - h + 12) + " L" + (x + 11) + "," + y + "Z", fill: win }); } return d; }
    return [
      { group: [{ d: "M-420,0 L-420,-240 L-350,-330 L-280,-240 L-280,0Z", fill: stone2 }].concat(wins(-410, -290, -30, 2, 70), wins(-410, -290, -140, 2, 60)), name: "wingL" },
      { group: [{ d: "M420,0 L420,-240 L350,-330 L280,-240 L280,0Z", fill: stone2 }].concat(wins(290, 410, -30, 2, 70), wins(290, 410, -140, 2, 60)), name: "wingR" },
      { group: [{ d: "M-290,-210 L-250,-290 L250,-290 L290,-210Z", fill: slate }, { rect: [-290, -210, 580, 210, 0], fill: stone },
        { d: "M-200,-290 L-200,-320 L-180,-320 L-180,-290 M160,-290 L160,-325 L182,-325 L182,-290", stroke: stone2, sw: 18, cap: "butt" }]
        .concat(wins(-280, -70, -30, 4, 80), wins(70, 280, -30, 4, 80), wins(-280, -70, -130, 4, 60), wins(70, 280, -130, 4, 60)), name: "main" },
      { group: [{ rect: [-60, -400, 120, 400, 0], fill: stone2 }, { d: "M-34,0 L-34,-90 Q0,-130 34,-90 L34,0Z", fill: win }].concat(wins(-40, 40, -180, 1, 80), wins(-40, 40, -300, 1, 70)), name: "tower" },
      { group: [{ d: "M-70,-400 L0,-560 L70,-400Z", fill: slate }, { d: "M0,-560 L0,-590", stroke: P.ink, sw: 5 }], name: "spire" }
    ];
  }
  function lawn(w) { return [{ d: "M" + (-w / 2) + ",0 C" + (-w / 4) + ",-12 " + (w / 4) + ",-12 " + (w / 2) + ",0 L" + (w / 2) + ",120 L" + (-w / 2) + ",120Z", fill: "#6E8A4A" }]; }

  function elephant() { var g = "#8D8A83", gd = "#6F6C66"; return [
    { d: "M-150,-150 C-170,-120 -176,-90 -168,-60", stroke: gd, sw: 8 },
    { rect: [-120, -110, 48, 110, 10], fill: gd }, { rect: [60, -110, 48, 110, 10], fill: gd },
    { ellipse: [-10, -160, 160, 100], fill: g },
    { rect: [-70, -110, 50, 110, 10], fill: g }, { rect: [110, -110, 50, 110, 10], fill: g },
    { d: "M170,-200 C226,-170 232,-110 218,-50 C214,-30 196,-30 196,-50 C206,-100 198,-140 160,-160Z", fill: g },
    { circle: [150, -210, 66], fill: g },
    { ellipse: [118, -196, 44, 62], fill: gd },
    { circle: [176, -222, 6], fill: P.ink, solid: true, flat: true },
    { d: "M196,-180 L232,-168 L198,-172Z", fill: P.ivory }
  ]; }

  function block(w, h) { return [{ rect: [-w / 2, -h, w, h, 4], fill: P.chalk }, { d: "M" + (-w / 2 + 4) + "," + (-h + 2) + " L" + (w / 2 - 4) + "," + (-h + 2), stroke: P.gold, sw: 3, flat: true }]; }

  function dayTile(ch, opt) { opt = opt || {}; return [
    { rect: [-52, -64, 104, 128, 10], fill: P.card },
    opt.rim ? { rect: [-46, -58, 92, 116, 7], stroke: P.red, sw: 5, flat: true } : null,
    { text: ch, y: 26, size: 76, weight: 700, fill: P.ink }
  ]; }
  function yearTile(y) { return [{ rect: [-110, -54, 220, 108, 10], fill: P.card }, { text: String(y), y: 22, size: 64, weight: 700, fill: P.ink }]; }

  function shelf(w) { return [{ rect: [-w / 2, 0, w, 26, 3], fill: P.wood }, { d: "M" + (-w / 2 + 40) + ",26 L" + (-w / 2 + 70) + ",80 M" + (w / 2 - 40) + ",26 L" + (w / 2 - 70) + ",80", stroke: P.woodDark, sw: 10 }]; }

  function skyline() { var s = "#CDB48E", s2 = "#BFA57E", r = "#9A6B3F", w = "#4E4A44"; return [
    { rect: [-380, -90, 140, 90, 0], fill: s2 }, { rect: [-230, -120, 110, 120, 0], fill: s },
    { rect: [230, -100, 150, 100, 0], fill: s2 }, { rect: [120, -80, 110, 80, 0], fill: s },
    { rect: [-110, -190, 220, 190, 0], fill: s }, // cathedral front
    { d: "M-110,-190 L0,-250 L110,-190Z", fill: s2 },
    { rect: [-170, -290, 70, 290, 0], fill: s }, { d: "M-170,-290 C-170,-340 -100,-340 -100,-290Z", fill: r },
    { rect: [100, -290, 70, 290, 0], fill: s }, { d: "M100,-290 C100,-340 170,-340 170,-290Z", fill: r },
    { d: "M-30,0 L-30,-70 Q0,-100 30,-70 L30,0Z", fill: w },
    { d: "M-150,-200 L-150,-240 M-120,-200 L-120,-240 M120,-200 L120,-240 M150,-200 L150,-240", stroke: w, sw: 8 },
    { d: "M260,-100 C260,-150 350,-150 350,-100Z", fill: r }
  ]; }

  function whip() { return [{ d: "M0,0 C40,-50 110,-40 150,10 C170,36 190,40 210,30", stroke: "#2A2018", sw: 4 }]; }
  function notebook() { return [{ rect: [-14, -18, 28, 36, 2], fill: P.ivory }, { d: "M-8,-8 L8,-8 M-8,0 L8,0 M-8,8 L4,8", stroke: P.ink2, sw: 2, flat: true }]; }

  // Ride any object along a kit route (progress 0..1, deterministic).
  function ride(tl, ob, route, t, dur, o) {
    o = o || {}; var px = { p: 0 }, dy = o.dy || 0;
    tl.fromTo(px, { p: 0 }, { p: 1, duration: dur, ease: o.ease || "none", immediateRender: false, onUpdate: function () {
      var q = Kit.pathPoint(route, px.p); ob.el.setAttribute("transform", tf(q.x, q.y + dy, 0, ob.scale)); } }, t);
    var q0 = Kit.pathPoint(route, 0); ob.el.setAttribute("transform", tf(q0.x, q0.y + dy, 0, ob.scale));
  }

  window.C3 = { S: S, cut: cut, gone: gone, fadeIn: fadeIn, fadeOut: fadeOut, lbl: lbl, schematic: schematic, bird: bird,
    cloud: cloud, fish: fish, maize: maize, potato: potato, poncho: poncho, tower: tower, terraces: terraces, sprouts: sprouts, basket: basket, manure: manure, cart: cart,
    turnip: turnip, soil: soil, moneyBag: moneyBag, coin: coin, house: house, lawn: lawn, elephant: elephant, block: block,
    dayTile: dayTile, yearTile: yearTile, shelf: shelf, skyline: skyline, whip: whip, notebook: notebook, ride: ride, tf: tf };
})();
