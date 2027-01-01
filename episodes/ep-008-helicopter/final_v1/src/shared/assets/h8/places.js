/* ep-008: the places that are cut from paper in code. window.PLACE, load after h8/heli.js. Every place fills x0..x1; o.y = its horizon or ground line. */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, op = V4.op, paper = H8.paper, lift = H8.lift;
  function sky(st, g, c, list, o) { S("rect", { x: o.x0, y: o.top == null ? -40 : o.top, width: o.x1 - o.x0, height: 1300, fill: paper(g, c) }, g); SPACE.sheets(st, g, list, { x0: o.x0 - 10, x1: o.x1 + 10, top: (o.top == null ? -40 : o.top) - 30 }); }
  var D = function (o) { return Object.assign({ x0: -500, x1: 2420, y: 830 }, o || {}); };
  // a tree of three round paper crowns; h high, its foot at x, y
  function tree(parent, x, y, h, o) {
    o = Object.assign({ c: "#7E9A5E", c2: "#93AC70", trunk: "#7A5A3E", seed: 1 }, o || {}); var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")" }, parent); S("path", { d: "M" + -h * 0.035 + ",0 L" + -h * 0.022 + "," + -h * 0.5 + " H" + h * 0.022 + " L" + h * 0.035 + ",0 Z", fill: paper(parent, o.trunk) }, g);
    var c = S("g", { filter: lift(parent) }, g); [[-0.17, 0.5, 0.17], [0.17, 0.52, 0.18], [0, 0.72, 0.23]].forEach(function (q, i) { S("circle", { cx: f2(q[0] * h), cy: f2(-q[1] * h), r: f2(q[2] * h), fill: paper(parent, i === 2 ? o.c2 : o.c) }, c); }); if (o.blossom) { var r = Kit.rng("bl" + x), d = ""; for (var i = 0; i < 26; i++) { var a = r() * 6.28, q = Math.sqrt(r()); d += "M" + f2(0.3 * h * q * Math.cos(a)) + "," + f2(-0.62 * h + 0.28 * h * q * Math.sin(a)) + "h0.01"; } S("path", { d: d, stroke: o.blossom, "stroke-width": f2(h * 0.035), "stroke-linecap": "round" }, g); } return g;
  }
  // grass that bends; .paint(t, wind 0..1, from x): blades of grass lean away from x
  function grass(parent, o) { o = Object.assign({ x0: 0, x1: 1920, y: 1000, dy: 60, n: 70, h: 34, color: "#8B9A55", seed: "grass" }, o || {}); var r = Kit.rng(o.seed), P = [], g = S("g", null, parent); for (var i = 0; i < o.n; i++) P.push([mix(o.x0, o.x1, (i + r()) / o.n), o.y + r() * o.dy, o.h * (0.7 + 0.7 * r()), r() * 6.28, S("path", { stroke: o.color, "stroke-width": 5, "stroke-linecap": "round", fill: "none" }, g)]); return { g: g, paint: function (t, w, x) { P.forEach(function (p) { var s = p[0] < x ? -1 : 1, b = p[2] * (0.1 * Math.sin(t * 1.4 + p[3]) + (w || 0) * s * (0.95 + 0.25 * Math.sin(t * 17 + p[3])) * Math.exp(-Math.abs(p[0] - x) / 900)); p[4].setAttribute("d", "M" + f2(p[0]) + "," + f2(p[1]) + " q" + f2(b * 0.2) + "," + f2(-p[2] * 0.6) + " " + f2(b) + "," + f2(-p[2] * (1 - 0.35 * Math.min(1, Math.abs(b / p[2]))))); }); return this; } }; }
  function hill(g, o, y, amp, color, seed) { var d = "M" + o.x0 + ",1300", x; for (x = o.x0; x <= o.x1; x += 40) d += " L" + x + "," + f2(y + amp * (0.6 * Math.sin(x / 310 + seed) + 0.4 * Math.sin(x / 137 + seed * 2.3))); return S("path", { d: d + " L" + o.x1 + ",1300 Z", fill: paper(g, color) }, g); }
  // a wide meadow under a calm sky: kind "summer", "autumn", "spring"
  function field(st, g, o) {
    o = Object.assign(D(o), { kind: (o && o.kind) || "summer" }); var K = { summer: ["#8FA868", "#A3B87A", "#B9C68C"], autumn: ["#A9A35E", "#BDB373", "#CBBF86"], spring: ["#93B06C", "#A9C280", "#C0D092"] }[o.kind];
    sky(st, g, "#F5EACB", [["#ECE9D2", o.y - 120, 0.4], ["#DAE4D7", o.y - 270, 1.7], ["#C4DADB", o.y - 440, 3], ["#ADCCD6", o.y - 620, 4.2]], o); hill(g, o, o.y - 70, 26, "#A9BFA6", 1.2); hill(g, o, o.y - 34, 18, K[2], 3.1); hill(g, o, o.y, 10, K[1], 0.4); hill(g, o, o.y + 120, 9, K[0], 2.2); return g;
  }
  function storm(st, g, o) { o = D(o); sky(st, g, "#C5CDCB", [["#B4BFC1", 640, 0.4], ["#9FADB3", 470, 1.7], ["#8896A0", 300, 3], ["#6F7F8B", 130, 4.2]], o); return g; }
  // the grey sea; rows in front of each other. .rows[i] groups: a ship can lie between them (use .slot(i))
  function waves(g, o) { o = Object.assign({ x0: -500, x1: 2420, y: 700, rows: 5, step: 62, wl: 190, amp: 17, colors: ["#7F9DA9", "#6C8D9B", "#5B7D8D", "#4B6C7E", "#3D5C6F"], to: 1300 }, o || {}); return V4.sea(g, o); }
  // the red ground: pale salmon sky, far hills, stones
  function mars(st, g, o) {
    o = D(o); sky(st, g, "#F3CFA9", [["#F0C39B", o.y - 150, 0.6], ["#EBB489", o.y - 330, 2.1], ["#E4A57C", o.y - 500, 3.3], ["#DB9670", o.y - 650, 4.4]], o); hill(g, o, o.y - 60, 34, "#D79A7C", 0.8); hill(g, o, o.y - 22, 26, "#C98468", 2.6); hill(g, o, o.y + 18, 8, "#BE6C49", 1.1); hill(g, o, o.y + 130, 12, "#B4603D", 3.4); hill(g, o, o.y + 270, 14, "#A95635", 5.2);
    var r = Kit.rng("mars" + (o.seed || "")), i; for (i = 0; i < 34; i++) { var u = r(), y = o.y + 40 + (300 * u * u + 20 * u), s = 5 + 26 * u * u * (0.5 + r()), x = mix(o.x0, o.x1, r()); S("path", { d: "M" + f2(-s) + ",0 L" + f2(-s * 0.7) + "," + f2(-s * 0.55) + " L" + f2(s * 0.1) + "," + f2(-s * 0.8) + " L" + f2(s * 0.8) + "," + f2(-s * 0.45) + " L" + f2(s) + ",0 Z", fill: i % 3 ? "#D9A184" : "#8F4629", transform: "translate(" + f2(x) + "," + f2(y) + ")" }, g); } return g;
  }
  // a clear evening or day over plain ground: rooms and diagrams. o.wall, o.floor
  function plain(st, g, o) { o = Object.assign({ c: "#EFE4CB", x0: -500, x1: 2420 }, o || {}); S("rect", { x: o.x0, y: -500, width: o.x1 - o.x0, height: 2100, fill: paper(g, o.c) }, g); return g; }
  // the pale paper hills under the diagrams (the look of the approved drawings)
  function dunes(st, g, o) { o = Object.assign({ x0: -500, x1: 2420, y: 930, c: "#EFE6CF" }, o || {}); plain(st, g, o); hill(g, o, o.y, 16, "#DCD2AF", 0.7); hill(g, o, o.y + 62, 13, "#CBC095", 2.9); return g; }
  // a bush and a flat tree of the African savanna
  function acacia(parent, x, y, h) { var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")" }, parent); S("path", { d: "M" + f2(-h * 0.03) + ",0 C" + f2(-h * 0.02) + "," + f2(-h * 0.4) + " " + f2(-h * 0.1) + "," + f2(-h * 0.55) + " " + f2(-h * 0.26) + "," + f2(-h * 0.74) + " M0," + f2(-h * 0.3) + " C" + f2(h * 0.02) + "," + f2(-h * 0.5) + " " + f2(h * 0.1) + "," + f2(-h * 0.6) + " " + f2(h * 0.24) + "," + f2(-h * 0.76), stroke: "#7A5B42", "stroke-width": f2(h * 0.05), fill: "none", "stroke-linecap": "round" }, g); var c = S("g", { filter: lift(parent) }, g); S("path", { d: "M" + f2(-h * 0.62) + "," + f2(-h * 0.72) + " C" + f2(-h * 0.56) + "," + f2(-h * 0.94) + " " + f2(h * 0.5) + "," + f2(-h * 0.98) + " " + f2(h * 0.6) + "," + f2(-h * 0.72) + " C" + f2(h * 0.3) + "," + f2(-h * 0.66) + " " + f2(-h * 0.3) + "," + f2(-h * 0.66) + " " + f2(-h * 0.62) + "," + f2(-h * 0.72) + " Z", fill: paper(parent, "#84985C") }, c); return g; }
  function africa(st, g, o) { o = D(o); sky(st, g, "#F7EBCB", [["#F4E2B8", o.y - 160, 0.6], ["#EFE0C0", o.y - 330, 2.1], ["#DFE0CC", o.y - 500, 3.3], ["#CBD9D2", o.y - 660, 4.4]], o); hill(g, o, o.y - 60, 30, "#D9A27C", 1.7); hill(g, o, o.y - 20, 22, "#DDBE84", 0.3); hill(g, o, o.y + 30, 10, "#C3BD79", 2.4); hill(g, o, o.y + 150, 12, "#A9AE66", 4.1); return g; }
  // Titan: thick orange haze and low dark dunes
  function titan(st, g, o) { o = D(o); sky(st, g, "#E9A85A", [["#E39C4F", o.y - 170, 0.6], ["#DA9148", o.y - 350, 2.1], ["#CE8541", o.y - 520, 3.3], ["#C07A3B", o.y - 700, 4.4]], o); hill(g, o, o.y - 50, 16, "#B87436", 2.1); hill(g, o, o.y - 14, 18, "#9C5E2D", 0.9); hill(g, o, o.y + 26, 10, "#7F4A26", 3.7); hill(g, o, o.y + 150, 14, "#6A3D21", 5.1); return g; }
  // stars and the dark
  function space(st, g, o) { o = Object.assign({ x0: -500, x1: 2420, seed: "sp8" }, o || {}); var s = GPS.sky(g, "space", { x0: o.x0, x1: o.x1 }), a = V4.stars(g, o.seed, 190), b = SPACE.bigStars ? SPACE.bigStars(g, o.seed + "b", 12, [40, 60, 1880, 1020]) : null; return { g: s, paint: function (t) { a(t); if (b) b(t); } }; }
  // a row of books on a shelf, from x0 to x1, standing on y; o.gap = [x0, x1] stays free
  function books(parent, x0, x1, y, h, seed, o) {
    o = o || {}; var r = Kit.rng(seed), x = x0, col = o.colors || ["#7E4B38", "#5F6B4E", "#3F5666", "#A27A45", "#8B3F34", "#6A5A72", "#B59A68", "#4A4038"], g = S("g", null, parent), d = ["", "", "", "", "", "", "", ""], b = "", k = 0;
    while (x < x1 - 14) {
      var w = Math.min(x1 - x, h * (0.09 + 0.13 * r())), H = h * (0.78 + 0.2 * r());
      if (o.gap && x > o.gap[0] - 6 && x < o.gap[1]) { x = o.gap[1]; continue; }
      if (o.gap && x < o.gap[0] && x + w > o.gap[0]) w = o.gap[0] - x;
      if (w > 9) { d[k % 8] += V4.rr(x + 1, y - H, w - 2, H, 3) + " "; b += "M" + f2(x + 3) + "," + f2(y - H * 0.84) + " H" + f2(x + w - 3) + " M" + f2(x + 3) + "," + f2(y - H * 0.16) + " H" + f2(x + w - 3) + " "; }
      x += w; k += 1 + Math.floor(r() * 3);
    }
    d.forEach(function (q, i) { if (q) S("path", { d: q, fill: paper(parent, col[i]) }, g); }); S("path", { d: b, stroke: "#E0C68C", "stroke-width": 3, "stroke-opacity": 0.7 }, g); return g;
  }
  // a kite with a tail; its place is the knot where the line is tied
  function kite(parent, h, c1, c2) {
    var g = S("g", null, parent), tl = S("path", { stroke: "#7A5A3E", "stroke-width": f2(h * 0.018), fill: "none", "stroke-linecap": "round" }, g), bw = S("path", { fill: c1 }, g), q = S("g", { filter: lift(parent) }, g);
    S("path", { d: "M0," + -h * 0.42 + " L" + h * 0.32 + ",0 L0," + h * 0.58 + " L" + -h * 0.32 + ",0 Z", fill: paper(parent, c1) }, q);
    S("path", { d: "M0," + -h * 0.42 + " L" + h * 0.32 + ",0 L0,0 Z M0,0 L0," + h * 0.58 + " L" + -h * 0.32 + ",0 Z", fill: paper(parent, c2) }, q);
    S("path", { d: "M0," + -h * 0.42 + " V" + h * 0.58 + " M" + -h * 0.32 + ",0 H" + h * 0.32, stroke: "#7A5A3E", "stroke-width": f2(h * 0.014) }, q);
    return { g: g, at: function (x, y, p) { V4.xf(g, x, y, p); return this; }, paint: function (t) {
      var P = [], d = "", i; for (i = 0; i <= 14; i++) { var u = i / 14; P.push([h * 0.12 * u * Math.sin(t * 4 - u * 6), h * (0.58 + 0.75 * u)]); } tl.setAttribute("d", V4.toD(P));
      [4, 7, 10, 13].forEach(function (j) { var p = P[j], s = h * 0.045; d += "M" + f2(p[0]) + "," + f2(p[1]) + " l" + f2(-s * 1.5) + "," + f2(-s) + " v" + f2(2 * s) + " Z M" + f2(p[0]) + "," + f2(p[1]) + " l" + f2(s * 1.5) + "," + f2(-s) + " v" + f2(2 * s) + " Z "; }); bw.setAttribute("d", d); return this; } };
  }
  // a ceiling fan; 0, 0 = where it hangs on the ceiling; L = its rod
  function fan(parent, R, L) {
    var g = S("g", null, parent), bk = S("g", null, g), m = S("g", null, g), fr = S("g", null, g);
    S("path", { d: "M-9,0 H9 V" + L + " H-9 Z", fill: paper(parent, "#8C7A5C") }, m); S("path", { d: "M-52,-4 H52 L30,34 H-30 Z", fill: paper(parent, "#C9A864"), filter: lift(parent) }, m);
    S("path", { d: "M" + -R * 0.15 + "," + (L + 4) + " Q" + -R * 0.15 + "," + (L - 34) + " 0," + (L - 36) + " Q" + R * 0.15 + "," + (L - 34) + " " + R * 0.15 + "," + (L + 4) + " V" + (L + 34) + " Q0," + (L + 66) + " " + -R * 0.15 + "," + (L + 34) + " Z", fill: paper(parent, "#C9A864"), filter: lift(parent) }, m);
    var h = S("g", { transform: "translate(0," + (L + 14) + ")" }, fr), b = S("g", { transform: "translate(0," + (L + 14) + ")" }, bk), ro = H8.rotor(h, { R: R, n: 5, k: 0.17, w: R * 0.17, shape: "cloth", pitch: 14, color: "#A9774C", under: "#8A5C38", back: b, disk: 0.16, diskColor: "#C9A57C" });
    return { g: g, rotor: ro, y: L + 14, at: function (x, y, q) { V4.xf(g, x, y, q); return this; }, paint: function (turn, v) { ro.paint(turn, { v: v, cone: 0, droop: 0 }); return this; } };
  }
  window.PLACE = { books: books, kite: kite, fan: fan, sky: sky, tree: tree, grass: grass, hill: hill, field: field, storm: storm, waves: waves, mars: mars, plain: plain, dunes: dunes, acacia: acacia, africa: africa, titan: titan, space: space };
})();
