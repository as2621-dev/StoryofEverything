/* White Gold v9, chapter 1 art: plain figures for counting, rioters, paper flames, smoke. Global: window.C1.
 * Load after kit.js and art.js. Deterministic: everything moves from the time it is given. */
(function () {
  "use strict";
  if (window.C1) return;
  var NS = "http://www.w3.org/2000/svg", P = WG.P;
  function S(tag, a, parent) { var e = document.createElementNS(NS, tag); for (var k in a || {}) if (a[k] != null) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; }
  function f2(n) { return Math.round(n * 100) / 100; }
  function flat(list) { return list.map(function (q) { return Object.assign({ flat: true }, q); }); }
  // same body as WG.person, so counting figures match the rest of the film
  var TORSO = "M-17,-84 C-22,-82 -24,-76 -24,-66 L-22,-30 L-17,0 L-4,0 L0,-34 L4,0 L17,0 L22,-30 L24,-66 C24,-76 22,-82 17,-84 C9,-88 -9,-88 -17,-84Z";
  var BODY = "M-20,-84 C-26,-82 -29,-75 -29,-66 L-27,-28 C-27,-23 -23,-21 -20,-23 L-17,0 L-4,0 L0,-34 L4,0 L17,0 L20,-23 C23,-21 27,-23 27,-28 L29,-66 C29,-75 26,-82 20,-84 C11,-88 -11,-88 -20,-84Z";
  var DRESS = "M-17,-84 C-22,-82 -23,-74 -21,-62 L-17,-48 C-26,-28 -30,-12 -32,0 L32,0 C30,-12 26,-28 17,-48 L21,-62 C23,-74 22,-82 17,-84 C9,-88 -9,-88 -17,-84Z";
  function tone(t) { return t === "red" ? [P.red, "#8E2E1C"] : t === "light" ? [P.figLight, P.figLightAccent] : [P.figDark, P.figDarkAccent]; }
  function pieces(pose, t) {
    var c = tone(t), belt = { d: "M-23,-46 L23,-46 L22.6,-40 L-22.6,-40Z", fill: c[1] }, head = { circle: [0, -102, 14], fill: c[0] };
    if (pose === "arms") return [{ d: "M-17,-78 L-33,-114", stroke: c[0], sw: 11 }, { d: "M17,-78 L31,-116", stroke: c[0], sw: 11 }, { d: TORSO, fill: c[0] }, belt, head];
    return [{ d: BODY, fill: c[0] }, belt, head];
  }
  function slot(parent, x, y, s) { var w = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") scale(" + f2(s) + ")" }, parent); return { wrap: w, g: S("g", null, w), x: x, y: y, s: s }; }
  // a counting figure, feet at (x, y). Put many in one group that carries the paper filter.
  function fig(parent, x, y, s, o) { o = o || {}; var q = slot(parent, x, y, s); WG.draw(q.g, flat(pieces(o.pose || "stand", o.tone))); return q; }

  // a plain loaf, base at (x, y)
  function loaf(parent, x, y, s) {
    var q = slot(parent, x, y, s);
    WG.draw(q.g, flat([{ d: "M-40,-6 C-46,-38 -22,-56 0,-56 C22,-56 46,-38 40,-6 C26,-1 -26,-1 -40,-6Z", fill: P.loaf }, { d: "M-30,-32 C-22,-48 22,-48 30,-32 C16,-41 -16,-41 -30,-32Z", fill: P.loafLight },
      { d: "M-20,-24 L-10,-40 M-2,-22 L8,-40 M16,-22 L24,-36", stroke: P.loafDark, sw: 4 }]));
    return q;
  }

  // ---- flames: a leaf-shaped tongue in three papers, redrawn in steps (stop motion)
  var FL = ["#B5361F", "#E0692B", "#F4B24A"];
  function tongue(w, h, sway) {
    return "M" + f2(-w * 0.5) + ",0 C" + f2(-w * 0.68) + "," + f2(-h * 0.34) + " " + f2(-w * 0.12 + sway * 0.4) + "," + f2(-h * 0.52) + " " + f2(sway) + "," + f2(-h) +
      " C" + f2(w * 0.2 + sway * 0.5) + "," + f2(-h * 0.6) + " " + f2(w * 0.7) + "," + f2(-h * 0.32) + " " + f2(w * 0.5) + ",0 C" + f2(w * 0.3) + "," + f2(h * 0.06) + " " + f2(-w * 0.3) + "," + f2(h * 0.06) + " " + f2(-w * 0.5) + ",0Z";
  }
  function flame(parent, x, y, w, h, seed) {
    var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")" }, parent), el = FL.map(function (c) { return S("path", { fill: Kit.paperFill(parent, c) }, g); });
    var k = { v: 1 };
    return { g: g, set: function (t, scale) {
      var n = Math.floor(t * 10), s = scale == null ? 1 : scale;
      el.forEach(function (p, i) {
        var a = Kit.hash2(seed + i * 7, n), b = Kit.hash2(seed + i * 7 + 3, n), m = [1, 0.72, 0.42][i];
        p.setAttribute("d", tongue(w * m * s * (0.94 + 0.12 * b), h * m * s * (0.82 + 0.3 * a), w * m * s * (b - 0.5) * 0.7));
      });
      g.setAttribute("visibility", s < 0.02 ? "hidden" : "visible");
    } };
  }
  function fire(parent, x, y, w, h, seed, tongues) { // several tongues on one base
    var g = S("g", { filter: Kit.filter(parent, "piece") }, parent), list = (tongues || [[-0.34, 0.5, 0.62], [0.32, 0.5, 0.7], [-0.12, 0.6, 1], [0.14, 0.52, 0.82]]).map(function (q, i) { return flame(g, x + q[0] * w, y, q[1] * w, q[2] * h, seed + i * 31); });
    return { g: g, set: function (t, s) { list.forEach(function (f) { f.set(t, s); }); } };
  }
  function embers(parent, x, y, n, w, h, seed) {
    var g = S("g", null, parent), e = [];
    for (var i = 0; i < n; i++) e.push(S("circle", { r: f2(2.5 + 3 * Kit.hash2(seed, i)), fill: i % 3 ? "#F4B24A" : "#FCE59E" }, g));
    return { g: g, set: function (t, k) { e.forEach(function (c, i) {
      var L = 1.3 + 1.2 * Kit.hash2(seed + 1, i), p = ((t + 9 * Kit.hash2(seed + 2, i)) % L) / L, x0 = (Kit.hash2(seed + 3, i) - 0.5) * w;
      c.setAttribute("cx", f2(x + x0 + Math.sin(p * 5 + i) * 22 + p * 30)); c.setAttribute("cy", f2(y - p * h)); c.setAttribute("opacity", f2((k == null ? 1 : k) * Math.min(1, p * 8) * (1 - p)));
    }); } };
  }
  function smoke(parent, x, y, n, h, seed, o) {
    o = o || {}; var g = S("g", null, parent), e = [];
    for (var i = 0; i < n; i++) e.push(S("circle", { fill: o.color || "#2B2733" }, g));
    return { g: g, set: function (t, k) { e.forEach(function (c, i) {
      var L = o.life || 3.4, p = ((t + 50 + i * L / n) % L) / L;
      c.setAttribute("cx", f2(x + (o.drift == null ? 90 : o.drift) * p * p + Math.sin(p * 4 + i * 2.1 + seed) * 14)); c.setAttribute("cy", f2(y - p * h));
      c.setAttribute("r", f2((o.r0 || 14) + p * (o.r1 || 46))); c.setAttribute("opacity", f2((k == null ? 1 : k) * (o.alpha || 0.42) * Math.min(1, p * 6) * (1 - p)));
    }); } };
  }

  // ---- rioters: feet at (x, y); the raised arm carries the prop and swings from the shoulder
  function rioter(parent, x, y, s, o) {
    o = o || {}; var q = slot(parent, x, y, s), c = o.color || P.figDark, a = o.accent || P.figDarkAccent, parts = {}, wood = "#7E5836";
    WG.draw(q.g, flat([{ d: "M-17,-78 L-31,-58 L-15,-45", stroke: c, sw: 11 }]));                       // back arm, fist at the chest
    var arm = S("g", null, q.g), PROP = {
      torch: [{ d: "M25,-104 L36,-170", stroke: wood, sw: 7 }, { d: "M30,-168 L43,-166 L42,-152 L31,-154Z", fill: "#4A3524" }],
      fork: [{ d: "M20,-70 L38,-196", stroke: wood, sw: 5 }, { d: "M27,-214 L29,-196 C30,-190 47,-188 48,-194 L50,-212 M38.5,-214 L38,-192", stroke: "#9BA0A3", sw: 4 }],
      club: [{ d: "M24,-102 L50,-158", stroke: wood, sw: 10 }],
      board: [{ d: "M22,-84 L34,-206", stroke: wood, sw: 6 }, { d: "M-26,-262 L92,-268 L95,-206 L-23,-200Z", fill: P.ivory, name: "board" }],
      loaf: [{ d: "M8,-124 C4,-146 18,-156 32,-156 C46,-156 60,-146 56,-124 C46,-120 18,-120 8,-124Z", fill: P.loaf }, { d: "M20,-132 L26,-146 M32,-132 L38,-146", stroke: P.loafDark, sw: 3 }],
      fist: []
    }[o.prop || "fist"];
    WG.draw(arm, flat([{ d: "M17,-78 L33,-94 L28,-122", stroke: c, sw: 11 }].concat(PROP, [{ circle: [28, -122, 7.5], fill: c }])), parts);
    if (o.text) WG.draw(arm, flat([{ text: o.text, x: 35, y: -221, size: 36, font: "mono", weight: 700, fill: P.red, transform: "rotate(-3 35 -234)" }]));
    WG.draw(q.g, flat([{ d: o.woman ? DRESS : TORSO, fill: c }, { d: "M-22,-47 L22,-47 L21.5,-41 L-21.5,-41Z", fill: a }, { circle: [0, -102, 14], fill: c }]));
    if (o.woman) WG.draw(q.g, flat([{ d: "M-17,-100 C-20,-122 20,-122 17,-100 C9,-107 -9,-107 -17,-100Z", fill: "#CFC4A8" }]));
    else if (o.hat === "cap") WG.draw(q.g, flat([{ d: "M-15,-106 C-14,-121 14,-121 15,-106 L23,-104 L22,-101 L-15,-103Z", fill: a }]));
    else if (o.hat === "tri") WG.draw(q.g, flat([{ d: "M-24,-107 C-12,-114 12,-114 24,-107 L14,-122 C6,-126 -6,-126 -14,-122Z", fill: a }]));
    var fl = o.prop === "torch" ? flame(arm, 37, -164, 24, 52, (o.seed || 1) * 13) : null, ph = Kit.hash2(o.seed || 1, 5) * 6.28;
    q.set = function (t, dx) {
      var n = Math.floor(t * 9) / 9;                                                                      // stop motion on nines
      q.g.setAttribute("transform", "translate(" + f2((dx || 0) / s) + "," + f2(-Math.abs(Math.sin(n * 5.2 + ph)) * 7) + ") rotate(" + f2(Math.sin(n * 2.6 + ph) * 2.2) + ")");
      arm.setAttribute("transform", "rotate(" + f2(Math.sin(n * (o.prop === "board" ? 5 : 7) + ph) * (o.prop === "board" ? 6 : 15)) + " 17 -78)");
      if (fl) fl.set(t + ph);
    };
    return q;
  }
  window.C1 = { S: S, f2: f2, flat: flat, slot: slot, fig: fig, loaf: loaf, pieces: pieces, flame: flame, fire: fire, embers: embers, smoke: smoke, rioter: rioter };
})();
