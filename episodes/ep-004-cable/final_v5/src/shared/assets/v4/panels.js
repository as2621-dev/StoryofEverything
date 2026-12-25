/* ep-004 v4: the five chapters as five full pictures. window.PANELS, load after cables.js.
 * Every picture is drawn round x = 0 (half width 980) at frame heights 0..1080 and holds at any window size:
 * k = 0 is a 345 px card on the "Five chapters" page, k = 1 is the whole frame.
 *   PANELS.deck(st, parent, { covers })  .paint(t, i, rect, { lift, num, o, go, zoom })   one card: its window, its cover, its picture
 *   PANELS.rects([5 weights])            the five card windows for those widths
 *   PANELS.page(parent)                  the page around the cards: .paint(rects, { title, name: [5], red: [5] })
 *   PANELS.card(sc, { n, name, chapter, at, out, clock })   a chapter opening: the page, then card n grows to the whole frame,
 *       "Chapter n" lands at `chapter`, the name at `at`, and the first scene comes in behind a paper edge just before `out`     */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, E = V4.E, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land;
  var NAMES = ["Pigeon", "Telegraph", "Cable", "Glass", "Satellite"], COVER = ["#D09A45", "#B9603A", "#4F8096", "#2F857A", "#23394F"], DARK = [0, 0, 0, 1, 1];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  function sky(st, g, c, list) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, c) }, g); SPACE.sheets(st, g, list, { x0: -1000, x1: 1000, top: -60 }); }
  function shift(g, y) { g.setAttribute("transform", "translate(0," + f2(y) + ")"); }

  var PIC = [
    // 1: the pigeon over the roofs of Brussels, its red dotted path behind it
    function (st, g) {
      sky(st, g, "#F6DFAE", [["#F3E7C9", 650, 0.4], ["#DFE6D7", 515, 1.6], ["#C6DAD9", 365, 2.9], ["#AFCCD3", 205, 4.1]]);
      S("circle", { cx: 640, cy: 640, r: 118, fill: Kit.paperFill(st.svg, "#F3C262") }, g);
      var cl = V4.clouds(g, [[1, -900, 420, 440, 11], [4, 60, 330, 230, 9], [3, 520, 300, 380, 8]]), town = S("g", null, g);
      V4.strip(town, "brussels", { w: 2208, x: 330 - 0.372 * 2208, y: 130, tiles: [-1, 0] });
      var dots = S("path", { fill: "none", stroke: C.red, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "0.1 24" }, g), b = V4.bird(g, { w: 420 });
      return function (t, k) {
        cl(t); shift(town, mix(-172, 0, k)); var x = mix(6, -300, k), y = mix(462, 590, k) + 8 * Math.sin(t * 1.7), s = mix(0.72, 0.96, k);
        dots.setAttribute("d", "M" + f2(x - 150 * s) + "," + f2(y + 34 * s) + " Q" + f2(x - 420 * s) + "," + f2(y + 90 * s) + " -1010," + f2(y + mix(150, 210, k))); dots.setAttribute("stroke-dashoffset", f2(-(t * 170) % 24.1));
        b.paint({ x: x, y: y, s: s, r: -5, p: t * 3.2 });
      };
    },
    // 2: the wire beside the railway, copper sparks on it
    function (st, g) {
      sky(st, g, "#F1EBD2", [["#E1E7D6", 610, 0.9], ["#CADDDB", 450, 2.2], ["#B1CDD4", 270, 3.6]]);
      var cl = V4.clouds(g, [[2, -760, 400, 430, 9], [4, -110, 330, 220, 7], [1, 420, 360, 460, 8]]), L = S("g", null, g);
      V4.strip(L, "fields", { w: 2208, x: -1524, y: -119, tiles: [0, 1] });
      var pl = V4.poleLine(L, { xs: [-1240, -600, 40, 680, 1320], y: 974, h: 600, sag: 58 }), f = V4.flow(L, pl.P, { color: C.copperLight, r: 7.5, gap: 118, halo: 0.42 }), tr = V4.pic(L, "train", { w: 1500, ax: 0, ay: 0.97 });
      return function (t, k, go) { cl(t); shift(L, mix(-126, 0, k)); f.paint(t * 330, 0, pl.P.L); tr.at(1010 - 470 * Math.max(0, go), 1012 + 1.2 * Math.sin(t * 19), { o: go > 0 ? 1 : 0 }); };
    },
    // 3: the great ship lays the cable down to the sea floor
    function (st, g) {
      sky(st, g, "#F5E6C2", [["#E8E8D3", 470, 0.6], ["#CFDFDA", 330, 2.4], ["#B5CFD5", 170, 3.9]]);
      var cl = V4.clouds(g, [[3, -820, 330, 400, 8], [4, -330, 420, 230, 7]]), D = S("g", null, g);
      var back = V4.sea(D, { x0: -1020, x1: 1020, y: 606, rows: 1, wl: 150, amp: 9, to: 760, colors: [C.sea[0]] }), sm = [0.352, 0.42, 0.495, 0.56, 0.65].map(function (u, i) { return FX.smoke(D, { n: 9, rise: 150, drift: -210, r0: 7, r1: 34, speed: 0.26, wide: 10, seed: "pn" + i, colors: ["#8C949A", "#777F86"] }); });
      var ship = V4.pic(D, "great-eastern", { w: 1010, ax: 0.022, ay: 0.965 }), front = V4.sea(D, { x0: -1020, x1: 1020, y: 634, rows: 1, wl: 170, amp: 9, to: 760, colors: [C.sea[1]] });
      var deep = V4.deep(D, { x0: -1000, x1: 1000, y: 668, to: 1400, at: [0, 86, 172, 262], colors: [C.sea[2], C.sea[3], C.sea[4], C.sea[5]] }); V4.strip(D, "seafloor", { w: 1000, x: 0, y: 1100 - 563, tiles: [-1, 0] });
      S("rect", { x: -1000, y: 1096, width: 2000, height: 300, fill: Kit.paperFill(st.svg, "#141F30") }, D);
      var P = V4.path(V4.curve([[-112, 582], [-119, 650], [-122, 740], [-128, 830], [-152, 920], [-236, 978], [-420, 992], [-700, 984], [-1020, 990]], 12)), w = V4.wire(D, P, [["#1B1712", 21], ["#8B9196", 14], ["#C3C8CA", 4, 0.8]]), f = V4.flow(D, P, { color: C.copperLight, r: 6.5, gap: 74, halo: 0.5 });
      return function (t, k) { cl(t); shift(D, mix(-168, 0, k)); back.paint(t); front.paint(t); deep.paint(t); var by = 632 + 4 * Math.sin(t * 1.1); ship.at(-112, by, { r: 0.35 * Math.sin(t * 0.9) }); sm.forEach(function (q, i) { q.paint(t + i * 0.7, -112 + 1010 * ([0.352, 0.42, 0.495, 0.56, 0.65][i] - 0.022), by - 286 * 0.5, 0.75); }); w.draw(0, P.L); f.paint(t * 250, 0, P.L); };
    },
    // 4: the glass cable on the sea floor, cut open: light comes out of the threads. It stands in the card and swings level as the card opens
    function (st, g) {
      S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, "#264459") }, g);
      var deep = V4.deep(g, { x0: -1000, x1: 1000, y: -40, to: 1300, at: [0, 250, 470, 690], colors: ["#264459", "#1E384C", "#182D40", "#132536"] }), sp = V4.stars(g, "pn4", 90, [-980, 40, 980, 860], "#9CC9D2"); V4.strip(g, "seafloor", { w: 1300, x: -650, y: 1100 - 731, tiles: [-1, 0, 1] });
      var G = S("g", null, g), gl = V4.glow(G, "teal", 420), th = []; for (var i = 0; i < 7; i++) { var v = i - 3, P = V4.path(V4.curve([[430, v * 7], [520, v * 13], [660, v * 40], [820, v * 78], [980 - 14 * v * v, v * 104]], 14)); th.push([V4.wire(G, P, [["#6F9C98", 13], ["#EAF5F2", 8.5]]), V4.flow(G, P, { color: "#4FD0BD", r: 4, gap: 70, dash: 42, halo: 0.4 }), V4.glow(G, "teal", 74), V4.glow(G, "white", 22), P]); }
      var cab = CableCutaway(st, { parent: G, x: 0, y: 0, scale: 1, variant: "today", x0: -1700, steps: { armour: 0, coat: 250, copper: 370, glass: 470 } }); cab.layers.glass.lights.setAttribute("opacity", 1);
      return function (t, k) {
        deep.paint(t); sp(t); var q = E.sine(k); G.setAttribute("transform", "translate(" + f2(mix(0, -440, q)) + "," + f2(mix(806, 690, q)) + ") rotate(" + f2(mix(-90, -6, q) + 0.8 * Math.sin(t * 0.9)) + ") scale(" + mix(0.585, 0.98, q).toFixed(4) + "," + mix(0.455, 0.98, q).toFixed(4) + ")"); // in the card the fan is a little narrower, so its lights stay inside
        gl.at(690, 0, 0.5 + 0.08 * Math.sin(t * 2.1), 1); th.forEach(function (h, i) { h[1].paint(t * 420 + i * 31, 0, h[4].L); var e = h[4].at(1), u = 0.72 + 0.28 * Math.sin(t * 6.3 + i * 1.7); h[2].at(e[0], e[1], u, 1); h[3].at(e[0], e[1], u, 1); });
      };
    },
    // 5: the satellite over the edge of the Earth
    function (st, g) {
      sky(st, g, "#24425A", [["#1C3449", 740, 0.7], ["#162A3C", 560, 2.1], ["#112231", 350, 3.3], ["#0D1A27", 150, 4.4]]);
      var s1 = V4.stars(g, "pn5", 170, [-980, 0, 980, 860]), s2 = SPACE.bigStars(g, "pn5b", 13, [-940, 60, 940, 700]), W = S("g", null, g), L = SPACE.limb(st, W, { x: 0, y: 2590, r: 1700, land: [[-33, -13], [-4, 15], [23, 38]] });
      var li = [[-27, -26], [-21, -20], [-17, -34], [-1, -30], [3, -18], [7, -36], [11, -22], [27, -26], [31, -18]].map(function (q) { return [V4.glow(W, "warm", 26), L.on(q[0], q[1])]; }), rd = V4.radio(g, { n: 9, w: 8, speed: 230, gap: 56, spread: 0.36 }), gl = V4.glow(g, "teal", 130), s = SPACE.sat(g, 640);
      return function (t, k) {
        s1(t); s2(t); shift(W, mix(-178, 0, k)); li.forEach(function (q, i) { q[0].at(q[1][0], q[1][1], 0.8 + 0.2 * Math.sin(t * 3 + i), 1); });
        var y = mix(420, 545, k) + 6 * Math.sin(t * 1.5), z = mix(0.52, 1, k); s.at(0, y, { s: z, r: -7 + 1.6 * Math.sin(t * 1.1) }); gl.at(16 * z, y + 136 * z, 0.6, z); rd.paint(t, 14 * z, y + 118 * z, mix(26, 40, k), mix(724, 900, k), 1);
      };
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

  function card(sc, o) {
    var st = sc.st, tl = sc.tl, i = o.n - 1, cover = st.el.querySelector(".kit-bg").cloneNode(true), OPEN = 0.3, FULL = OPEN + 0.75, OUT = o.out - 0.46;
    st.el.insertBefore(cover, st.el.querySelector(".kit-vignette"));
    var svg = S("svg", { class: "kit-svg", viewBox: "0 0 1920 1080", width: 1920, height: 1080 }, cover), pg = page(svg), D = deck(st, svg), R = rects([1, 1, 1, 1, 1]); pg.title.paint(9); svg.appendChild(D.cards[i].g);
    var tag = V4.tag(svg, o.name, { size: 60, color: C.red }), head = Kit.title(st, "Chapter " + o.n, { align: "center", y: 62, size: 132 });
    cover.appendChild(head.el); head.el.setAttribute("data-layout-allow-overlap", ""); head.in(tl, o.chapter - 0.04); Kit.setReason(tl, o.chapter, i, st);
    if (DARK[i]) head.el.querySelector(".kit-title-line").style.color = C.cream;
    sc.on(function (t) {
      var u = seg(t, OPEN, FULL, E.io3), q = t + (o.clock || 0), r = { x: mix(R[i].x, -14, u), y: mix(Y, -14, u), w: mix(R[i].w, W1, u), h: mix(H, 1108, u) }, l = land(t, o.at, 0.45);
      R.forEach(function (e, j) { if (j !== i) D.paint(q, j, e, { o: u >= 1 ? 0 : 1 }); }); D.paint(q, i, r, { go: t - FULL + 0.5, zoom: 1 + 0.035 * seg(t, FULL - 0.3, o.out + 0.6, E.sine) });
      pg.paint(R, { title: 1 - seg(t, OPEN, OPEN + 0.25), name: R.map(function () { return 1 - seg(t, OPEN, OPEN + 0.3); }), red: R.map(function (_, j) { return j === i ? seg(t, 0.12, 0.3) : 0; }) });
      tag.at(960, 262, { s: l.s, o: l.o });
    }, -1, o.out + 0.05);
    // the first scene comes in from the right behind a paper edge, as every scene does
    var es = S("svg", { viewBox: "0 0 1920 1080", width: 1920, height: 1080, style: "position:absolute;left:0;top:0;pointer-events:none" }); st.el.insertBefore(es, cover.nextSibling);
    var edge = S("rect", { x: -4, y: -20, width: 17, height: 1120, fill: Kit.paperFill(st.svg, "#F4EFE2"), filter: Kit.filter(st.svg, "lift") }, es);
    tl.fromTo(cover, { clipPath: "inset(0px 0px 0px 0px)" }, { clipPath: "inset(0px 1920px 0px 0px)", duration: 0.44, ease: "power1.inOut", immediateRender: false }, OUT);
    tl.fromTo(edge, { x: 1940 }, { x: -30, duration: 0.44, ease: "power1.inOut", immediateRender: true }, OUT); tl.set(cover, { display: "none" }, o.out); tl.set(es, { opacity: 0 }, o.out);
    var chip = st.el.querySelector(".kit-chip"); if (chip) tl.fromTo(chip, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: true }, o.out - 0.1);
  }

  window.PANELS = { deck: deck, rects: rects, page: page, card: card, names: NAMES, dark: DARK };
})();
