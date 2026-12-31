/* ep-007: the five chapters as five full pictures (the GPS film's panels6.js with this film's pictures, names and colours). window.PANELS, load after cold.js.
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
  var NAMES = ["Ice", "Fridge", "Air", "Light", "Space"], COVER = ["#5C9DB8", "#C2673F", "#3F8478", "#C8963A", "#23394F"], DARK = [0, 0, 0, 1, 1];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  function sky(st, g, c, list) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, c) }, g); SPACE.sheets(st, g, list, { x0: -1000, x1: 1000, top: -60 }); }

  // snow that sinks slowly
  function SNOW(g, n, seed) { var r = Kit.rng(seed), P = [], e = []; for (var i = 0; i < n; i++) { P.push([r() * 1960 - 980, r() * 1100, 14 + 26 * r(), r() * 6.28, 2.6 + 3.4 * r()]); e.push(S("circle", { r: f2(P[i][4]), fill: "#FFFFFF", opacity: 0.85 }, g)); } return function (t) { P.forEach(function (p, i) { e[i].setAttribute("cx", f2(p[0] + 16 * Math.sin(t * 0.7 + p[3]))); e[i].setAttribute("cy", f2((p[1] + p[2] * t) % 1110 - 10)); }); }; }

  var pap = function (st, c) { return Kit.paperFill(st.svg, c); };
  var PIC = [
    // 1: men at work on the frozen pond: they saw along the edge of the open water, a horse takes a full wagon away, two men walk by with their tools (v11/pond.js: the owner, 30 December 2026: "the ice-cutting animation is still not good")
    function (st, g) {
      var P = S("g", null, g); COLD.pond(S("g", { transform: "translate(-960,0)" }, P), { y: 372 }); var F = S("g", null, g), far = POND.haul(F, 150, { who: "saw" }), Q = S("g", { transform: "translate(-960,0)" }, F), BY = POND.bay(Q, { y: 640, deep: 140, front: 902, row: 66 }), a = POND.sawyer(Q, 400), b = POND.sawyer(Q, 400), c = FOLK.worker(Q, 400, "bar"), d1 = POND.chips(Q, 10, { size: 7, seed: "p71a" }), d2 = POND.chips(Q, 10, { size: 7, seed: "p71b" }), L = [[-40, 236, 146], [330, 262, 156], [690, 214, 138], [1028, 250, 152], [1410, 268, 158], [1800, 226, 142], [2170, 250, 150]].map(function (q, i) { return [POND.lump(BY.in, q[1], q[2], { seed: "p7" + i, wet: 42 }), q[0]]; }), m1 = FOLK.worker(F, 520, "axe"), m2 = FOLK.worker(F, 520, "pole"), sn = SNOW(g, 60, "p71");
      return function (t, k, go) {
        go = go || 0; var x = mix(0, -400, k), w = 120 * (go + 1), v = 236 * (go + 0.6), u = ((t / 1.9) % 1 + 1) % 1, up = E.io2(seg(u, 0.35, 0.72)) * (1 - E.in2(seg(u, 0.78, 0.86))), on = k > 0.3 ? 1 : 0; P.setAttribute("transform", "translate(" + f2(x * 0.35) + ",0)"); F.setAttribute("transform", "translate(" + f2(x) + ",0)"); BY.paint(t);
        far.at(-1000 + w, w, 524, { o: on }); a.at(870, 570, t, { rate: 0.9 }); b.at(1990, 568, t, { rate: 0.82, ph: 0.4 }); c.walk(1572, 570, 0, { a: 0, stand: [0.09, -0.11], dip: 34 * (1 - up), nod: 4 - 8 * up }); d1.paint(t, [[870 + a.cut, 570]], { v: 160, rate: 1.5 }); d2.paint(t, [[1990 + b.cut, 568]], { v: 160, rate: 1.4 });
        L.forEach(function (q, i) { q[0].at(q[1] - 60 + 16 * t % 400, 698 + (i % 2) * 28 + 4 * Math.sin(1.9 * t + i * 1.7), { r: 1.1 * Math.sin(1.3 * t + i * 2.1) }, t); }); m1.walk(1470 - v, 1030, v, { dir: -1, o: on }); m2.walk(1800 - v, 1046, v + 120, { dir: -1, o: on }); sn(t); };
    },
    // 2: the fridge in the kitchen, the warmth coming out at its back, and the cat that sleeps there
    function (st, g) {
      COLD.room(g, { wall: "#8FBAB6", floor: "#B98F62", y: 880, x0: -1000, x1: 1000 }); S("path", { d: "M-1000,330 H1000 M-1000,560 H1000", stroke: "#7DAAA6", "stroke-width": 4 }, g); V4.draw(g, [{ d: "M-840,470 H-420 V492 H-840 Z", fill: "#A9713F" }, { d: "M-810,470 V396 H-756 V470 Z M-736,470 V420 H-690 V470 Z", fill: "#F1E6CB" }, { d: "M-660,470 V384 H-600 V470 Z", fill: "#C2673F" }, { d: "M-570,470 C-584,430 -520,430 -534,470 Z M-500,470 C-514,424 -446,424 -460,470 Z", fill: "#F4EFE2" }]);
      var ww = COLD.warm(g, { n: 6, w: 11, len: 96, amp: 13, wide: 230 }), cat = V4.pic(g, "cat-sleep", { w: 330, ax: 0.5, ay: 0.97 }), fr = V4.pic(g, "fridge", { h: 800, ax: 0.5, ay: 0.985, shadow: true });
      return function (t, k) { var x = mix(-112 * seg(k, 0.02, 0.11), -60, seg(k, 0.12, 0.6)), y = mix(850, 1000, k), s = mix(0.7, 0.92, k); ww.paint(t, x + 120 * s, y - 420 * s, x + 700 * s, y - 420 * s, 0.95 * seg(k, 0.03, 0.08)); cat.at(x + mix(330, 350, seg(k, 0.12, 0.6)) * s, y + 4, { s: s, o: seg(k, 0.03, 0.08) }); fr.at(x, y, { s: s }); };
    },
    // 3: the tin bucket with the blue liquid
    function (st, g) {
      sky(st, g, "#F0DDB4", [["#EBDCBD", 720, 0.9], ["#D9D3BC", 570, 2.4], ["#C3CBBE", 400, 3.4], ["#A9BFBE", 200, 4.2]]); var ma = V4.pic(g, "linde-machine", { w: 1180, ax: 0.5, ay: 0.98 }), fl = S("rect", { x: -990, y: 900, width: 1980, height: 300, fill: pap(st, "#8C6B4A") }, g), fe = S("rect", { x: -990, y: 896, width: 1980, height: 12, fill: "#6E5238" }, g), gl = COLD.halo(g, "#9FD4F0", 420), B = COLD.bucket(g, 420), M = COLD.mist(g, { n: 18, rise: 210, drift: 190, wide: 300, r1: 92, seed: "p73" });
      return function (t, k) { var y = mix(850, 985, k), s = mix(0.64, 1, k), x = mix(0, 330, k), fy = mix(-70, 0, k); fl.setAttribute("y", f2(900 + fy)); fe.setAttribute("y", f2(896 + fy)); ma.at(mix(-760, -430, k), 925 + fy, { s: 0.9 }); gl.at(x, y - 250 * s, 0.5, s); B.at(x, y, { s: s }); B.paint(t, 0.9); M.paint(t, x, y - 372 * s, 0.62); };
    },
    // 4: six beams of light and the atoms between them
    function (st, g) {
      sky(st, g, "#1D2F45", [["#192A3F", 740, 0.7], ["#152438", 560, 2.1], ["#111D2F", 360, 3.3], ["#0D1726", 170, 4.4]]); var bs = [0, 60, 120, 180, 240, 300].map(function () { return COLD.beam(g, 17); }), cl = COLD.cloud(g, { n: 60, r: 9.5, seed: "p74" }), hs = [0, 60, 120, 180, 240, 300].map(function (a) { var q = S("g", null, g); S("path", { d: "M-34,-30 H34 V30 H-34 Z", fill: pap(st, "#6F7F8C"), filter: Kit.filter(st.svg, "lift") }, q); S("path", { d: "M-46,-17 H-30 V17 H-46 Z", fill: "#F6C84F" }, q); return q; });
      return function (t, k) { var y = mix(520, 670, k), R = mix(300, 520, k); bs.forEach(function (b, i) { var a = (i * 60 + mix(30, 0, k)) * Math.PI / 180, x1 = R * Math.cos(a) * 1.25, y1 = y + R * Math.sin(a) * 0.82; b.paint(t, x1, y1, 34 * Math.cos(a), y + 34 * Math.sin(a), 0.95); V4.xf(hs[i], x1, y1, { r: a * 180 / Math.PI, s: mix(0.9, 1.3, k) }); }); cl.paint(t, 0, y, mix(78, 118, k), 0.24, { glow: 0.75, s: mix(0.85, 1.2, k) }); };
    },
    // 5: the space station over the edge of the Earth
    function (st, g) {
      sky(st, g, "#22364F", [["#1B2D44", 740, 0.7], ["#152539", 560, 2.1], ["#101D2F", 350, 3.3], ["#0C1625", 150, 4.4]]);
      var s1 = V4.stars(g, "p75", 180, [-980, 0, 980, 880]), s2 = SPACE.bigStars(g, "p75b", 13, [-940, 60, 940, 700]), Wd = S("g", null, g); SPACE.limb(st, Wd, { x: 0, y: 2590, r: 1700, land: [[-33, -13], [-4, 15], [23, 38]] }); var gl = COLD.halo(g, "#6FB2EE", 330), sp = V4.pic(g, "tiangong", { w: 1000, ax: 0.5, ay: 0.5 });
      return function (t, k) { s1(t); s2(t); Wd.setAttribute("transform", "translate(0," + f2(mix(-178, 0, k)) + ")"); var x = mix(0, 40, k), y = mix(440, 640, k) + 7 * Math.sin(t * 0.9), z = Math.min(mix(0.42, 0.86, k), 0.31 + 2.4 * k); gl.at(x, y, 0.36, z); sp.at(x, y, { s: z, r: -3 + 1.2 * Math.sin(t * 0.6) }); };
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

  window.PANELS = { snow: SNOW, deck: deck, rects: rects, page: page, card: card, names: NAMES, dark: DARK };
})();
