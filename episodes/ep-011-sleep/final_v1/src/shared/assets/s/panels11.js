/* ep-011: the five chapters as five full pictures: v7/panels7.js (The Freezer) with this film's pictures, names, colours and squares. window.PANELS, load after s/places.js. How the cards work: see panels7.js. */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, E = V4.E, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land;
var NAMES = ["Temple", "Drum", "Cave", "Tomato fight", "New ending"], COVER = ["#B5673F", "#4C6E8A", "#6A5949", "#B5483A", "#C8963A"], DARK = [1, 1, 1, 0, 0];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  function sky(st, g, c, list) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, c) }, g); SPACE.sheets(st, g, list, { x0: -1000, x1: 1000, top: -60 }); }

  // snow that sinks slowly
  function SNOW(g, n, seed) { var r = Kit.rng(seed), P = [], e = []; for (var i = 0; i < n; i++) { P.push([r() * 1960 - 980, r() * 1100, 14 + 26 * r(), r() * 6.28, 2.6 + 3.4 * r()]); e.push(S("circle", { r: f2(P[i][4]), fill: "#FFFFFF", opacity: 0.85 }, g)); } return function (t) { P.forEach(function (p, i) { e[i].setAttribute("cx", f2(p[0] + 16 * Math.sin(t * 0.7 + p[3]))); e[i].setAttribute("cy", f2((p[1] + p[2] * t) % 1110 - 10)); }); }; }

  var pap = function (st, c) { return Kit.paperFill(st.svg, c); };
  var PIC = [
    // 1: the temple at dusk, a flame between its columns
    function (st, g) {
      var D = S("g", { transform: "translate(-960,0)" }, g); GPS.sky(D, "dusk"); var tw = V4.stars(g, "p111", 46, [-960, 0, 960, 250]), hl = S("g", null, g); [["#6C5A5E", 760, 90, 330], ["#5B5048", 830, 46, 260]].forEach(function (q, i) { var d = "M-1000,1200", x; for (x = -1000; x <= 1000; x += 40) d += " L" + x + "," + f2(q[1] - q[2] * Math.sin(x / q[3] + 1 + i * 2)); SLP.up(hl, d + " V1200 Z", q[0]); }); SLP.up(g, "M-1000,1200 V880 Q-300,846 0,850 Q400,846 1000,888 V1200 Z", "#7C6A4C");
      var tr = [[-760, 900, 360], [-620, 918, 280], [650, 908, 330], [800, 926, 400], [-900, 930, 300]].map(function (q) { var c = SLP.cypress(g, q[2]); c.at(q[0], q[1]); return c; }), T = SLP.temple(g, 1040);
      return function (t, k) { tw(t); T.paint(t); T.at(0, mix(800, 936, k), { s: mix(0.315, 0.86, k) }); tr.forEach(function (c, i) { V4.op(c.g, k > 0.12 ? seg(k, 0.12, 0.3) : 0); c.sway(t + i); }); };
    },
    // 2: the drum of white paper turns, the pens draw round it
    function (st, g) {
      SLP.box(g, -1000, -40, 2000, 1200, "#2F4A5E"); SLP.box(g, -1000, 850, 2000, 400, "#22384A"); SLP.box(g, -1000, 842, 2000, 12, "#1B2E3E"); var gl = SLP.halo(g, "#F6E3B4", 760), D = SLP.drum(g, 1560, { sw: 3.4, gap: 21 }); return function (t, k) { gl.at(0, 520, 0.36); D.at(0, mix(520, 560, k), { s: mix(1.02, 1, k) }); D.paint(t * 0.16, 0.56 + 0.012 * t % 0.3, SLP.WAVE.light, 0); };
    },
    // 3: a lantern swings in the dark
    function (st, g) {
      var D = S("g", { transform: "translate(-960,0)" }, g); SLP.cave(D, { seed: "p113" }); var dk = S("rect", { x: -1000, y: -40, width: 2000, height: 1200, fill: "#14110F", opacity: 0.62 }, g), hold = S("g", null, g), ln = SLP.lantern(hold, 330); SLP.line(hold, "M0,-900 V0", "#8E6C2C", 7); return function (t, k) { var r = 7 * Math.sin(t * 1.5); hold.setAttribute("transform", "translate(0," + f2(mix(330, 390, k)) + ") rotate(" + f2(r) + " 0 -360) scale(" + f2(mix(0.86, 1.1, k) * 100) / 100 + ")"); ln.paint(t, 1, 1.25); };
    },
    // 4: a tomato comes flying in, lands and rolls a little
    function (st, g) {
      SLP.box(g, -1000, -40, 2000, 1200, "#7FAFA3"); [120, 330, 540].forEach(function (y) { SLP.box(g, -1000, y, 2000, 5, "#72A195"); }); SLP.box(g, -1000, 790, 2000, 60, "#A9713F", { filter: SLP.lift(g) }); SLP.box(g, -1000, 850, 2000, 400, "#7A5236"); var ot = [[-640, 742, 60, 20], [-520, 738, 66, -30], [610, 742, 60, 40], [735, 736, 68, 5]].map(function (q) { var a = SLP.tomato(g, q[2]); a.at(q[0], q[1], { r: q[3] }); return a; }), sh = S("ellipse", { rx: 110, ry: 13, fill: "#3A2417", opacity: 0.28 }, g), T = SLP.tomato(g, 128);
      return function (t, k, go) { var u = go > 0 ? clamp((go - 0.35) / 0.75, 0, 1) : 1, w = Math.max(0, go - 1.1), x = mix(-1100, 0, u) + (go > 0 ? 52 * Math.exp(-1.6 * w) * Math.sin(3.2 * w) : 9 * Math.sin(t * 1.3)), y = 676 - (u < 1 ? 560 * 4 * u * (1 - u) * 0.8 : 0), e = go > 0 && u < 1 && k > 0.4; T.at(k > 0.4 || go <= 0 ? x : 0, y, { r: (go > 0 ? -300 * (1 - u) : 0) + x * 0.45, s: mix(0.92, 1, k) }); sh.setAttribute("cx", f2(x)); sh.setAttribute("cy", 792); V4.op(sh, e ? 0 : 0.28); };
    },
    // 5: a pencil draws a line, and the line becomes a wave
    function (st, g) {
      SLP.box(g, -1000, -40, 2000, 1200, "#D8B778"); SLP.up(g, SLP.rr(-930, 60, 1860, 1100, 8), "#FDFBF4"); var ln = S("path", { fill: "none", stroke: "#3E7296", "stroke-width": 13, "stroke-linecap": "round", "stroke-linejoin": "round" }, g), l2 = S("path", { fill: "none", stroke: "#8FB6CC", "stroke-width": 8, "stroke-linecap": "round" }, g), pc = SLP.pencil(g, 470);
      return function (t, k) { var v = 120, f = function (x) { return 74 * Math.sin(x / 78) + 16 * Math.sin(x / 31 + 1); }, tip = mix(30, 180, k), d = "", e = "", x; for (x = -960; x <= tip; x += 8) { var y = 590 + f(x + t * v); d += (d ? "L" : "M") + f2(x) + "," + f2(y); if (x < tip - 60) e += (e ? "L" : "M") + f2(x) + "," + f2(y + 62); } ln.setAttribute("d", d); l2.setAttribute("d", e); pc.at(tip, 590 + f(tip + t * v), { r: 46 + 3 * Math.sin(t * 2.1) }); };
    }
  ];

  function rects(w) { var sum = w.reduce(function (a, b) { return a + b; }, 0), u = (X1 - X0 - 4 * GAP) / sum, x = X0; return w.map(function (v) { var r = { x: x, y: Y, w: v * u, h: H }; x += v * u + GAP; return r; }); }

  function deck(st, parent, o) {
    o = o || {}; var lift = Kit.filter(st.svg, "lift"), paper = function (c) { return Kit.paperFill(st.svg, c); };
    var cards = PIC.map(function (fn, i) {
      var id = "pn-" + st.ctx.id + "-" + i, g = S("g", null, parent), fr = S("rect", { rx: 7, fill: paper("#FBF6EA"), filter: lift }, g), cr = S("rect", { rx: 3 }, S("clipPath", { id: id }, st.ctx.defs)), w = S("g", { "clip-path": "url(#" + id + ")" }, g), pg = S("g", null, w), c = { g: g, fr: fr, cr: cr, pg: pg, pic: fn(st, pg) };
      if (o.covers) { c.cv = S("g", null, w); S("rect", { x: -700, y: Y - 40, width: 1400, height: H + 80, fill: paper(COVER[i]), filter: lift }, c.cv); S("rect", { x: -700, y: Y + H + 26, width: 1400, height: 15, fill: paper("#F4EFE2") }, c.cv); c.num = V4.txt(c.cv, String(i + 1), { size: 300, fill: "#F9F2E1" }); }
      return c;
    });
    return { cards: cards, paint: function (t, i, r, q) {
      q = q || {}; var c = cards[i], k = clamp((r.w - W0) / (W1 - W0), 0, 1), cx = r.x + r.w / 2, z = q.zoom || 1, b = 11; V4.op(c.g, q.o == null ? 1 : q.o); if (q.o === 0) return;
      [[c.fr, b], [c.cr, 0]].forEach(function (e) { e[0].setAttribute("x", f2(r.x - e[1])); e[0].setAttribute("y", f2(r.y - e[1])); e[0].setAttribute("width", f2(Math.max(1, r.w + 2 * e[1]))); e[0].setAttribute("height", f2(r.h + 2 * e[1])); });
      c.pg.setAttribute("transform", "translate(" + f2(cx) + "," + f2(r.y - mix(Y, -14, k) + (1 - z) * 620) + ") scale(" + z.toFixed(4) + ")"); if (!c.cv || q.lift > 0) c.pic(t, k, q.go || 0);
      if (c.cv) { var up = q.lift || 0; V4.op(c.cv, up >= 1 ? 0 : 1); c.cv.setAttribute("transform", "translate(" + f2(cx) + "," + f2(r.y - Y - up * (H + 60)) + ")"); var n = q.num || { s: 1, o: 1 }; c.num.at(0, Y + H / 2 + 100 * n.s, { s: n.s, o: n.o }); }
    } };
  }

  function page(parent) {
    var ttl = V4.words(parent, [["Five", 0], ["chapters", 0]], { x: 960, y: 128, size: 112 }), nm = NAMES.map(function (s) { return V4.txt(parent, s, { size: 48 }); }), rd = NAMES.map(function (s) { return V4.txt(parent, s, { size: 48, fill: C.red }); }), no = NAMES.map(function (s, i) { return V4.txt(parent, String(i + 1), { size: 27, font: "mono", w: 600, fill: "#7A6E56" }); });
    return { title: ttl, paint: function (R, q) { ttl.o(q.title == null ? 1 : q.title); R.forEach(function (r, i) { var x = r.x + r.w / 2, a = q.name ? q.name[i] : 1, c = q.red ? q.red[i] : 0, y = 972 + 12 * (1 - a); nm[i].at(x, y, { o: a * (1 - c) }); rd[i].at(x, y, { o: a * c }); no[i].at(x, 922, { o: a }); }); } };
  }

  function card(sc, o) {   // times count from the card's own start (T0), so it also works in a project of several parts (merge.py)
    var T0 = sc.A || 0; o = Object.assign({}, o, { chapter: o.chapter - T0, at: o.at - T0 }); var st = sc.st, tl = sc.tl, i = o.n - 1, cover = st.el.querySelector(".kit-bg").cloneNode(true), OPEN = 0.3, FULL = OPEN + 0.75, OUT = o.out - 0.46;
    st.el.insertBefore(cover, st.el.querySelector(".kit-vignette"));
    var svg = S("svg", { class: "kit-svg", viewBox: "0 0 1920 1080", width: 1920, height: 1080 }, cover), pg = page(svg), D = deck(st, svg), R = rects([1, 1, 1, 1, 1]); pg.title.paint(9); svg.appendChild(D.cards[i].g);
    var tag = V4.tag(svg, o.name, { size: 60, color: C.red }), head = Kit.title(st, "Chapter " + o.n, { align: "center", y: 62, size: 132 });
    cover.appendChild(head.el); head.el.setAttribute("data-layout-allow-overlap", ""); head.in(tl, o.chapter - 0.04); Kit.setReason(tl, o.chapter, i, st);
    if (DARK[i]) head.el.querySelector(".kit-title-line").style.color = C.cream;
    sc.on(function (tt) {
      var t = tt - T0, u = seg(t, OPEN, FULL, E.io3), q = t + (o.clock || 0), r = { x: mix(R[i].x, -14, u), y: mix(Y, -14, u), w: mix(R[i].w, W1, u), h: mix(H, 1108, u) }, l = land(t, o.at, 0.45);
      R.forEach(function (e, j) { if (j !== i) D.paint(q, j, e, { o: u >= 1 ? 0 : 1 }); }); D.paint(q, i, r, { go: t - FULL + 0.5, zoom: 1 + 0.035 * seg(t, FULL - 0.3, o.out + 0.6, E.sine) });
      pg.paint(R, { title: 1 - seg(t, OPEN, OPEN + 0.25), name: R.map(function () { return 1 - seg(t, OPEN, OPEN + 0.3); }), red: R.map(function (_, j) { return j === i ? seg(t, 0.12, 0.3) : 0; }) });
      tag.at(960, 262, { s: l.s, o: l.o });
    }, T0 - 1, T0 + o.out + 0.05);
    // the first scene comes in from the right behind a paper edge, as every scene does
    var es = S("svg", { viewBox: "0 0 1920 1080", width: 1920, height: 1080, style: "position:absolute;left:0;top:0;pointer-events:none" }); st.el.insertBefore(es, cover.nextSibling);
    var edge = S("rect", { x: -4, y: -20, width: 17, height: 1120, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") }, es);
    tl.fromTo(cover, { clipPath: "inset(0px 0px 0px 0px)" }, { clipPath: "inset(0px 1920px 0px 0px)", duration: 0.44, ease: "power1.inOut", immediateRender: false }, OUT);
    tl.fromTo(edge, { x: 1940 }, { x: -30, duration: 0.44, ease: "power1.inOut", immediateRender: true }, OUT); tl.set(cover, { display: "none" }, o.out); tl.set(es, { opacity: 0 }, o.out);
    var chip = st.el.querySelector(".kit-chip"); if (chip) tl.fromTo(chip, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, o.out - 0.1);
  }

  // ------------------------------------------------------------------ the five squares (kit pieces, box -56..56)
  var ICON = {
    temple: function () { return [{ d: "M-54,-20 L0,-52 L54,-20 Z", fill: "#D8B68C" }, { d: "M-50,-20 H50 V-10 H-50 Z", fill: "#B5673F", flat: true }, { d: "M-44,-10 H-30 V36 H-44 Z M-20,-10 H-6 V36 H-20 Z M6,-10 H20 V36 H6 Z M30,-10 H44 V36 H30 Z", fill: "#EFE4C9", flat: true }, { d: "M-54,36 H54 V50 H-54 Z", fill: "#D8B68C" }]; },
    drum: function () { return [{ d: "M-54,-26 H-42 V30 H-54 Z M42,-26 H54 V30 H42 Z", fill: "#59656C" }, { d: "M-43,-20 H43 V24 H-43 Z", fill: "#FBF8EE", flat: true }, { d: "M-36,2 l7,-12 8,22 8,-20 8,20 8,-22 8,20 8,-16 8,14", stroke: "#26221C", sw: 4.5, flat: true }, { d: "M14,-22 V-44 M4,-44 H26", stroke: "#B5483A", sw: 8, flat: true }]; },
    lantern: function () { return [{ d: "M-16,-32 Q0,-60 16,-32", stroke: "#8E6C2C", sw: 6, flat: true }, { d: "M-24,-34 H24 L30,-22 H-30 Z", fill: "#B48A3A" }, { d: "M-24,-22 H24 V32 H-24 Z", fill: "#F9E3A6", flat: true }, { d: "M0,-12 Q16,10 0,30 Q-16,10 0,-12 Z", fill: "#EE9A2F", flat: true, solid: true }, { d: "M-24,-22 V32 M24,-22 V32", stroke: "#8E6C2C", sw: 6, flat: true }, { d: "M-31,32 H31 L26,50 H-26 Z", fill: "#B48A3A" }]; },
    tomato: function () { return [{ d: "M-48,8 C-50,-26 -26,-38 0,-30 C26,-38 50,-26 48,8 C46,38 24,50 0,48 C-24,50 -46,38 -48,8 Z", fill: "#C8402F" }, { d: "M-34,-2 Q-32,-20 -18,-22", stroke: "#EE8A72", sw: 7, flat: true }, { d: "M0,-30 L-26,-36 L-10,-24 L-22,-8 L0,-20 L22,-8 L10,-24 L26,-36 Z", fill: "#4E7A48", flat: true }, { d: "M0,-30 Q2,-44 10,-50", stroke: "#4E7A48", sw: 7, flat: true }]; },
    pencil: function () { return [{ group: [{ d: "M-12,-40 H12 V30 H-12 Z", fill: "#E3A93A" }, { d: "M-4,-40 H4 V30 H-4 Z", fill: "#F0C263" }, { d: "M-12,-56 H12 V-46 H-12 Z", fill: "#C96A5C" }, { d: "M-12,-47 H12 V-38 H-12 Z", fill: "#A9B4B9" }, { d: "M-12,30 L0,58 L12,30 Z", fill: "#EBD3A6" }, { d: "M-5,46 L0,58 L5,46 Z", fill: "#33383F" }], transform: "rotate(40)" }]; }
  };
  V4.icons = ICON; V4.reasons = [{ icon: ICON.temple, label: "The temple" }, { icon: ICON.drum, label: "The drum" }, { icon: ICON.lantern, label: "The cave" }, { icon: ICON.tomato, label: "The tomatoes" }, { icon: ICON.pencil, label: "The ending" }];

  window.PANELS = { snow: SNOW, deck: deck, rects: rects, page: page, card: card, names: NAMES, dark: DARK };
})();
