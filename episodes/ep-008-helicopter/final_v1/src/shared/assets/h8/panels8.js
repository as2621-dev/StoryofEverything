/* ep-008: the five chapters as five full pictures (panels7.js with this film's pictures, names and colours). window.PANELS, load after h8/heli.js and h8/places.js.
 * Every picture is drawn round x = 0 (half width 980) at frame heights 0..1080 and holds at any window size:
 * k = 0 is a 345 px card on the "Five chapters" page (seen: x -172..172, y 196..876), k = 1 is the whole frame.
 *   PANELS.deck(st, parent, { covers })  .paint(t, i, rect, { lift, num, o, go, zoom })   one card: its window, its cover, its picture
 *   PANELS.rects([5 weights])            the five card windows for those widths
 *   PANELS.page(parent)                  the page around the cards: .paint(rects, { title, name: [5], red: [5] })
 *   PANELS.card(sc, { n, name, chapter, at, out, clock })   a chapter opening: the page, then card n grows to the whole frame,
 *       "Chapter n" lands at `chapter`, the name at `at`, and the first scene comes in behind a paper edge just before `out`     */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, E = V4.E, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land;
  var NAMES = ["Toy", "Builder", "Rope", "Drone", "Mars"], COVER = ["#C8963A", "#6B8A5E", "#54788F", "#7FA9BA", "#B5502F"], DARK = [0, 0, 0, 0, 0];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  var PIC = [
    // 1: the evening in Iowa: the bat turns in the air of the room, the boys look up
    function (st, g) {
      var bg = V4.pic(g, "pl-iowa-room", { w: 2010, ax: 0.5, ay: 0 }), dad = V4.pic(g, "dad-throw", { h: 610, ax: 0.5, ay: 1 }), bo = V4.pic(g, "boys-up", { h: 480, ax: 0.5, ay: 1 }), ty = H8.toy(g, 330);
      return function (t, k) { bg.at(mix(-90, 0, k), mix(-60, -20, k)); dad.at(mix(-560, -600, k), 1010); bo.at(mix(10, 470, k), mix(862, 1000, k), { s: mix(0.72, 1, k) }); ty.at(mix(0, -40, k) + 14 * Math.sin(t * 1.3), mix(410, 560, k) + 12 * Math.sin(t * 1.9), { s: mix(0.86, 1.12, k), r: 6 * Math.sin(t * 1.1) }).paint(t * 1.7, { v: 1.7, wind: 0.5 + 0.4 * Math.sin(t * 0.6) }); };
    },
    // 2: Igor in his helicopter on the grass, the blades turn
    function (st, g) {
      PLACE.field(st, g, { x0: -1000, x1: 1000, y: 830 }); var sh = H8.shade(g), m = H8.machine(g, "vs300", { w: 1240, ax: 0.32, ay: 0.985 });
      return function (t, k) { var s = mix(0.78, 1, k), x = mix(18, -250, k), y = mix(846, 985, k); sh.at(x + 170 * s, y - 6, 560 * s, 0.22, 34 * s); m.at(x, y, { s: s }).paint(t * 1.25, { v: 1.25 }); };
    },
    // 3: the helicopter stands still over the waves, a man on the line
    function (st, g) {
      PLACE.storm(st, g, { x0: -1000, x1: 1000 }); var se = PLACE.waves(g, { x0: -1000, x1: 1000, y: 760 }), ln = S("path", { stroke: "#4A3B2A", "stroke-width": 6, fill: "none", "stroke-linecap": "round" }, g), mn = V4.pic(g, "man-line", { h: 235, ax: 0.815, ay: 0.03 }), m = H8.machine(g, "r5", { w: 1080, ax: 0.765, ay: 0.5 }), rn = GPS.rain(g, { n: 90, seed: "p83" });
      return function (t, k) { se.paint(t); var s = mix(0.84, 1.05, k), x = mix(0, 190, k) + 8 * Math.sin(t * 0.9), y = mix(400, 470, k) + 7 * Math.sin(t * 1.3), a = 0.05 * Math.sin(t * 1.4), L = mix(196, 210, k), yy = y + 66 * s, X = x + L * Math.sin(a), Z = yy + L * Math.cos(a); ln.setAttribute("d", "M" + f2(x) + "," + f2(yy) + " L" + f2(X) + "," + f2(Z)); mn.at(X, Z, { s: s, r: -a * 57 }); m.at(x, y, { s: s, r: 0.7 * Math.sin(t * 0.8) }).paint(t * 2.4, { v: 2.4 }); rn.paint(t, 0.4, { vx: -420, x0: -1000, x1: 1000 }); };
    },
    // 4: the drone over the river of ice, oxygen under it
    function (st, g) {
      var bg = V4.pic(g, "pl-icefall", { w: 2010, ax: 0.5, ay: 0 }), ln = S("path", { stroke: "#4A4038", "stroke-width": 5, fill: "none" }, g), nt = V4.pic(g, "net-oxygen", { h: 250, ax: 0.5, ay: 0.02 }), m = H8.machine(g, "drone", { w: 560, ax: 0.5, ay: 0.4 });
      return function (t, k) { bg.at(mix(60, 0, k), mix(20, -20, k)); var s = mix(0.52, 1, k), x = 10 * Math.sin(t * 0.8), y = mix(400, 430, k) + 7 * Math.sin(t * 1.7), a = 0.05 * Math.sin(t * 1.5), L = mix(110, 190, k), X = x + L * Math.sin(a), Z = y + 60 * s + L; ln.setAttribute("d", "M" + f2(x) + "," + f2(y + 56 * s) + " L" + f2(X) + "," + f2(Z)); nt.at(X, Z, { s: mix(0.78, 1, k), r: -a * 57 }); m.at(x, y, { s: s, r: 1.2 * Math.sin(t * 1.2) }).paint(t * 2.7, { v: 2.7 }); };
    },
    // 5: the small helicopter over the red ground
    function (st, g) {
      PLACE.mars(st, g, { x0: -1000, x1: 1000, y: 690 }); var sh = H8.shade(g, { color: "#4A1F12" }), d = H8.dust(g, { color: ["#D9946E", "#C87850", "#E3AA85"], r: 9, up: 70, seed: "p85" }), m = H8.machine(g, "marsheli", { w: 520, ax: 0.518, ay: 0.98 });
      return function (t, k) { var s = mix(0.78, 1.2, k), y = mix(740, 850, k) + 9 * Math.sin(t * 1.2), gy = mix(812, 960, k); sh.at(0, gy, 200 * s, 0.3, 26 * s); d.paint(t, 0, gy, mix(150, 460, k), 0.85); m.at(0, y, { s: s, r: 0.8 * Math.sin(t * 0.9) }).paint(t * 2.8, { v: 2.8 }); };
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
