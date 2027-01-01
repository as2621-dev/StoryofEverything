/* ep-009 "The Trade": the five chapters as five full pictures (ep-007's v7/panels7.js with this film's pictures, names and colours). window.PANELS, load after v20/trade.js.
 * Every picture is drawn round x = 0 (half width 980) at frame heights 0..1080 and holds at any window size: k = 0 is a 345 px card on the "Five chapters" page, k = 1 is the whole frame.
 *   PANELS.deck(st, parent, { covers })  .paint(t, i, rect, { lift, num, o, go, zoom })   one card: its window, its cover, its picture
 *   PANELS.rects([5 weights])            the five card windows for those widths          PANELS.page(parent)   the page around the cards: .paint(rects, { title, name: [5], red: [5] })
 *   PANELS.card(sc, { n, name, chapter, at, out, clock })   a chapter opening: the page, then card n grows to the whole frame, "Chapter n" lands at `chapter`, the name at `at`, and the first scene comes in behind a paper edge just before `out` */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, E = V4.E, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land;
  var NAMES = ["Stone", "Bead", "Peppercorn", "Chili", "Rice"], COVER = ["#8A6B45", "#B14A31", "#2F6E7D", "#6F8B4A", "#C39A45"], DARK = [0, 0, 1, 0, 0];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  function sky(st, g, c, list) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, c) }, g); SPACE.sheets(st, g, list, { x0: -1000, x1: 1000, top: -60 }); }

  // every cover: its place behind, drawn so that the small card already shows it, and the one small thing very large in front. bg: [picture, y of its foot, scale at k 0, scale at k 1, x at k 0, x at k 1]
  function place(st, g, n, q) { var b = S("g", null, g), p = V4.pic(b, n, { w: 1920, ax: 0.5, ay: 1 }), sh = S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: q.veil || "#F4E7C6", opacity: q.v == null ? 0.16 : q.v }, g); return function (t, k, go) { p.at(mix(q.x0 || 0, q.x1 || 0, k) - 14 * (go || 0), mix(q.y0 || 890, q.y1 || 1096, k), { s: mix(q.s0 || 0.72, q.s1 || 1.06, k) }); }; }
  var thing = function (g, n, w) { return V4.pic(g, n, { w: w, shadow: true }); };
  var PIC = [
    // 1: the black stone in the dry grass
    function (st, g) { var B = place(st, g, "tr-b-savanna", { x0: 60 }), gb = TR.grass(g, { x0: -1100, x1: 1100, y: 0, h: 260, n: 210, seed: "p91" }), s = thing(g, "tr-stone", 460), gf = TR.grass(g, { x0: -1100, x1: 1100, y: 0, h: 150, n: 190, seed: "p92", cols: ["#D9BE80", "#C7A562", "#B48D4A"] }); return function (t, k, go) { B(t, k, go); var y = mix(880, 1080, k); gb.g.setAttribute("transform", "translate(0," + f2(y) + ")"); gb.paint(t, 0); s.at(mix(0, 40, k), y - mix(150, 250, k), { s: mix(0.62, 1.25, k), r: -6 + 1.2 * Math.sin(t * 0.7) }); gf.g.setAttribute("transform", "translate(0," + f2(y + 24) + ")"); gf.paint(t + 3, 0); }; },
    // 2: red beads on a thread in front of the brick street
    function (st, g) { var B = place(st, g, "tr-b-harappa", { x0: -40 }), th = TR.thread(g, [[-1100, 470], [-560, 640], [0, 690], [560, 630], [1100, 450]], 13), L = [-2, -1, 0, 1, 2].map(function (i) { return [thing(g, "tr-redbead", 330), i]; }); return function (t, k, go) { B(t, k, go); th.paint(0, 1); var sw = 5 * Math.sin(t * 0.9), y0 = mix(-90, 40, k); th.g.setAttribute("transform", "translate(0," + f2(y0 + sw) + ")"); L.forEach(function (q) { var x = q[1] * mix(400, 430, k), y = 690 - 0.00019 * x * x + y0 + sw; q[0].at(x, y, { s: mix(0.88, 1.1, k), r: -0.022 * x + 1.5 * Math.sin(t * 0.8 + q[1]) }); }); }; },
    // 3: the peppercorn over the sea
    function (st, g) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, "#1C3F52") }, g); SPACE.sheets(st, g, [["#1F4A5E", 700, 0.7], ["#255970", 520, 2.1], ["#2D6B82", 330, 3.3]], { x0: -1000, x1: 1000, top: -60 }); var W = S("g", null, g), h = COLD.halo(g, "#F6D58C", 420), p = thing(g, "tr-pepper", 420), sh = V4.pic(W, "tr-romanship", { w: 460, ax: 0.5, ay: 0.93 }), se = V4.sea(W, { x0: -1000, x1: 1000, y: 860, rows: 4, wl: 128, amp: 10, step: 44, to: 1300, colors: ["#3E8C99", "#2F7787", "#22616F", "#1A4D5B"] }); return function (t, k, go) { var y = mix(-96, 60, k); W.setAttribute("transform", "translate(0," + f2(y) + ")"); se.paint(t); sh.at(mix(-30, -560, k) + 14 * (go || 0), 868 + 4 * Math.sin(t * 1.2), { r: 1.6 * Math.sin(t), s: mix(0.62, 1, k) }); var x = mix(0, 200, k), yy = mix(440, 572, k) + 7 * Math.sin(t * 0.9); h.at(x, yy, 0.55, mix(0.6, 1.1, k)); p.at(x, yy, { s: mix(0.64, 1.06, k), r: 6 * Math.sin(t * 0.5) }); }; },
    // 4: the chili hangs in the kitchen in Goa
    function (st, g) { var B = place(st, g, "tr-b-goa", { x0: 30 }), th = TR.thread(g, [[0, -60], [0, 260]], 11), p = thing(S("g", null, g), "tr-chili", 620); return function (t, k, go) { B(t, k, go); var a = 4 * Math.sin(t * 1.1), x = mix(0, 14, k), y0 = mix(60, 296, k); th.g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y0 + 60) + ") rotate(" + f2(a) + " 0 -60)"); th.paint(0, 1); var L = mix(490, 362, k), r = a * Math.PI / 180; p.at(x - Math.sin(r) * L, y0 + Math.cos(r) * L, { s: mix(0.56, 0.96, k), r: 82 + a }); }; },
    // 5: the grain of rice over the rice field
    function (st, g) { var B = place(st, g, "tr-b-paddygold", { x0: 0, v: 0.2 }), h = COLD.halo(g, "#FFF8E0", 480), p = thing(g, "tr-rice", 560); return function (t, k, go) { B(t, k, go); var y = mix(520, 560, k) + 8 * Math.sin(t * 0.9); h.at(0, y, 0.8, mix(0.62, 1.2, k)); p.at(0, y, { s: mix(0.58, 1.4, k), r: -14 + 2 * Math.sin(t * 0.7) }); }; }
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
