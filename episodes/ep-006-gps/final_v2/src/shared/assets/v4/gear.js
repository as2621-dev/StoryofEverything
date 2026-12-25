/* ep-004 v4: the telegraph's working parts, in cut paper. Every piece stands on its own origin (bottom centre) and is set by a
 * number 0..1, so a scene can drive them from its clock. Load after v4.js. window.GEAR */
(function () {
  "use strict";
  var S = V4.S, C = V4.C, f2 = V4.f2, clamp = V4.clamp, draw = V4.draw;
  var WOOD = "#8A6238", WOOD2 = "#6E4C2B", BRASS = "#C99A45", BRASS2 = "#A47A30", IRON = "#7F868B", IRON2 = "#5E656B", BLACK = "#2B2620";
  // glass jars with two plates each, in a wooden tray; + on the right, - on the left. n jars, 92 px apart
  function battery(parent, o) {
    o = o || {}; var n = o.n || 4, g = S("g", null, parent), W = n * 92, x0 = -W / 2;
    var P = [];
    for (var i = 0; i < n; i++) {
      var x = x0 + 46 + i * 92;
      P.push({ d: V4.rr(x - 38, -176, 76, 160, 12), fill: "#DCE6E2" });
      P.push({ d: "M" + (x - 32) + ",-118 H" + (x + 32) + " V-34 a10,10 0 0 1 -10,10 H" + (x - 22) + " a10,10 0 0 1 -10,-10 Z", fill: "#7FAFB9", flat: true });
      P.push({ d: "M" + (x - 22) + ",-196 h15 v150 h-15 Z", fill: "#A9AEB0", flat: true }); P.push({ d: "M" + (x + 7) + ",-196 h15 v150 h-15 Z", fill: C.copper, flat: true });
      P.push({ d: "M" + (x - 30) + ",-160 V-52", stroke: "#FFFFFF", sw: 5, flat: true });
      if (i < n - 1) P.push({ d: "M" + (x + 14) + ",-196 C" + (x + 24) + ",-226 " + (x + 66) + ",-226 " + (x + 78) + ",-196", stroke: BRASS, sw: 8, flat: true });
    }
    P.push({ d: "M" + (x0 - 14) + ",-46 H" + (x0 + W + 14) + " V0 H" + (x0 - 14) + " Z", fill: WOOD }); P.push({ d: "M" + (x0 - 2) + ",-32 H" + (x0 + W + 2), stroke: "#A77B4A", sw: 4, flat: true });
    draw(g, P);
    V4.txt(g, "–", { x: x0 + 16, y: -9, size: 34, fill: "#F4EFE2" }); V4.txt(g, "+", { x: x0 + W - 14, y: -8, size: 38, fill: "#F4EFE2" });
    return { g: g, W: W, plus: [x0 + W - 32 + 0, -196], minus: [x0 + 32, -196] };
  }
  // the switch: a brass bar on a post, a black knob at its right end, and a contact underneath. set(u): 0 = open, 1 = pressed
  function key(parent) {
    var g = S("g", null, parent);
    draw(g, [{ d: V4.rr(-240, -34, 480, 34, 8), fill: WOOD }, { d: "M-226,-20 H226", stroke: "#A77B4A", sw: 4, flat: true }, { d: "M-112,-112 h24 v80 h-24 Z M-130,-34 h60 v-14 h-60 Z", fill: BRASS2 }, { d: "M58,-34 h64 v-12 h-64 Z", fill: BRASS2 }, { d: "M76,-46 h28 v-26 h-28 Z", fill: BRASS }]);
    var spk = V4.glow(g, "copper", 60), lev = S("g", null, g);
    draw(lev, [{ d: V4.rr(-116, -13, 370, 24, 10), fill: BRASS }, { d: "M-104,-5 H236", stroke: "#E4BE73", sw: 5, flat: true }, { d: "M176,11 h26 v12 h-26 Z", fill: BRASS2, flat: true }, { circle: [-0, 0, 13], fill: BRASS2 }, { d: "M208,-14 h24 v-16 h-24 Z", fill: BRASS2 }, { d: "M184,-30 C184,-56 256,-56 256,-30 Z", fill: BLACK }, { d: "M196,-41 q24,-10 46,0", stroke: "#6B6156", sw: 4, flat: true }]);
    return { g: g, contact: [90, -72], post: [-100, -40], knob: [120, -152], set: function (u) { var a = -7.5 * (1 - u); lev.setAttribute("transform", "translate(-100,-104) rotate(" + f2(a) + ")"); spk.at(90, -78, 0.9 * V4.seg(u, 0.85, 1), 1); this.a = a; return this; },
      tip: function (u) { var a = -7.5 * (1 - u) * Math.PI / 180, x = 220, y = -46; return [-100 + x * Math.cos(a) - y * Math.sin(a), -104 + x * Math.sin(a) + y * Math.cos(a)]; } };
  }
  // an iron core with copper wire wound around it. wind(u): turns on; hot(u, t): it is a magnet. h = core height
  function magnet(parent, o) {
    o = o || {}; var h = o.h || 250, n = o.turns || 11, w = o.w || 74, cw = w + 66, g = S("g", null, parent), fld = S("g", null, g), arcs = [];
    [0, 1, 2].forEach(function (i) { [-1, 1].forEach(function (s) { arcs.push([S("path", { fill: "none", stroke: C.red, "stroke-width": 7, "stroke-linecap": "round" }, fld), i, s]); }); });
    draw(g, [{ d: "M" + f2(-cw * 0.72) + ",-30 H" + f2(cw * 0.72) + " V0 H" + f2(-cw * 0.72) + " Z", fill: IRON2 }, { d: "M" + -w / 2 + "," + -h + " H" + w / 2 + " V-28 H" + -w / 2 + " Z", fill: IRON }, { d: "M" + f2(-w / 2 + 13) + "," + (-h + 8) + " V-34", stroke: "#B4BABD", sw: 9, flat: true }]);
    var redC = S("path", { d: "M" + -w / 2 + "," + -h + " H" + w / 2 + " V-28 H" + -w / 2 + " Z", fill: C.red, opacity: 0 }, g), tg = S("g", null, g), th = (h - 78) / n, ts = [];
    for (var i = 0; i < n; i++) { var y = -40 - (i + 0.5) * th, a = S("g", null, tg); S("path", { d: V4.rr(-cw / 2, y - th * 0.44, cw, th * 0.88, th * 0.44), fill: C.copper, stroke: "#8E4A22", "stroke-width": 2 }, a); S("path", { d: "M" + f2(-cw / 2 + 10) + "," + f2(y - th * 0.14) + " H" + f2(cw / 2 - 18), stroke: "#F0B07A", "stroke-width": f2(th * 0.2), "stroke-linecap": "round", fill: "none" }, a); ts.push([a, S("path", { d: "M" + f2(-cw / 2 + 6) + "," + f2(y) + " H" + f2(cw / 2 - 6), stroke: "#FFF3DA", "stroke-width": f2(th * 0.42), "stroke-linecap": "round", "stroke-dasharray": "0.1 " + f2(cw / 3), fill: "none" }, a)]); }
    var api = { g: g, h: h, cw: cw, top: -h, foot: [-cw / 2, -40 - th / 2], head: [-cw / 2, -40 - (n - 0.5) * th],
      wind: function (u) { ts.forEach(function (q, i) { var v = clamp(u * n - i, 0, 1); V4.op(q[0], v); q[0].setAttribute("transform", "translate(" + f2(-30 * (1 - v)) + ",0)"); }); return api; },
      hot: function (u, t, dots) { redC.setAttribute("opacity", f2(0.62 * u)); arcs.forEach(function (q) { var k = ((t * 0.9 + q[1] / 3) % 1), R = 60 + 90 * k, s = q[2]; q[0].setAttribute("d", "M" + f2(s * (w / 2 + 6 + R * 0.25)) + "," + f2(-h - 8 - R * 0.35) + " C" + f2(s * (w / 2 + R)) + "," + f2(-h - R * 0.5) + " " + f2(s * (w / 2 + R * 1.25)) + "," + f2(-h + R * 0.5) + " " + f2(s * (w / 2 + 36 + R * 0.55)) + "," + f2(-h + R * 0.95)); V4.op(q[0], u * Math.sin(k * Math.PI) * 0.8); }); ts.forEach(function (q, i) { q[1].setAttribute("stroke-dashoffset", f2(-t * 190 - i * 9)); V4.op(q[1], dots == null ? u : dots); }); return api; } };
    return api;
  }
  // a metal arm on a pivot. dir -1: the arm reaches left from the pivot, +1: right. set(u): 1 = pulled down
  function arm(parent, o) {
    var g = S("g", null, parent), L = o.len, d = o.dir || -1, up = o.up == null ? 4.2 : o.up, px = o.plate, X = function (x) { return d * x; }, box = function (a, b, y0, y1) { return "M" + f2(X(a)) + "," + y0 + " L" + f2(X(b)) + "," + y0 + " L" + f2(X(b)) + "," + y1 + " L" + f2(X(a)) + "," + y1 + " Z"; };
    var P = [{ d: box(-46, L, -13, 13), fill: "#8B9196" }, { d: "M" + f2(X(-30)) + ",-4 L" + f2(X(L - 12)) + ",-4", stroke: "#C3C9CB", sw: 5, flat: true }, { d: box(px - 66, px + 66, 13, 42), fill: IRON2 }];
    if (o.tip === "stylus") P.push({ d: "M" + f2(X(L - 34)) + ",13 L" + f2(X(L - 6)) + ",13 L" + f2(X(L - 14)) + ",70 L" + f2(X(L - 20)) + ",92 L" + f2(X(L - 26)) + ",70 Z", fill: BLACK });
    else P.push({ d: box(L - 40, L - 8, 13, 40), fill: BRASS });
    P.push({ circle: [0, 0, 17], fill: BRASS }, { circle: [0, 0, 6], fill: BLACK, flat: true });
    draw(g, P);
    return { g: g, at: function (x, y, u) { g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(-d * up * (1 - u)) + ")"); return this; }, pt: function (x, y, u, r, h) { var a = -d * up * (1 - u) * Math.PI / 180, q = d * r; return [x + q * Math.cos(a) - h * Math.sin(a), y + q * Math.sin(a) + h * Math.cos(a)]; } };
  }
  // a coil spring between two points
  function spring(parent, n, w) {
    var p = S("path", { fill: "none", stroke: "#4B5157", "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, parent), q = S("path", { fill: "none", stroke: "#AEB5B8", "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round" }, parent); n = n || 9; w = w || 26;
    return { g: p, at: function (x0, y0, x1, y1) { var d = "M" + f2(x0) + "," + f2(y0), L = y1 - y0; for (var i = 0; i < n; i++) d += " L" + f2(x0 + (x1 - x0) * (i + 0.5) / n + (i % 2 ? w : -w)) + "," + f2(y0 + 12 + (L - 24) * (i + 0.5) / n); d += " L" + f2(x1) + "," + f2(y1); p.setAttribute("d", d); q.setAttribute("d", d); } };
  }
  // the hand that presses (it comes in from the right); at(x, y): where the fingertip is
  function hand(parent, w, reach) { // the sleeve is carried on past the picture's right edge, so the arm never ends inside the frame
    var W = w || 760, H = W * 661 / 1739, p = V4.pic(parent, "hand-press", { w: W, ax: 0.028, ay: 0.385 }), R = reach == null ? 1700 : reach, x = (0.965 - 0.028) * W, st = V4.stageOf(parent);
    if (R) p.g.insertBefore(S("path", { d: "M" + f2(x) + "," + f2((0.205 - 0.385) * H) + " L" + f2(x + R) + "," + f2((0.13 - 0.385) * H) + " V" + f2((1.08 - 0.385) * H) + " L" + f2(x) + "," + f2((0.985 - 0.385) * H) + " Z", fill: Kit.paperFill(st.svg, "#3E4854") }), p.g.firstChild);
    return p; }
  // American Morse as sent in 1844: [duration in units, ...]; the gap inside O and R is 2 units
  var MORSE = { A: ".-", B: "-...", D: "-..", E: ".", G: "--.", H: "....", I: "..", K: "-.-", M: "--", N: "-.", O: ". .", R: ". ..", S: "...", T: "-", U: "..-", V: "...-", W: ".--" };
  // marks of a text laid out on a line: [{ x, w, ch }], letters [{ x, w, ch }], total width; unit u px
  function code(text, u) { var x = 0, m = [], l = []; text.split("").forEach(function (ch) { if (ch === " ") { x += 4 * u; return; } var a = x; MORSE[ch].split("").forEach(function (s) { if (s === " ") { x += u; return; } var w = s === "." ? u : 3 * u; m.push({ x: x, w: w, ch: ch }); x += w + u; }); x -= u; l.push({ ch: ch, x: a, w: x - a }); x += 3 * u; }); return { marks: m, letters: l, W: x - 3 * u }; }
  window.GEAR = { battery: battery, key: key, magnet: magnet, arm: arm, spring: spring, hand: hand, MORSE: MORSE, code: code, WOOD: WOOD, WOOD2: WOOD2, BRASS: BRASS, BRASS2: BRASS2, IRON: IRON, IRON2: IRON2, BLACK: BLACK };
})();
