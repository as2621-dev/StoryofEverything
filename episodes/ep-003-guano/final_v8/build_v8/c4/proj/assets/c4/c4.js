/* c4 ("The warning") one-off art, drawn in the shared cut-paper style (WG.draw pieces, kit paper filters).
 * Only what shared/art.js lacks: the ministry building, paper sheets, coins, the Chilean flag, a card frame for the
 * hourglass, the altitude scale and Mont Blanc. Load after kit.js and assets/shared/art.js. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", P = WG.P;
  function S(tag, a, parent) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function f2(n) { return Math.round(n * 100) / 100; }

  // A kit-compatible cut-out shell: Kit.place / Kit.exit / Kit.wobble work on it.
  function shell(parent, x, y, s, rot, filter) {
    var el = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(rot || 0) + ") scale(" + f2(s || 1) + ")" }, parent);
    var body = S("g", null, el), wob = S("g", null, body);
    var art = S("g", { filter: filter === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: el, body: body, wob: wob, art: art, x: x, y: y, scale: s || 1, parts: {} };
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.out = function (tl, t) { Kit.exit(tl, t, ob, { style: "lift" }); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    return ob;
  }
  function top(st) { return st.top || st; }

  // ---------------------------------------------------------------- ministry building (grows / trims floor by floor)
  // x,y = centre of the ground line. floors = max floors, shown = floors visible at build.
  function ministry(st, o) {
    o = o || {};
    var ob = shell(o.parent || top(st), o.x, o.y, o.scale || 1), N = o.floors || 8, FH = 40, W = 300;
    var stone = "#D6C9A8", stoneDk = "#B9AA86", win = "#4A4234";
    WG.draw(ob.art, [
      { rect: [-W / 2 - 40, -20, W + 80, 20, 2], fill: stoneDk },
      { rect: [-W / 2 - 22, -38, W + 44, 18, 2], fill: stone }
    ]);
    ob.floors = [];
    for (var i = 0; i < N; i++) {
      var g = S("g", { opacity: i < (o.shown != null ? o.shown : N) ? 1 : 0 }, ob.art);
      var y0 = -38 - (i + 1) * FH, pcs = [{ rect: [-W / 2, y0, W, FH - 2, 1], fill: i % 2 ? stone : "#DDD1B3" }];
      if (i === 0) for (var c = 0; c < 6; c++) pcs.push({ rect: [-W / 2 + 18 + c * 52, y0 + 4, 14, FH - 8, 2], fill: P.ivory, flat: true });
      else for (var w = 0; w < 5; w++) pcs.push({ rect: [-W / 2 + 26 + w * 56, y0 + 9, 24, FH - 20, 1], fill: win, solid: true, flat: true });
      WG.draw(g, pcs);
      ob.floors.push(g);
    }
    var shownN = o.shown != null ? o.shown : N;
    var ped = S("g", null, ob.art);
    WG.draw(ped, [
      { rect: [-W / 2 - 14, -8, W + 28, 12, 1], fill: stoneDk },
      { d: "M" + (-W / 2 - 14) + ",-8 L0,-64 L" + (W / 2 + 14) + ",-8Z", fill: stone },
      { circle: [0, -30, 11], fill: P.gold }
    ]);
    function pedY(n) { return -38 - n * FH - 4; }
    gsap.set(ped, { y: pedY(shownN) });
    ob.parts.ped = ped;
    ob.grow = function (tl, t, to, dur) {
      var from = shownN; if (to <= from) return ob; var step = dur / (to - from);
      for (var k = from; k < to; k++) {
        var at = t + (k - from) * step;
        tl.fromTo(ob.floors[k], { opacity: 0, y: -24 }, { opacity: 1, y: 0, duration: Math.min(0.3, step * 0.9), ease: "back.out(1.4)", immediateRender: false }, at);
        tl.fromTo(ped, { y: pedY(k) }, { y: pedY(k + 1), duration: Math.min(0.3, step * 0.9), ease: "power2.out", immediateRender: false }, at);
      }
      shownN = to; return ob;
    };
    ob.trim = function (tl, t, to, dur) {
      var from = shownN; if (to >= from) return ob; var step = dur / (from - to);
      for (var k = from - 1, m = 0; k >= to; k--, m++) {
        var at = t + m * step;
        tl.fromTo(ob.floors[k], { opacity: 1, y: 0 }, { opacity: 0, y: -26, duration: Math.min(0.35, step * 0.9), ease: "power2.in", immediateRender: false }, at);
        tl.fromTo(ped, { y: pedY(k + 1) }, { y: pedY(k), duration: Math.min(0.35, step * 0.9), ease: "power2.inOut", immediateRender: false }, at + 0.1);
      }
      shownN = to; return ob;
    };
    return ob;
  }

  // ---------------------------------------------------------------- paper sheet (ruled), x,y = top-left
  function sheet(st, o) {
    o = o || {};
    var ob = shell(o.parent || top(st), o.x + o.w / 2, o.y + o.h / 2, 1, o.rotate || 0);
    var pcs = [{ rect: [-o.w / 2, -o.h / 2, o.w, o.h, 4], fill: o.fill || P.ivory, filter: "cut" }];
    if (o.rules !== false) for (var y = -o.h / 2 + 70; y < o.h / 2 - 20; y += 56) pcs.push({ d: "M" + (-o.w / 2 + 26) + "," + y + " L" + (o.w / 2 - 26) + "," + y, stroke: P.ledgerRule, sw: 2, flat: true });
    if (o.margin) pcs.push({ d: "M" + (-o.w / 2 + 60) + "," + (-o.h / 2 + 10) + " L" + (-o.w / 2 + 60) + "," + (o.h / 2 - 10), stroke: P.ledgerMargin, sw: 2.5, flat: true });
    WG.draw(ob.art, pcs, ob.parts);
    ob.w = o.w; ob.h = o.h;
    return ob;
  }

  // ---------------------------------------------------------------- gold coin
  function coin(parent, x, y, r) {
    var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")", opacity: 0 }, parent);
    WG.draw(g, [
      { circle: [0, 0, r], fill: P.gold },
      { circle: [0, 0, r - 5], stroke: P.goldDeep, sw: 3, flat: true },
      { d: "M" + (-r * 0.35) + "," + (-r * 0.1) + " L" + (r * 0.35) + "," + (-r * 0.1) + " M" + (-r * 0.35) + "," + (r * 0.2) + " L" + (r * 0.35) + "," + (r * 0.2), stroke: P.goldDeep, sw: 3, flat: true }
    ]);
    return g;
  }
  // coins travel on an arc from a to b, staggered; each fades out on arrival
  function coinRun(tl, parent, t, a, b, n, o) {
    o = o || {};
    var dur = o.dur || 0.9, gap = o.gap || 0.16, lift = o.lift || 160;
    for (var i = 0; i < n; i++) {
      var c = coin(parent, 0, 0, o.r || 26), tgt = o.targets ? o.targets[i % o.targets.length] : b;
      (function (c, tgt, at) {
        var px = { v: 0 };
        tl.fromTo(px, { v: 0 }, { v: 1, duration: dur, ease: "power1.inOut", immediateRender: false, onUpdate: function () {
          var v = px.v, x = a[0] + (tgt[0] - a[0]) * v, y = a[1] + (tgt[1] - a[1]) * v - Math.sin(v * Math.PI) * lift;
          c.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")");
          c.setAttribute("opacity", v <= 0 ? 0 : v >= 1 ? 0 : 1);
        } }, at);
      })(c, tgt, t + i * gap);
    }
  }

  // ---------------------------------------------------------------- Chile's flag (white over red, blue canton, white star)
  function chileFlag(st, o) {
    o = o || {};
    var w = o.w || 210, h = w * 2 / 3, ob = shell(o.parent || top(st), o.x, o.y, 1);
    var sp = [], R = h * 0.17, r2 = R * 0.38;
    for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r2 : R; sp.push((i ? "L" : "M") + f2(h / 4 + Math.cos(a) * rr) + "," + f2(-h * 1.6 + h / 4 + Math.sin(a) * rr)); }
    // x,y = foot of the pole; cloth hangs from the top of the pole (pole height 1.6h)
    WG.draw(ob.art, [
      { rect: [-7, -h * 1.6 - 10, 8, h * 1.6 + 10, 2], fill: P.woodDark },
      { group: [
        { rect: [0, -h * 1.6, w, h / 2], fill: "#F4F1E8" },
        { rect: [0, -h * 1.6 + h / 2, w, h / 2], fill: "#C8312B" },
        { rect: [0, -h * 1.6, h / 2, h / 2], fill: "#2F4F8F" },
        { d: sp.join("") + "Z", fill: "#F4F1E8", solid: true }
      ] },
      { ellipse: [0, 2, 26, 7], fill: P.woodDark }
    ]);
    return ob;
  }

  // ---------------------------------------------------------------- hourglass on a paper card, optional text under it
  // x,y = card centre. Returns { ob, hg } (hg = WG.hourglass, use hg.run).
  function hourglassCard(st, o) {
    o = o || {};
    var w = o.w || 300, h = o.h || (o.text ? 420 : 340), ob = shell(o.parent || top(st), o.x, o.y, o.scale || 1, o.rotate || 0);
    WG.draw(ob.art, [{ rect: [-w / 2, -h / 2, w, h, 8], fill: P.card, filter: "cut" }]);
    var hg = WG.hourglass(st, { parent: ob.art, x: 0, y: o.text ? -50 : 0, size: o.hgSize || 230, level: o.level != null ? o.level : 1, paper: false });
    if (o.text) WG.draw(ob.art, [{ text: o.text, y: h / 2 - 44, size: o.textSize || 46, weight: 700, fill: P.ink }], ob.parts);
    ob.hg = hg;
    return ob;
  }

  // ---------------------------------------------------------------- an outlined mountain peak (Mont Blanc) — grey-blue rock, no snow
  function peak(st, o) {
    o = o || {};
    var h = o.h || 400, w = o.w || 420, ob = shell(o.parent || top(st), o.x, o.y, 1);
    WG.draw(ob.art, [
      { d: "M" + (-w / 2) + ",0 L" + (-w * 0.34) + "," + (-h * 0.38) + " L" + (-w * 0.22) + "," + (-h * 0.5) + " L" + (-w * 0.1) + "," + (-h * 0.82) + " L0," + (-h) + " L" + (w * 0.12) + "," + (-h * 0.86) + " L" + (w * 0.2) + "," + (-h * 0.66) + " L" + (w * 0.3) + "," + (-h * 0.6) + " L" + (w / 2) + ",0Z", fill: "#8597A6" },
      { d: "M0," + (-h) + " L" + (w * 0.06) + "," + (-h * 0.72) + " L" + (-w * 0.02) + "," + (-h * 0.5) + " L" + (w * 0.1) + "," + (-h * 0.3), stroke: "#5F7180", sw: 3, flat: true }
    ]);
    return ob;
  }

  // ---------------------------------------------------------------- altitude scale: a vertical paper ruler from y0 (sea level) up to y1
  function altScale(st, o) {
    var ob = shell(o.parent || top(st), o.x, o.y0, 1), H = o.y0 - o.y1;
    var pcs = [{ rect: [-16, -H - 10, 32, H + 20, 4], fill: P.ivory }];
    for (var i = 0; i <= 5; i++) { var y = -H * i / 5; pcs.push({ d: "M-16," + f2(y) + " L" + (i % 5 ? 2 : 16) + "," + f2(y), stroke: P.ink, sw: 3, flat: true }); }
    WG.draw(ob.art, pcs);
    ob.H = H;
    gsap.set(ob.body, { opacity: 0 });
    ob.rise = function (tl, t, dur) {
      tl.fromTo(ob.body, { scaleY: 0, opacity: 0, transformOrigin: "50% 100%" }, { scaleY: 1, opacity: 1, transformOrigin: "50% 100%", duration: dur || 1, ease: "power2.out", immediateRender: false }, t);
      return ob;
    };
    return ob;
  }

  // ---------------------------------------------------------------- a dashed level line (summit → Mont Blanc)
  function dashLine(parent, x0, y0, x1, y1, color) {
    var p = S("path", { d: "M" + x0 + "," + y0 + " L" + x1 + "," + y1, stroke: color || P.goldBright, "stroke-width": 4, "stroke-dasharray": "14 10", fill: "none", "stroke-linecap": "round" }, parent);
    var L = Math.hypot(x1 - x0, y1 - y0);
    return { el: p, draw: function (tl, t, dur) {
      var m = S("path", { d: "M" + x0 + "," + y0 + " L" + x1 + "," + y1, stroke: "#fff", "stroke-width": 12, fill: "none" }, null);
      var id = "c4m" + Math.round(x0 * 7 + y0 * 13 + x1 + y1), mk = S("mask", { id: id, maskUnits: "userSpaceOnUse", x: 0, y: 0, width: 1920, height: 1080 }, parent);
      mk.appendChild(m); m.setAttribute("stroke-dasharray", L + " " + (L + 10)); m.setAttribute("stroke-dashoffset", L);
      p.setAttribute("mask", "url(#" + id + ")");
      tl.fromTo(m, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.8, ease: "power2.inOut", immediateRender: false }, t);
    } };
  }

  // ---------------------------------------------------------------- mono label that enters with fadeUp and leaves with a lift
  function lab(st, xy, text, o) {
    var l = WG.label(o && o.parent || st.top, xy, text, Object.assign({ anchor: "middle", size: 34 }, o || {}));
    return l;
  }
  function chip(st, text, o) {
    var c = Kit.chip(st, text, o || {});
    var tx = c.el.querySelector(".kit-chip-text"); if (tx) tx.style.fontSize = "30px";
    gsap.set(c.el, { opacity: 0 });
    return c;
  }

  // HTML cards (WG.card / WG.quote) must exit by their outer element, not their body
  function K(x) { return Array.isArray(x) ? x.map(K) : (x && x.sheet && x.el ? x.el : x); }
  window.C4 = { K: K, S: S, shell: shell, ministry: ministry, sheet: sheet, coin: coin, coinRun: coinRun, chileFlag: chileFlag,
    hourglassCard: hourglassCard, peak: peak, altScale: altScale, dashLine: dashLine, lab: lab, chip: chip };
})();
