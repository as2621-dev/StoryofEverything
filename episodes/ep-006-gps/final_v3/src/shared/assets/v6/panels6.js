/* ep-006: the five chapters as five full pictures (the Cable's panels.js with this film's pictures, names and colours). window.PANELS, load after gps.js.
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
  var NAMES = ["Star", "Clock", "Radio", "Satellite", "Dot"], COVER = ["#C8963A", "#B9603A", "#2F857A", "#23394F", "#2E6FA8"], DARK = [1, 0, 0, 1, 0];
  var X0 = 58, X1 = 1862, GAP = 26, Y = 196, H = 680, W0 = 345, W1 = 1948;

  function sky(st, g, c, list) { S("rect", { x: -990, y: -30, width: 1980, height: 1140, fill: Kit.paperFill(st.svg, c) }, g); SPACE.sheets(st, g, list, { x0: -1000, x1: 1000, top: -60 }); }
  function shift(g, y) { g.setAttribute("transform", "translate(0," + f2(y) + ")"); }

  // a pale town map, drawn round 0, 0: the ground of the dot
  function plan(st, g, k) {
    S("rect", { x: -1400, y: -900, width: 2800, height: 1800, fill: Kit.paperFill(st.svg, "#E6DABD") }, g); var q = S("g", { transform: "rotate(-11)" }, g), r = Kit.rng("ep6-plan"), i, j, d = "", b = "", p = "";
    S("path", { d: "M-1600,420 C-1000,250 -640,520 -160,420 C300,330 620,560 1700,330", fill: "none", stroke: "#9DBECB", "stroke-width": 120 }, q); S("path", { d: "M-1600,420 C-1000,250 -640,520 -160,420 C300,330 620,560 1700,330", fill: "none", stroke: "#B4D0D9", "stroke-width": 76 }, q);
    S("path", { d: V4.rr(190, -330, 330, 230, 14), fill: Kit.paperFill(st.svg, "#B9C893") }, q); S("path", { d: V4.rr(-900, -60, 250, 210, 14), fill: Kit.paperFill(st.svg, "#B9C893") }, q);
    for (i = -9; i <= 9; i++) d += "M" + (i * 175 + 26 * Math.sin(i * 2.3)) + ",-1100 V1100 "; for (j = -6; j <= 6; j++) d += "M-1700," + (j * 150 + 18 * Math.sin(j * 1.7)) + " H1700 ";
    S("path", { d: d, stroke: "#FFFDF4", "stroke-width": 25, fill: "none" }, q); S("path", { d: "M-1700,-420 L1700,160", stroke: "#FFFDF4", "stroke-width": 40, fill: "none" }, q); S("path", { d: "M-1700,-420 L1700,160", stroke: "#F2DE9F", "stroke-width": 24, fill: "none" }, q);
    for (i = -8; i < 8; i++) for (j = -5; j < 5; j++) { var x = i * 175 + 30, y = j * 150 + 26, n = 2 + Math.floor(r() * 2); if (r() < 0.24 || y > 210 && y < 560) continue; for (var m = 0; m < n; m++) { var w = 34 + 34 * r(), h = 30 + 40 * r(); (r() < 0.5 ? (b += "M" + V4.f2(x + m * 58) + "," + V4.f2(y + 6 * r()) + " h" + V4.f2(Math.min(w, 48)) + " v" + V4.f2(h) + " h" + V4.f2(-Math.min(w, 48)) + " Z ") : (p += "M" + V4.f2(x + m * 58) + "," + V4.f2(y + 40 * r()) + " h" + V4.f2(Math.min(w, 48)) + " v" + V4.f2(h) + " h" + V4.f2(-Math.min(w, 48)) + " Z ")); } }
    S("path", { d: b, fill: "#D3C29C" }, q); S("path", { d: p, fill: "#DCCDAA" }, q); return q;
  }

  var PIC = [
    // 1: the sailor's star over the sea, the sky turning round it
    function (st, g) {
      sky(st, g, "#2F4C68", [["#25405B", 740, 0.7], ["#1C334C", 580, 2.1], ["#152940", 400, 3.3], ["#102033", 210, 4.4]]);
      var s1 = V4.stars(g, "p61", 150, [-980, 0, 980, 720]), TR = S("g", null, g), tr = [], r = Kit.rng("p61t"), i; for (i = 0; i < 13; i++) { var a0 = r() * 360, R = 96 + i * 62 + 20 * r(), a1 = 34 + 30 * r(), p = function (a) { return V4.f2(R * Math.sin(a * Math.PI / 180)) + "," + V4.f2(-R * Math.cos(a * Math.PI / 180)); }; S("path", { d: "M" + p(a0) + " A" + R + "," + R + " 0 0 1 " + p(a0 + a1) + " M" + p(a0 + 180) + " A" + R + "," + R + " 0 0 1 " + p(a0 + 180 + a1 * 0.7), fill: "none", stroke: "#C9D9E2", "stroke-width": 3.4, "stroke-linecap": "round", opacity: 0.5 }, TR); }
      var tw = GPS.twinkles(g, "p61b", 40, [-950, 30, 950, 760], function (x, y) { return Math.abs(x) < 370 && y < 190 || Math.abs(x) < 190 && y < 330 || x > 370 && y < 175; }), star = GPS.twinkle(g, 74), D = S("g", null, g), back = V4.sea(D, { x0: -1020, x1: 1020, y: 846, rows: 1, wl: 150, amp: 9, to: 1400, colors: ["#3C6076"] }), SG = S("g", null, D), ship = V4.pic(SG, "ship3", { w: 560, ax: 0.5, ay: 0.965 }), lamp = [[-248, -105, 44], [183, -75, 34]].map(function (q) { var e = V4.glow(SG, "warm", q[2]); return function (f) { e.at(q[0], q[1], 0.6 + 0.4 * f, 0.9 + 0.2 * f); }; }), foam = S("path", { fill: "none", stroke: "#DCE9EC", "stroke-width": 5, "stroke-linecap": "round", opacity: 0.6 }, D), front = V4.sea(D, { x0: -1020, x1: 1020, y: 880, rows: 3, wl: 170, amp: 10, step: 60, to: 1500, colors: ["#2D4C62", "#223C52", "#192D42"] }), gt = GPS.glint(D, 868, 1068, 250, 11);
      return function (t, k, go, fl) { s1(t); tw(t); shift(D, mix(-128, 0, k)); var y = mix(372, 470, k), X = mix(0, -560 + 74 * go, k), z = mix(0.56, 0.86, k); fl = fl || 0; TR.setAttribute("transform", "translate(0," + V4.f2(y) + ") rotate(" + V4.f2(-t * 6) + ")"); star.at(0, y, { s: mix(0.8, 1.15, k) * (1 + 0.4 * fl), t: t, a: 1, f: fl }); back.paint(t * 1.8); front.paint(t * 1.8); gt.paint(t, 0, 0.9 + 0.1 * fl); V4.xf(SG, X, 876 + 9 * Math.sin(t * 1.9), { s: z, r: 2.5 * Math.sin(t * 1.35 + 0.5) }); lamp.forEach(function (f, i) { f(GPS.flick(t, 6 + i)); });
        var d = ""; for (var i = 0; i < 6; i++) { var u = ((t * 0.55 + i / 6) % 1 + 1) % 1, x = X - (225 + 210 * u) * z, w = (34 + 30 * u) * z; d += "M" + V4.f2(x - w / 2) + "," + V4.f2(884 + 5 * Math.sin(i * 2.4 + t * 2)) + " h" + V4.f2(w * (1 - u) + 1) + " "; } foam.setAttribute("d", d); };
    },
    // 2: Harrison's watch over the sea, the hands going round
    function (st, g) {
      sky(st, g, "#F6E3B8", [["#F1E7C9", 700, 0.6], ["#E0E5D5", 560, 2.2], ["#C6DAD8", 400, 3.3], ["#ABC9D2", 220, 4.4]]);
      var cl = [[1, -620, 480, 420, 46], [3, 640, 400, 400, 38], [4, -60, 318, 210, 30], [4, 1010, 560, 260, 34]].map(function (c) { return [V4.pic(g, "cloud" + c[0], { w: c[3] }), c]; }), D = S("g", null, g), back = V4.sea(D, { x0: -1020, x1: 1020, y: 830, rows: 1, wl: 150, amp: 9, to: 1400, colors: [C.sea[0]] }), foam = S("path", { fill: "none", stroke: "#F4FAFA", "stroke-width": 5, "stroke-linecap": "round", opacity: 0.75 }, D), ship = V4.pic(D, "ship3", { w: 520, ax: 0.5, ay: 0.965 }), front = V4.sea(D, { x0: -1020, x1: 1020, y: 862, rows: 4, wl: 170, amp: 10, step: 52, to: 1500, colors: [C.sea[1], C.sea[2], C.sea[3], C.sea[4]] }), w = GPS.watch(g, 210);
      return function (t, k, go) { cl.forEach(function (q, i) { q[0].at(((q[1][1] + q[1][4] * t + 1210) % 2420 + 2420) % 2420 - 1210, q[1][2] + 5 * Math.sin(t * 0.8 + i * 2)); }); shift(D, mix(-104, 0, k)); back.paint(t * 1.8); front.paint(t * 1.8); var X = mix(-430, 400 + 72 * (go || 0), k), y = 860 + 9 * Math.sin(t * 1.9); ship.at(X, y, { s: 0.8, r: 2.4 * Math.sin(t * 1.35 + 0.5) }); var d = ""; for (var i = 0; i < 6; i++) { var u = ((t * 0.55 + i / 6) % 1 + 1) % 1, x = X - (196 + 190 * u), b = 30 + 26 * u; d += "M" + V4.f2(x - b / 2) + "," + V4.f2(866 + 5 * Math.sin(i * 2.4 + t * 2)) + " h" + V4.f2(b * (1 - u) + 1) + " "; } foam.setAttribute("d", d); w.set(608 + t * 9); w.at(mix(0, -120, k), mix(500, 700, k), { s: mix(0.6, 1.02, k), r: 2.2 * Math.sin(t * 0.9) }); };
    },
    // 3: the Eiffel Tower sends out the time
    function (st, g) {
      sky(st, g, "#F3D7A2", [["#F0E0BD", 720, 0.9], ["#DBDDCB", 570, 2.4], ["#B9CDCD", 400, 3.4], ["#93B2BF", 200, 4.2]]);
      var cl = V4.clouds(g, [[2, -860, 420, 420, 9], [4, 210, 360, 240, 7], [1, 520, 520, 420, 8]]), PU = GPS.pulse(g, { n: 6, w: 10, speed: 0.26 }), L = S("g", null, g); S("path", { d: "M-1020,980 Q-600,930 -260,948 T560,940 T1020,970 V1500 H-1020 Z", fill: Kit.paperFill(st.svg, "#A9B587") }, L); V4.strip(L, "brussels", { w: 1500, x: 210, y: 372, tiles: [0] }); V4.strip(L, "brussels", { w: 1500, x: -1650, y: 372, tiles: [0] }); S("path", { d: "M-1020,1022 Q-500,990 0,1004 T1020,1010 V1500 H-1020 Z", fill: Kit.paperFill(st.svg, "#7E9460") }, L);
      var T = V4.pic(L, "eiffel", { h: 700, ax: 0.5, ay: 0.992 }), gl = V4.glow(g, "teal", 90);
      return function (t, k) { cl(t); shift(L, mix(-150, 0, k)); var x = mix(0, -330, k), s = mix(0.76, 0.96, k), y = 1012; T.at(x, y, { s: s }); var ty = y + mix(-150, 0, k) - 694 * s; PU.paint(t, x, ty, mix(330, 1150, k), 0.95); gl.at(x, ty, 0.7 + 0.2 * Math.sin(t * 5), 1); };
    },
    // 4: a satellite with its two solar panels over the edge of the Earth, its signal goes down to the ground (cut v3; before, Sputnik)
    function (st, g) {
      sky(st, g, "#24425A", [["#1C3449", 740, 0.7], ["#162A3C", 560, 2.1], ["#112231", 350, 3.3], ["#0D1A27", 150, 4.4]]);
      var s1 = V4.stars(g, "p64", 170, [-980, 0, 980, 860]), s2 = SPACE.bigStars(g, "p64b", 13, [-940, 60, 940, 700]), bm = S("path", { fill: "#8FE3C8" }, g), Wd = S("g", null, g); SPACE.limb(st, Wd, { x: 0, y: 2590, r: 1700, land: [[-33, -13], [-4, 15], [23, 38]] });
      var pu = GPS.pulse(g, { n: 5, w: 8, speed: 0.3 }), gl = V4.glow(g, "teal", 330), T = S("g", null, g), W = 940, H = W * 445 / 1088, id = "p64-" + st.ctx.id, cp = S("clipPath", { id: id }, st.ctx.defs); V4.pic(T, "gps-sat", { w: W, ax: 0.5, ay: 0.5, shadow: true });
      [[3, 120, 361, 174], [725, 120, 359, 174]].forEach(function (r) { S("rect", { x: f2((r[0] / 1088 - 0.5) * W), y: f2(r[1] / 1088 * W - H / 2), width: f2(r[2] / 1088 * W), height: f2(r[3] / 1088 * W) }, cp); });
      var sw = S("path", { d: "M-70,-230 L40,-230 L-60,230 L-170,230 Z M72,-230 L100,-230 L0,230 L-28,230 Z", fill: "#EAF6FF", opacity: 0.5 }, S("g", { "clip-path": "url(#" + id + ")" }, T));
      return function (t, k, go, fl) {
        s1(t); s2(t); shift(Wd, mix(-178, 0, k)); go = go || 0; fl = fl || 0; var z = mix(0.33, 1, k), x = mix(0, -30 + 26 * go, k), y = mix(410, 556, k) + 7 * Math.sin(t * 1.5), r = mix(-22, -4, k) + 1.6 * Math.sin(t * 0.8), a = r * Math.PI / 180, X = x - 176 * z * Math.sin(a), Y = y + 176 * z * Math.cos(a), wd = mix(130, 470, k);
        V4.xf(T, x, y, { s: z * (1 + 0.03 * fl), r: r }); gl.at(x, y, 0.4 + 0.25 * fl, mix(0.5, 1.7, k)); pu.paint(t, X, Y, mix(270, 820, k), 0.8 + 0.2 * fl); bm.setAttribute("d", "M" + f2(X - 26 * z) + "," + f2(Y) + " L" + f2(X + 26 * z) + "," + f2(Y) + " L" + f2(X + wd) + ",1000 L" + f2(X - wd) + ",1000 Z"); V4.op(bm, 0.13 + 0.12 * fl);
        var u = seg(go, 1.12, 2.05, E.io2); sw.setAttribute("transform", "translate(" + f2(mix(-0.68, 0.72, u) * W) + ",0)"); V4.op(sw, u > 0 && u < 1 ? 0.5 : 0); };
    },
    // 5: the dot on the map of a town
    function (st, g) {
      var M = S("g", null, g); plan(st, M); S("rect", { x: -1000, y: -60, width: 2000, height: 470, fill: "url(#p65-" + st.ctx.id + ")" }, g); var lg = S("linearGradient", { id: "p65-" + st.ctx.id, x1: 0, y1: 0, x2: 0, y2: 1 }, st.ctx.defs); [[0, 0.96], [0.62, 0.9], [1, 0]].forEach(function (q) { S("stop", { offset: q[0], "stop-color": "#EFE4C8", "stop-opacity": q[1] }, lg); }); var veil = g.lastChild, d = GPS.dot(g);
      return function (t, k) { var z = mix(0.62, 1.12, k) * (1 + 0.012 * t % 1 * 0); M.setAttribute("transform", "translate(0," + V4.f2(mix(536, 680, k)) + ") scale(" + z.toFixed(4) + ")"); V4.op(veil, seg(k, 0.4, 1)); d.at(0, mix(536, 680, k), { r: mix(96, 190, k) * (1 + 0.03 * Math.sin(t * 2.2)), s: mix(1.05, 1.9, k), t: t }); };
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
      c.pg.setAttribute("transform", "translate(" + f2(cx) + "," + f2(r.y - mix(Y, -14, k) + (1 - z) * 620) + ") scale(" + z.toFixed(4) + ")"); if (!c.cv || q.lift > 0) c.pic(t, k, q.go || 0, q.fl || 0);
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
      R.forEach(function (e, j) { if (j !== i) D.paint(q, j, e, { o: u >= 1 ? 0 : 1 }); }); D.paint(q, i, r, { go: t - FULL + 0.5, fl: i ? Math.sin(Math.PI * clamp((t - o.at + 0.05) / 0.95, 0, 1)) : seg(t, o.at - 0.03, o.at + 0.12, E.out3) * (1 - seg(t, o.at + 0.5, o.at + 1.1, E.io2)) /* the star is at its brightest on its name */, zoom: 1 + 0.035 * seg(t, FULL - 0.3, o.out + 0.6, E.sine) });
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
