/* ep-007 "The Freezer": what this film has that the GPS film did not. window.COLD, load after v6/gps.js and v7/sizes.js.
 * Everything is a pure function of time, like the rest of the library.
 *   heat(u)                        colour of a dot: 0 = slow and cold (blue) .. 1 = fast and warm (red)
 *   gas(parent, {n, r, seed, box}) dots that fly and bounce in a box: .paint(way, u, {o})      way = V4.beats([[t, px per second], ...])(t)
 *   cloud(parent, {n, r, seed})    a cloud of atoms: .paint(t, x, y, R, u, {o, ph, sq})
 *   halo(parent, colour, r)        a soft light in any colour: .at(x, y, o, s)
 *   stairs(parent)                 the staircase, 492 steps in a shaft: .at(worldX, worldY, k, screenX, screenY), .pos(step) -> [x, y, dir], .room(step, side, w, h, colour)
 *   kid(parent, h)                 the child with the lamp: .at(x, y, {dir, pose, s, o}), .on(stairs, step, t, {pose})
 *   counter(parent) .set(n)        STEPS LEFT          panel(parent, {size, sub}) .set("4.7")     a plate with figures
 *   badge(parent, 1..4 | "x")      the tricks: .at(x, y, {s, o, lit})
 *   therm(parent, h, {lo, hi, marks}) .set(degrees F)
 *   ice(parent, w, h, {rough, seed})  a block of ice, foot at 0, 0         pile(parent, {w, rows, ...}) .paint(level)
 *   warm(parent, {n}) .paint(t, x0, y0, x1, y1, a)   red waves: warmth on its way
 *   pipe(parent, pts, {w, cold, hot}) .paint(flow, a)   a pipe with a cold and a warm stretch and something running in it
 *   beam(parent, w) .paint(t, x0, y0, x1, y1, a)     laser light      bowl(parent, w, h)   a bowl of light      chamber(parent, w, h)   a glass box
 *   jar(parent, w, h, colour) .fill(u, t)            a glass bottle for one gas      bucket(parent, w) .paint(t, level)      mist(parent, o)      drops(parent, n)                */
(function () {
  "use strict";
  var C = V4.C, E = V4.E, S = V4.S, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land, xf = V4.xf, op = V4.op, rr = V4.rr, D2 = Math.PI / 180;
  var RED = "#C9452B", BLUE = "#2A73C2", GOLD = "#F4C95D";
  var paper = function (el, c) { return Kit.paperFill(V4.stageOf(el).svg, c); }, lift = function (el) { return Kit.filter(V4.stageOf(el).svg, "lift"); };

  // ------------------------------------------------------------------ colours
  function rgb(h) { return [1, 3, 5].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  function hex(a) { return "#" + a.map(function (v) { return ("0" + Math.round(clamp(v, 0, 255)).toString(16)).slice(-2); }).join(""); }
  function ramp(stops) { var q = stops.map(function (s) { return [s[0], rgb(s[1])]; }); return function (u) { for (var i = 1; i < q.length; i++) if (u <= q[i][0]) return hex(mix(q[i - 1][1], q[i][1], clamp((u - q[i - 1][0]) / (q[i][0] - q[i - 1][0]), 0, 1))); return hex(q[q.length - 1][1]); }; }
  var heat = ramp([[0, "#2C7CD2"], [0.28, "#5A9CD8"], [0.5, "#B9A3B4"], [0.72, "#DB7A5C"], [1, "#C83E25"]]);
  var blend = function (a, b, u) { return hex(mix(rgb(a), rgb(b), clamp(u, 0, 1))); };
  function halo(parent, color, r, k) {
    var st = V4.stageOf(parent); st.__ha = st.__ha || {}; var key = color + (k || "");
    if (!st.__ha[key]) { var id = "cd-h" + st.ctx.id + "-" + key.replace(/[^a-zA-Z0-9]/g, ""), g = S("radialGradient", { id: id }, st.ctx.defs); [[0, 0.85], [0.4, 0.34], [1, 0]].forEach(function (s) { S("stop", { offset: s[0], "stop-color": color, "stop-opacity": s[1] * (k || 1) }, g); }); st.__ha[key] = "url(#" + id + ")"; }
    var c = S("circle", { r: r, fill: st.__ha[key] }, parent);
    return { g: c, at: function (x, y, o, s) { c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); if (s != null) c.setAttribute("r", f2(Math.max(0, r * s))); op(c, o == null ? 1 : o); return this; } };
  }

  // ------------------------------------------------------------------ the dots: atoms
  function dots(parent, n, r, ring, rw) { var g = S("g", null, parent), a = []; for (var i = 0; i < n; i++) a.push(S("circle", { r: r, stroke: ring || "#FFF9EC", "stroke-width": f2(r * (rw || 0.34)) }, g)); return { g: g, el: a, r: r, put: function (i, x, y, col, s, o) { var c = a[i]; c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); if (col) c.setAttribute("fill", col); if (s != null) c.setAttribute("r", f2(r * s)); op(c, o == null ? 1 : o); } }; }
  function tri(z, L) { z = ((z % (2 * L)) + 2 * L) % (2 * L); return z > L ? 2 * L - z : z; }
  function gas(parent, o) {
    var r = Kit.rng(o.seed || "gas"), n = o.n || 60, b = o.box, W = b[2] - b[0], H = b[3] - b[1], d = dots(parent, n, o.r || 9, o.ring), P = [];
    for (var i = 0; i < n; i++) { var a = r() * 6.283; if (Math.abs(Math.cos(a)) < 0.2) a += 0.5; P.push([r() * 2 * W, r() * 2 * H, Math.cos(a), Math.sin(a), 0.6 + 0.8 * r(), r()]); }
    var pos = function (i, way) { var p = P[i]; return [b[0] + tri(p[0] + p[2] * p[4] * way, W), b[1] + tri(p[1] + p[3] * p[4] * way, H)]; };
    return { g: d.g, d: d, n: n, P: P, pos: pos, paint: function (way, u, q) { q = q || {}; op(d.g, q.o == null ? 1 : q.o); if (q.o === 0) return; for (var i = 0; i < n; i++) { var p = pos(i, way), v = typeof u === "function" ? u(i, p) : u; d.put(i, p[0], p[1], q.col ? q.col(i, p) : heat(clamp(v + 0.12 * (P[i][5] - 0.5), 0, 1)), q.s, q.show ? q.show(i, p) : 1); } } };
  }
  function cloud(parent, o) {
    o = o || {}; var r = Kit.rng(o.seed || "cloud"), n = o.n || 46, g = S("g", null, parent), h = o.halo === false ? null : halo(g, o.glow || "#6FB2EE", 100), d = dots(g, n, o.r || 8, o.ring || "#CBE4F8", o.rw || 0.24), P = [];
    for (var i = 0; i < n; i++) P.push([r() * 6.283, Math.sqrt(r()), 0.7 + r(), 0.7 + r(), r() * 6.283, r() * 6.283, r()]);
    return { g: g, d: d, n: n, P: P, paint: function (t, x, y, R, u, q) {
      q = q || {}; op(g, q.o == null ? 1 : q.o); if (q.o === 0) return; var ph = q.ph == null ? t * 4 : q.ph; if (h) h.at(x, y, (q.glow == null ? 0.5 : q.glow), R * (q.hs || 2.1) / 100);
      for (var i = 0; i < n; i++) { var p = P[i], uu = typeof u === "function" ? u(i) : u, a = R * 0.42 * Math.pow(uu, 1.3) + 1.7, k = 0.8 + 2.2 * uu, z = R * p[1] * (1 - 0.2 * uu); d.put(i, x + z * Math.cos(p[0]) + a * Math.sin(p[2] * ph * k + p[4]), y + (q.sq || 1) * z * Math.sin(p[0]) + a * Math.sin(p[3] * ph * k + p[5]), heat(clamp(uu + 0.1 * (p[6] - 0.5), 0, 1)), q.s, q.show ? q.show(i) : 1); }
    } };
  }

  // ------------------------------------------------------------------ the staircase
  // 492 steps, one for every degree Fahrenheit from melting ice (32) down to absolute zero (-459.67), in a deep shaft that is cut open like a dollhouse
  var N = 492, TR = 64, RI = 40, FL = 12, SW = TR * FL, LA = 120;
  var ROCK = ramp([[0, "#B99C70"], [0.05, "#A98F6C"], [0.16, "#8B857A"], [0.4, "#647883"], [0.72, "#40586D"], [1, "#2A3E57"]]), WALL = ramp([[0, "#66523D"], [0.07, "#544C43"], [0.3, "#364753"], [0.7, "#1F3143"], [1, "#111E2E"]]), STEP = ramp([[0, "#EAD8AE"], [0.08, "#D9CDAD"], [0.3, "#AEBCBC"], [0.7, "#7C9DB4"], [1, "#6590B6"]]);
  function stepX(s) { var i = Math.floor((s - 1) / FL), u = s - FL * i; if (s <= 0) return -40; var x = u === FL ? SW + 24 : (u - 0.5) * TR; return i % 2 ? SW - x : x; }
  function stepPos(s) { s = clamp(s, 0, N); var a = Math.floor(s), u = s - a, x0 = stepX(a), x1 = stepX(Math.min(N, a + 1)), i = Math.floor(Math.max(0, a) / FL); return [mix(x0, x1, u), RI * (a + E.io2(clamp((u - 0.25) / 0.6, 0, 1))), i % 2 ? -1 : 1]; }
  function stairs(parent, o) {
    o = o || {}; var g = S("g", null, parent), r = Kit.rng("cold-rock"), D = N * RI, i, j, x, d, WI = o.wide || 2300, X0 = -WI, X1 = SW + WI;
    var eL = function (y) { return -LA - 14 + 13 * Math.sin(y / 170) + 7 * Math.sin(y / 61); }, eR = function (y) { return SW + LA + 14 + 13 * Math.sin(y / 190 + 2) + 7 * Math.sin(y / 53 + 1); };
    for (i = 0; i < N / FL; i++) S("rect", { x: -LA - 60, y: i * FL * RI - 1, width: SW + 2 * LA + 120, height: FL * RI + 2, fill: paper(parent, WALL(i * FL / N)) }, g);
    S("rect", { x: -LA - 60, y: D, width: SW + 2 * LA + 120, height: 2600, fill: paper(parent, "#0C1622") }, g);
    // layers of rock on both sides, each one a sheet of paper that lies over the one below
    var ys = [0]; while (ys[ys.length - 1] < D) ys.push(ys[ys.length - 1] + 170 + 230 * r()); ys.push(D + 2600);
    for (j = ys.length - 2; j >= 0; j--) [0, 1].forEach(function (sd) {
      var y0 = ys[j], y1 = ys[j + 1] + 46, c = ROCK(clamp(y0 / D, 0, 1)), c2 = blend(c, j % 2 ? "#FFF3D6" : "#0E1A28", 0.09), y, d = "", ph = r() * 6; if (y0 > 0) y0 += 0;
      if (sd === 0) { d = "M" + X0 + "," + f2(y1) + " V" + f2(y0); for (x = X0; x < -LA; x += 110) d += " L" + x + "," + f2(y0 + (j ? 12 * Math.sin(x / 190 + ph) : 0)); for (y = y0; y <= y1; y += 40) d += " L" + f2(eL(y)) + "," + f2(y); }
      else { d = "M" + X1 + "," + f2(y1) + " V" + f2(y0); for (x = X1; x > SW + LA; x -= 110) d += " L" + x + "," + f2(y0 + (j ? 12 * Math.sin(x / 190 + ph) : 0)); for (y = y0; y <= y1; y += 40) d += " L" + f2(eR(y)) + "," + f2(y); }
      S("path", { d: d + " Z", fill: paper(parent, c2) }, g); var st = "";
      for (var k = 0; k < 7; k++) { var px = sd ? SW + LA + 70 + 900 * r() : -LA - 70 - 900 * r(), py = y0 + 50 + (y1 - y0 - 110) * r(), w = 14 + 34 * r(), h = w * (0.45 + 0.3 * r()); st += "M" + f2(px - w) + "," + f2(py) + " Q" + f2(px - w * 0.7) + "," + f2(py - h) + " " + f2(px) + "," + f2(py - h) + " T" + f2(px + w) + "," + f2(py) + " Q" + f2(px + w * 0.4) + "," + f2(py + h) + " " + f2(px - w * 0.3) + "," + f2(py + h * 0.8) + " Z "; }
      S("path", { d: st, fill: blend(c, "#0E1A28", 0.16) }, g);
    });
    var rooms = S("g", null, g), lines = "", F = S("g", null, g);
    for (i = 0; i < N / FL; i++) { // one flight after the other
      var y0 = i * FL * RI, m = i % 2 ? function (x) { return SW - x; } : function (x) { return x; }, hi = ""; d = "M" + m(0) + "," + y0;
      for (j = 1; j <= FL; j++) { d += " V" + (y0 + j * RI) + " H" + m(j * TR); hi += "M" + m((j - 1) * TR) + "," + (y0 + j * RI + 2.5) + " H" + m(j * TR) + " "; }
      d += " H" + m(SW + LA + 16) + " V" + (y0 + FL * RI + 30) + " H" + m(SW - 40) + " L" + m(22) + "," + (y0 + 70) + " L" + m(0) + "," + (y0 + 70) + " Z"; hi += "M" + m(SW) + "," + (y0 + FL * RI + 2.5) + " H" + m(SW + LA + 16) + " ";
      var u = i * FL / N, col = STEP(u); S("path", { d: d, fill: "#0A1420", opacity: 0.32, transform: "translate(9,16)" }, F); S("path", { d: d, fill: paper(parent, i % 2 ? blend(col, "#1B2C3C", 0.13) : col) }, F); S("path", { d: hi, stroke: "#FFFDF2", "stroke-width": 5, "stroke-opacity": 0.6, fill: "none" }, F);
    }
    // the ground above: grass on both sides of the opening
    var top = S("g", null, g); [[X0, -LA - 6, 1], [SW + LA + 6, X1, -1]].forEach(function (q) { var d = "M" + q[0] + ",40 V-8"; for (x = q[0]; x < q[1]; x += 60) d += " L" + x + "," + f2(-12 - 7 * Math.sin(x / 90)); S("path", { d: d + " L" + q[1] + ",-10 V26 Q" + (q[1] - 60 * q[2]) + ",44 " + (q[2] > 0 ? q[1] - 200 : q[1]) + ",38 Z", fill: paper(parent, "#8FA067") }, top); });
    S("path", { d: "M" + (-LA - 30) + ",0 H4 V34 H" + (-LA - 30) + " Z", fill: paper(parent, STEP(0)) }, g); S("path", { d: "M" + (-LA - 30) + ",2.5 H4", stroke: "#FFFDF2", "stroke-width": 5, "stroke-opacity": 0.6, fill: "none" }, g);
    var api = { g: g, top: top, rooms: rooms, N: N, D: D, W: SW, pos: stepPos, at: function (wx, wy, k, sx, sy) { g.setAttribute("transform", "translate(" + f2(sx == null ? 960 : sx) + "," + f2(sy == null ? 540 : sy) + ") scale(" + (Math.round(k * 1e5) / 1e5) + ") translate(" + f2(-wx) + "," + f2(-wy) + ")"); return api; },
      // a lit room in the rock beside the stairs, its floor at the height of a step; side -1 left, 1 right. in: a group with its origin in the middle of the floor
      room: function (step, side, w, h, col, o2) { o2 = o2 || {}; var x = side < 0 ? -LA - 30 - w / 2 - (o2.dx || 0) : SW + LA + 30 + w / 2 + (o2.dx || 0), y = step * RI, q = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ")" }, rooms), a = side < 0 ? w / 2 + 60 : -w / 2 - 60;
        S("path", { d: rr(-w / 2 - 16, -h - 16, w + 32, h + 34, 26), fill: paper(parent, blend(ROCK(step / N), "#0E1A28", 0.35)) }, q); S("path", { d: rr(-w / 2, -h, w, h, 14), fill: paper(parent, col || "#EFD9A2") }, q); S("path", { d: "M" + (side < 0 ? w / 2 - 14 : -w / 2 + 14) + ",0 H" + a + " V" + -h * 0.72 + " H" + (side < 0 ? w / 2 - 14 : -w / 2 + 14) + " Z", fill: paper(parent, col || "#EFD9A2") }, q); S("path", { d: "M" + -w / 2 + ",-10 H" + w / 2 + " V6 H" + -w / 2 + " Z", fill: "#3A2E22", opacity: 0.35 }, q);
        return { g: q, in: S("g", null, q), x: x, y: y, w: w, h: h }; } };
    return api;
  }
  function kid(parent, h) {
    var g = S("g", null, parent), k = h / 626, gl = V4.glow(g, "warm", h * 0.95), P = { a: [V4.pic(g, "walk-a", { h: 614 * k, ax: 0.45, ay: 0.992 }), 168 * k, -384 * k], b: [V4.pic(g, "walk-b", { h: 626 * k, ax: 0.285, ay: 0.985 }), 148 * k, -373 * k], look: [V4.pic(g, "child-look", { h: 605 * k, ax: 0.25, ay: 0.985 }), 190 * k, -302 * k] };
    var api = { g: g, h: h, at: function (x, y, q) { q = q || {}; xf(g, x, y, { s: q.s, sx: q.dir < 0 ? -1 : 1, o: q.o == null ? 1 : q.o }); var p = P[q.pose || "b"]; for (var n in P) op(P[n][0].g, P[n] === p ? 1 : 0); p[0].at(0, q.bob || 0); gl.at(p[1], p[2], (q.lamp == null ? 0.62 : q.lamp) + 0.05 * Math.sin((q.t || 0) * 9) + 0.03 * Math.sin((q.t || 0) * 23), 1); return api; },
      on: function (st, s, t, q) { q = q || {}; var p = st.pos(s), u = s - Math.floor(s), go = u > 0.02 && u < 0.98, nx = st.pos(Math.min(N, s + 0.05)), dir = go ? (nx[0] >= p[0] ? 1 : -1) : st.pos(Math.min(N, s + 1))[0] >= p[0] ? 1 : -1; return api.at(p[0] + (q.dx || 0), p[1], Object.assign({ dir: dir, pose: go && u > 0.1 && u < 0.7 ? "a" : "b", t: t, bob: go ? -5 * Math.sin(Math.PI * u) : 0 }, q)); } };
    return api;
  }

  // ------------------------------------------------------------------ plates with figures
  function counter(parent, o) {
    o = o || {}; var g = S("g", null, parent), w = o.w || 350, h = 212; S("path", { d: rr(-w / 2, -h / 2, w, h, 10), fill: paper(parent, "#F4EFE2"), filter: lift(parent) }, g); S("path", { d: rr(-w / 2 + 11, -h / 2 + 11, w - 22, h - 22, 5), fill: "none", stroke: "#C9BC9A", "stroke-width": 3 }, g);
    V4.txt(g, "STEPS LEFT", { y: -h / 2 + 53, size: 30, font: "mono", w: 600, fill: "#6A5F4A", ls: 0.14 }); var t = V4.txt(g, "", { y: h / 2 - 38, size: o.size || 128, fill: C.ink });
    return { g: g, t: t, at: function (x, y, q) { xf(g, x, y, q); return this; }, set: function (n) { t.set(typeof n === "number" ? String(Math.round(n)) : n); return this; } };
  }
  function panel(parent, o) {
    o = o || {}; var g = S("g", null, parent), z = o.size || 110, w = o.w || 380, h = z * 1.2 + (o.sub ? 62 : 20); S("path", { d: rr(-w / 2, -h / 2, w, h, 10), fill: paper(parent, o.fill || "#F4EFE2"), filter: lift(parent) }, g);
    var t = V4.txt(g, "", { y: -h / 2 + z * 0.98, size: z, fill: o.color || C.ink }), s = o.sub ? V4.txt(g, o.sub, { y: h / 2 - 24, size: o.ss || 30, font: "mono", w: 600, fill: o.subColor || "#6A5F4A", ls: 0.12 }) : null;
    return { g: g, w: w, h: h, t: t, sub: s, at: function (x, y, q) { xf(g, x, y, q); return this; }, set: function (v, u) { t.set(v); if (u != null && s) s.set(u); return this; } };
  }

  // ------------------------------------------------------------------ the tricks
  var TRICK = {
    1: ["TRICK 1", "Let it dry", "#2E7FA6", function () { return [{ d: "M0,-44 C18,-16 34,4 34,20 A34,34 0 0 1 -34,20 C-34,4 -18,-16 0,-44 Z", fill: "#BFE0EE", flat: true }, { d: "M-18,20 A18,18 0 0 0 -2,38", stroke: "#FFFFFF", sw: 6, flat: true }]; }],
    2: ["TRICK 2", "Squeeze and let go", "#B9603A", function () { return [{ d: "M-9,-46 H9 M0,-46 V-14", stroke: "#F4EFE2", sw: 8, flat: true }, { d: "M-26,-50 H26 V-40 H-26 Z", fill: "#F4EFE2", flat: true }, { d: "M-14,-16 H14 V32 H-14 Z", fill: "#F0D9B4", flat: true }, { d: "M-34,32 H34 V42 H-34 Z", fill: "#F4EFE2", flat: true }, { d: "M14,22 C40,22 34,0 48,-4", stroke: "#F4EFE2", sw: 6, flat: true }]; }],
    3: ["TRICK 3", "Push back with light", "#C08A1E", function () { return [{ d: "M-50,0 H-16 M50,0 H16", stroke: "#FFF3C9", sw: 11, flat: true }, { d: "M-28,-14 L-12,0 L-28,14 Z M28,-14 L12,0 L28,14 Z", fill: "#FFF3C9", flat: true }, { circle: [0, 0, 10], fill: "#2A73C2", flat: true, solid: true }]; }],
    4: ["TRICK 4", "Fall with it", "#5A5796", function () { return [{ d: "M-24,-8 H24 V38 H-24 Z", fill: "#EDE7F2", flat: true }, { circle: [0, 15, 10], fill: "#2A73C2", flat: true, solid: true }, { d: "M-16,-20 V-46 M0,-20 V-52 M16,-20 V-46", stroke: "#EDE7F2", sw: 6, flat: true }]; }],
    x: ["THE HELPER", "Heat exchanger", "#3F7F76", function () { return [{ d: "M-42,-14 H22", stroke: "#F2B9A6", sw: 11, flat: true }, { d: "M20,-32 L44,-14 L20,4 Z", fill: "#F2B9A6", flat: true }, { d: "M42,18 H-22", stroke: "#BFE0F4", sw: 11, flat: true }, { d: "M-20,0 L-44,18 L-20,36 Z", fill: "#BFE0F4", flat: true }]; }]
  };
  function badge(parent, k, o) {
    o = o || {}; var q = TRICK[k], g = S("g", null, parent), w = Math.max(430, V4.textW(q[1], 50) + 190), h = 132, st = V4.stageOf(parent);
    var side = function (col, ink, sub, on) { var p = S("g", null, g); S("path", { d: rr(-w / 2, -h / 2, w, h, 14), fill: paper(parent, on ? "#FBF6E8" : "#C9CCC9"), filter: lift(parent) }, p); S("circle", { cx: -w / 2 + 70, cy: 0, r: 51, fill: paper(parent, col) }, p); var ic = S("g", { transform: "translate(" + (-w / 2 + 70) + ",0) scale(0.76)" }, p); SIG.draw(st, ic, q[3]()); if (!on) ic.setAttribute("opacity", 0.55); V4.txt(p, q[0], { x: -w / 2 + 142, y: -17, size: 27, font: "mono", w: 600, a: "start", fill: sub, ls: 0.12 }); V4.txt(p, q[1], { x: -w / 2 + 140, y: 36, size: 50, a: "start", fill: ink }); return p; };
    var off = side("#8E9698", "#6E7476", "#7E8486", false), on = side(q[2], C.ink, q[2], true);
    return { g: g, w: w, h: h, at: function (x, y, a) { a = a || {}; xf(g, x, y, a); var l = a.lit == null ? 1 : a.lit; op(on, l); op(off, l < 0.99 ? 1 : 0); return this; } };
  }

  // ------------------------------------------------------------------ thermometer
  // h high, its foot (the bulb) at 0, 0; marks: [[degrees, "label"], ...]
  function therm(parent, h, o) {
    o = Object.assign({ lo: -460, hi: 80, marks: [], w: 40, size: 34 }, o || {}); var g = S("g", null, parent), w = o.w, R = w * 0.95, top = -h, bot = -R * 1.25, y = function (F) { return mix(bot, top + w * 0.8, clamp((F - o.lo) / (o.hi - o.lo), 0, 1)); };
    S("path", { d: "M" + -w * 0.62 + "," + -R * 0.7 + " V" + (top + w * 0.6) + " A" + w * 0.62 + "," + w * 0.62 + " 0 0 1 " + w * 0.62 + "," + (top + w * 0.6) + " V" + -R * 0.7 + " A" + R * 1.22 + "," + R * 1.22 + " 0 1 1 " + -w * 0.62 + "," + -R * 0.7 + " Z", fill: paper(parent, "#FBF6E8"), filter: lift(parent) }, g);
    var tube = S("path", { d: "M0," + (top + w * 0.7) + " V0", stroke: "#DCD3BC", "stroke-width": w * 0.5, "stroke-linecap": "round", fill: "none" }, g), fl = S("path", { "stroke-width": w * 0.5, "stroke-linecap": "butt", fill: "none" }, g), bulb = S("circle", { r: R * 0.86 }, g), tk = "";
    for (var F = Math.ceil(o.lo / 20) * 20; F <= o.hi; F += 20) tk += "M" + w * 0.75 + "," + f2(y(F)) + " h" + (F % 100 ? w * 0.26 : w * 0.5) + " "; S("path", { d: tk, stroke: o.ink || "#5C523E", "stroke-width": 3, fill: "none" }, g);
    var mk = o.marks.map(function (m) { var e = V4.txt(g, m[1], { x: w * 1.5, y: y(m[0]) + o.size * 0.34, size: o.size, a: "start", fill: o.ink || C.ink }); return e; });
    return { g: g, y: y, h: h, marks: mk, at: function (x, yy, q) { xf(g, x, yy, q); return this; }, set: function (F, u) { var c = heat(u == null ? clamp((F - o.lo) / (o.hi - o.lo), 0, 1) : u); fl.setAttribute("d", "M0,0 V" + f2(y(F))); fl.setAttribute("stroke", c); bulb.setAttribute("fill", c); return this; } };
  }

  // ------------------------------------------------------------------ ice
  function ice(parent, w, h, o) {
    o = o || {}; var g = S("g", null, parent), r = Kit.rng((o.seed || "ice") + "-" + w), j = o.rough ? 0.1 : 0.018, p = [[-0.5, 0], [-0.5, -0.55], [-0.42, -1], [0.1, -1], [0.5, -0.96], [0.5, -0.3], [0.46, 0]].map(function (q) { return [q[0] * w + (r() - 0.5) * 2 * j * w * (q[1] === 0 ? 0.4 : 1), q[1] * h + (q[1] === 0 ? 0 : (r() - 0.5) * 2 * j * h)]; });
    if (!o.rough) p = [[-w / 2, 0], [-w / 2, -h * 0.94], [-w * 0.46, -h], [w * 0.47, -h], [w / 2, -h * 0.95], [w / 2, 0]]; var P = function (a) { return "M" + a.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L") + " Z"; }, n = p.length;
    S("path", { d: P(p), fill: paper(parent, o.color || "#BFDCE7"), filter: o.flat ? null : lift(parent) }, g); var tl = p[o.rough ? 2 : 2], tr = p[n - 3];
    S("path", { d: P([[p[1][0], p[1][1]], tl, [mix(tl[0], tr[0], 0.62), mix(tl[1], tr[1], 0.62)], [-w * 0.05, -h * 0.62], [-w * 0.3, -h * 0.42]]), fill: "#EDF7FA", opacity: 0.85 }, g); S("path", { d: P([p[n - 1], p[n - 2], [w * 0.22, -h * 0.34], [w * 0.05, 0]]), fill: "#9FC6D6", opacity: 0.55 }, g);
    S("path", { d: "M" + f2(-w * 0.3) + "," + f2(-h * 0.42) + " L" + f2(-w * 0.05) + "," + f2(-h * 0.62) + " L" + f2(w * 0.22) + "," + f2(-h * 0.34) + " M" + f2(-w * 0.05) + "," + f2(-h * 0.62) + " L" + f2(w * 0.05) + "," + f2(-h * 0.86) + " M" + f2(-w * 0.4) + "," + f2(-h * 0.16) + " l" + f2(w * 0.14) + "," + f2(-h * 0.07), stroke: "#FFFFFF", "stroke-width": f2(Math.max(1.6, Math.min(w, h) * 0.018)), "stroke-linecap": "round", fill: "none", opacity: 0.9 }, g);
    S("path", { d: P(p), fill: "none", stroke: "#F8FDFE", "stroke-width": f2(Math.max(1.6, Math.min(w, h) * 0.02)), "stroke-linejoin": "round", opacity: 0.9 }, g);
    return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a heap of blocks, its foot at 0, 0. o: { w, h (of one block), cols, rows, rough, seed, flat }; paint(level 0..1): the upper rows shrink away first
  function pile(parent, o) {
    var g = S("g", null, parent), r = Kit.rng(o.seed || "pile"), B = [], i, j; o = Object.assign({ w: 130, h: 84, cols: 8, rows: 4, taper: 0 }, o);
    for (j = 0; j < o.rows; j++) { var n = o.cols - (o.taper ? Math.round(j * o.taper) : 0); for (i = 0; i < n; i++) { var x = (i - (n - 1) / 2) * o.w * (o.rough ? 0.93 : 1) + (o.rough ? (r() - 0.5) * o.w * 0.18 : 0), b = ice(g, o.w * (o.rough ? 0.98 + 0.12 * r() : 1), o.h * (o.rough ? 1.02 + 0.16 * r() : 1), { rough: o.rough, seed: "b" + i + "-" + j + (o.seed || ""), flat: o.flat !== false }); B.push([b, x, -j * o.h * (o.rough ? 0.9 : 1), o.rough ? (r() - 0.5) * 9 : 0, j, r()]); } }
    return { g: g, B: B, H: o.rows * o.h, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (lv) { lv = lv == null ? 1 : lv; B.forEach(function (b) { var u = clamp(lv * (o.rows + 0.6) - b[4] - 0.6 * b[5], 0, 1); b[0].at(b[1], b[2], { sx: 0.55 + 0.45 * u, sy: Math.max(0.02, u), r: b[3] * u, o: u > 0.03 ? 1 : 0 }); }); return this; } };
  }
  // drops that fall one after another from points: .paint(t, a, [[x, y, fall], ...])
  function drops(parent, n, o) { o = o || {}; var a = []; for (var i = 0; i < n; i++) a.push(S("path", { d: "M0,-9 C4,-3 6,0 6,4 A6,6 0 0 1 -6,4 C-6,0 -4,-3 0,-9 Z", fill: o.color || "#8FC4DA" }, parent)); return { paint: function (t, al, pts) { a.forEach(function (e, i) { var p = pts[i % pts.length], u = ((t * (o.speed || 0.7) + i * 0.377) % 1 + 1) % 1; xf(e, p[0], p[1] + p[2] * u * u, { s: (o.s || 1) * Math.min(1, u * 6), o: al * (u < 0.96 ? 1 : 0) }); }); } }; }
  function puddle(parent, col) { var p = S("ellipse", { fill: col || "#A9D2E2", stroke: "#E9F6FA", "stroke-width": 3 }, parent); return { at: function (x, y, rx, ry) { p.setAttribute("cx", f2(x)); p.setAttribute("cy", f2(y)); p.setAttribute("rx", f2(Math.max(0.1, rx))); p.setAttribute("ry", f2(Math.max(0.1, ry == null ? rx * 0.12 : ry))); op(p, rx > 1 ? 1 : 0); return this; } }; }

  // ------------------------------------------------------------------ warmth, pipes, light
  function warm(parent, o) {
    o = o || {}; var n = o.n || 5, g = S("g", null, parent), ps = []; for (var i = 0; i < n; i++) ps.push(S("path", { fill: "none", stroke: o.color || RED, "stroke-width": o.w || 9, "stroke-linecap": "round", "stroke-linejoin": "round" }, g));
    return { g: g, paint: function (t, x0, y0, x1, y1, a, sp) { op(g, a == null ? 1 : a); if (a != null && a <= 0.004) return; var D = Math.hypot(x1 - x0, y1 - y0), cx = (x1 - x0) / D, cy = (y1 - y0) / D, L = o.len || 84, A = o.amp || 11; ps.forEach(function (p, i) { var u = ((t * (sp || o.speed || 0.45) + i / n) % 1 + 1) % 1, s0 = u * (D + L) - L, d = "", q, off = ((i * 0.618) % 1 - 0.5) * (o.wide || 0); for (var k = 0; k <= 14; k++) { q = s0 + L * k / 14; if (q < 0 || q > D) continue; var w = A * Math.sin(q / L * 9.4) + off; d += (d ? " L" : "M") + f2(x0 + cx * q - cy * w) + "," + f2(y0 + cy * q + cx * w); } p.setAttribute("d", d || "M-99,-99"); p.setAttribute("opacity", f2(Math.min(1, u * 5) * Math.min(1, (1 - u) * 5))); }); } };
  }
  // a pipe along points. o: { w, parts: [[from 0..1, to 0..1, colour], ...], r (corner) }. paint(way, a): what runs in it has moved `way` px
  function pipe(parent, pts, o) {
    o = o || {}; var w = o.w || 34, P = V4.path(round(pts, o.r || w)), g = S("g", null, parent), at = { fill: "none", "stroke-linecap": o.cap || "round", "stroke-linejoin": "round" }, base = [
    S("path", Object.assign({ d: P.d, stroke: "#22303A", "stroke-opacity": 0.22, "stroke-width": w, transform: "translate(4,8)" }, at), g), S("path", Object.assign({ d: P.d, stroke: o.rim || "#7F8C93", "stroke-width": w }, at), g), S("path", Object.assign({ d: P.d, stroke: o.rim2 || "#B4BFC4", "stroke-width": w * 0.86 }, at), g)];
    var cols = (o.parts || [[0, 1, "#9CC7E8"]]).map(function (q) { return [S("path", Object.assign({ stroke: q[2], "stroke-width": w * 0.62 }, at, { "stroke-linecap": "butt" }), g), q]; }); cols.forEach(function (c) { c[0].setAttribute("d", P.part(c[1][0] * P.L, c[1][1] * P.L) || "M0,0"); });
    var fl = V4.flow(g, P, { color: o.flow || "#FFFFFF", r: w * 0.13, gap: w * 1.05, halo: 0 });
    return { g: g, P: P, cols: cols, tint: function (i, c) { cols[i][0].setAttribute("stroke", c); }, draw: function (u) { var d = u >= 1 ? P.d : P.part(0, u * P.L) || "M-99,-99"; base.forEach(function (b) { b.setAttribute("d", d); }); this.fill(0, u); return this; }, fill: function (a, b) { cols.forEach(function (c) { var x0 = Math.max(a, c[1][0]), x1 = Math.min(b, c[1][1]); c[0].setAttribute("d", x1 > x0 ? P.part(x0 * P.L, x1 * P.L) || "M0,0" : "M0,0"); }); }, paint: function (way, a, b, al) { fl.paint(way, (a || 0) * P.L, (b == null ? 1 : b) * P.L, al == null ? 0.9 : al); } };
  }
  function round(pts, r) { // corners of a polyline turned into short curves
    var o = [pts[0]]; for (var i = 1; i < pts.length - 1; i++) { var a = pts[i - 1], b = pts[i], c = pts[i + 1], la = Math.hypot(a[0] - b[0], a[1] - b[1]), lc = Math.hypot(c[0] - b[0], c[1] - b[1]), q = Math.min(r, la / 2, lc / 2), p0 = [b[0] + (a[0] - b[0]) * q / la, b[1] + (a[1] - b[1]) * q / la], p1 = [b[0] + (c[0] - b[0]) * q / lc, b[1] + (c[1] - b[1]) * q / lc]; for (var k = 0; k <= 8; k++) { var u = k / 8; o.push([(1 - u) * (1 - u) * p0[0] + 2 * u * (1 - u) * b[0] + u * u * p1[0], (1 - u) * (1 - u) * p0[1] + 2 * u * (1 - u) * b[1] + u * u * p1[1]]); } } o.push(pts[pts.length - 1]); return o;
  }
  // laser light from one point towards another; a 0..1, u: how far it has come
  function beam(parent, w, o) {
    o = o || {}; var g = S("g", null, parent), c = o.color || "#F6C84F", ls = [[3.4, c, 0.16], [2, c, 0.34], [1, "#FFE7A3", 0.95], [0.4, "#FFFBEA", 1]].map(function (q) { return S("path", { fill: "none", stroke: q[1], "stroke-width": f2(w * q[0]), "stroke-opacity": q[2], "stroke-linecap": "round" }, g); }), ds = S("path", { fill: "none", stroke: "#FFFFFF", "stroke-width": f2(w * 0.62), "stroke-dasharray": f2(w * 1.1) + " " + f2(w * 4.4), "stroke-linecap": "round", opacity: 0.8 }, g);
    return { g: g, paint: function (t, x0, y0, x1, y1, a, u) { op(g, a); if (a <= 0.004) return; u = u == null ? 1 : u; var d = "M" + f2(x0) + "," + f2(y0) + " L" + f2(mix(x0, x1, u)) + "," + f2(mix(y0, y1, u)); ls.forEach(function (p) { p.setAttribute("d", d); }); ds.setAttribute("d", d); ds.setAttribute("stroke-dashoffset", f2(-t * w * 22)); } };
  }
  function bowl(parent, w, h) { var g = S("g", null, parent), d = "M" + -w / 2 + "," + -h + " C" + -w * 0.34 + "," + h * 0.33 + " " + w * 0.34 + "," + h * 0.33 + " " + w / 2 + "," + -h; S("path", { d: d + " Z", fill: "#F6C84F", opacity: 0.13 }, g); S("path", { d: d, fill: "none", stroke: "#F6C84F", "stroke-width": 26, "stroke-opacity": 0.2, "stroke-linecap": "round" }, g); S("path", { d: d, fill: "none", stroke: "#FFE7A3", "stroke-width": 9, "stroke-linecap": "round" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
  function chamber(parent, w, h, o) {
    o = o || {}; var g = S("g", null, parent); S("path", { d: rr(-w / 2, -h / 2, w, h, 20), fill: o.fill || "#BFDDEA", "fill-opacity": o.fo == null ? 0.13 : o.fo, stroke: "#D6E9F0", "stroke-width": 7 }, g); S("path", { d: "M" + (-w / 2 + 26) + "," + (h / 2 - 60) + " V" + (-h / 2 + 50) + " Q" + (-w / 2 + 28) + "," + (-h / 2 + 27) + " " + (-w / 2 + 54) + "," + (-h / 2 + 26) + " H" + (-w / 2 + w * 0.34), stroke: "#FFFFFF", "stroke-width": 6, "stroke-opacity": 0.55, fill: "none", "stroke-linecap": "round" }, g);
    if (o.caps !== false) [-1, 1].forEach(function (s) { S("path", { d: rr(-w * 0.36, s * h / 2 - 15, w * 0.72, 30, 9), fill: paper(parent, "#8D9AA3"), filter: lift(parent) }, g); }); return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  // ------------------------------------------------------------------ bottles, the tin bucket, mist
  function jar(parent, w, h, color, o) {
    o = o || {}; var g = S("g", null, parent), nk = w * 0.3, sh = h * 0.24, d = "M" + -w / 2 + "," + -w * 0.1 + " Q" + -w / 2 + ",0 " + -w * 0.4 + ",0 H" + w * 0.4 + " Q" + w / 2 + ",0 " + w / 2 + "," + -w * 0.1 + " V" + -(h - sh) + " C" + w / 2 + "," + -(h - sh * 0.45) + " " + nk / 2 + "," + -(h - sh * 0.5) + " " + nk / 2 + "," + -h * 0.92 + " V" + -h + " H" + -nk / 2 + " V" + -h * 0.92 + " C" + -nk / 2 + "," + -(h - sh * 0.5) + " " + -w / 2 + "," + -(h - sh * 0.45) + " " + -w / 2 + "," + -(h - sh) + " Z";
    S("path", { d: d, fill: "#E3EEF0", "fill-opacity": 0.5, filter: lift(parent) }, g); var A = dots(g, o.n || 22, o.r || w * 0.058), r = Kit.rng("jar" + (o.seed || color)), P = []; for (var i = 0; i < A.el.length; i++) P.push([r(), r(), r() * 6.28, r() * 6.28, 0.7 + r()]);
    S("path", { d: d, fill: "none", stroke: "#F6FBFC", "stroke-width": f2(w * 0.035), "stroke-linejoin": "round" }, g); S("path", { d: "M" + -w * 0.36 + "," + -h * 0.14 + " V" + -h * 0.62, stroke: "#FFFFFF", "stroke-width": f2(w * 0.05), "stroke-linecap": "round", opacity: 0.8 }, g); var cork = S("path", { d: rr(-nk * 0.62, -h * 1.075, nk * 1.24, h * 0.1, 5), fill: paper(parent, "#B98A52") }, g);
    if (o.label) { var lw = Math.max(w * 0.86, V4.textW(o.label, o.ls || w * 0.17) + 22), lh = (o.ls || w * 0.17) * 1.5; S("path", { d: rr(-lw / 2, -h * 0.36 - lh / 2, lw, lh, 5), fill: paper(parent, "#FBF6E8"), filter: lift(parent) }, g); V4.txt(g, o.label, { y: -h * 0.36 + (o.ls || w * 0.17) * 0.34, size: o.ls || w * 0.17, fill: C.ink }); }
    return { g: g, w: w, h: h, cork: cork, at: function (x, y, q) { xf(g, x, y, q); return this; }, fill: function (u, t) { op(cork, u >= 0.999 || o.shut ? 1 : 0); for (var i = 0; i < P.length; i++) { var p = P[i], on = (i + 0.5) / P.length < u; A.put(i, (p[0] - 0.5) * w * 0.74 + w * 0.05 * Math.sin((t || 0) * p[4] * 1.6 + p[2]), -h * (0.07 + 0.6 * p[1]) + w * 0.05 * Math.sin((t || 0) * p[4] * 1.3 + p[3]), color, null, on ? 1 : 0); } return this; } };
  }
  // the tin bucket, w wide at its rim, its foot at 0, 0; level 0..1; open: 0..1 its front is cut away
  function bucket(parent, w, o) {
    o = o || {}; var g = S("g", null, parent), h = w * 0.86, b = w * 0.36, e = w * 0.085, hd = S("path", { d: "M" + -w * 0.47 + "," + (-h + 6) + " C" + -w * 0.42 + "," + -h * 1.62 + " " + w * 0.42 + "," + -h * 1.62 + " " + w * 0.47 + "," + (-h + 6), stroke: "#7E8A90", "stroke-width": f2(w * 0.022), fill: "none", "stroke-linecap": "round" }, g);
    S("ellipse", { cx: 0, cy: -h, rx: w / 2, ry: e, fill: "#5D6970" }, g); var lq = S("ellipse", { fill: o.liquid || "#BFE1F3", stroke: "#F2FAFD", "stroke-width": f2(w * 0.01) }, g), d = "M" + -w / 2 + "," + -h + " A" + w / 2 + "," + e + " 0 0 0 " + w / 2 + "," + -h + " L" + b + "," + -e * 0.6 + " A" + b + "," + e * 0.72 + " 0 0 1 " + -b + "," + -e * 0.6 + " Z";
    var body = S("g", null, g); S("path", { d: d, fill: paper(parent, "#A9B4B9"), filter: lift(parent) }, body); S("path", { d: "M" + -w / 2 + "," + -h + " A" + w / 2 + "," + e + " 0 0 0 " + -w * 0.16 + "," + (-h + e * 0.95) + " L" + -b * 0.34 + "," + (e * 0.08) + " A" + b + "," + e * 0.72 + " 0 0 1 " + -b + "," + -e * 0.6 + " Z", fill: "#C6CFD2", opacity: 0.8 }, body);
    [0.3, 0.72].forEach(function (u) { var x = mix(w / 2, b, u), y = mix(-h, -e * 0.6, u); S("path", { d: "M" + f2(-x) + "," + f2(y) + " A" + f2(x) + "," + f2(e * 0.9) + " 0 0 0 " + f2(x) + "," + f2(y), stroke: "#7E8A90", "stroke-width": f2(w * 0.014), fill: "none" }, body); });
    var win = S("g", null, g), id = "cd-b" + V4.stageOf(parent).ctx.id + "-" + (bucket.n = (bucket.n || 0) + 1), cp = S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs); S("path", { d: "M" + -w * 0.4 + "," + -h * 0.86 + " H" + w * 0.4 + " L" + b * 0.84 + "," + -h * 0.12 + " H" + -b * 0.84 + " Z" }, cp);
    var wi = S("g", { "clip-path": "url(#" + id + ")" }, win); S("rect", { x: -w / 2, y: -h, width: w, height: h, fill: "#3C4A53" }, wi); var lq2 = S("rect", { x: -w / 2, width: w, height: h, fill: o.liquid || "#BFE1F3" }, wi), inn = S("g", null, wi); S("path", { d: "M" + -w * 0.4 + "," + -h * 0.86 + " H" + w * 0.4 + " L" + b * 0.84 + "," + -h * 0.12 + " H" + -b * 0.84 + " Z", fill: "none", stroke: "#F4EFE2", "stroke-width": f2(w * 0.022), "stroke-linejoin": "round" }, win);
    S("path", { d: "M" + -w / 2 + "," + -h + " A" + w / 2 + "," + e + " 0 0 0 " + w / 2 + "," + -h, stroke: "#E3E8E9", "stroke-width": f2(w * 0.026), fill: "none", "stroke-linecap": "round" }, g);
    return { g: g, w: w, h: h, in: inn, at: function (x, y, q) { xf(g, x, y, q); return this; }, y: function (lv) { return mix(-h * 0.14, -h * 0.84, lv); }, paint: function (t, lv, open) { var y = mix(-h * 0.62, -h * 0.99, lv), rx = w * 0.5 * mix(0.8, 0.965, lv); lq.setAttribute("cx", 0); lq.setAttribute("cy", f2(y)); lq.setAttribute("rx", f2(rx)); lq.setAttribute("ry", f2(e * 0.86)); op(lq, lv > 0.02 ? 1 : 0); op(win, open || 0); lq2.setAttribute("y", f2(mix(-h * 0.12, -h * 0.84, lv) + 3 * Math.sin((t || 0) * 1.7))); return this; } };
  }
  function mist(parent, o) { return FX.smoke(parent, Object.assign({ n: 14, colors: ["#FFFFFF", "#E3EEF2"], rise: 120, drift: 160, r0: 14, r1: 80, speed: 0.2, wide: 120, seed: "mist" }, o || {})); }

  // ------------------------------------------------------------------ the five chapters: icons (kit pieces, box -56..56)
  var ICON = {
    ice: function () { return [{ d: "M-44,44 L-46,-22 L-30,-44 L38,-42 L46,-12 L44,44 Z", fill: "#9CCADB" }, { d: "M-46,-22 L-30,-44 L38,-42 L8,-10 L-24,-2 Z", fill: "#E8F5F9", flat: true }, { d: "M44,44 L46,-12 L22,8 L4,44 Z", fill: "#7DB3C9", flat: true }, { d: "M-24,-2 L8,-10 L22,8 M8,-10 L16,-32 M-34,26 L-20,18", stroke: "#FFFFFF", sw: 4, flat: true }]; },
    fridge: function () { return [{ d: "M-30,-54 H30 Q36,-54 36,-48 V46 H-36 V-48 Q-36,-54 -30,-54 Z", fill: "#F3ECD9" }, { d: "M-36,-14 H36", stroke: "#8B7F66", sw: 4, flat: true }, { d: "M-24,-42 V-24 M-24,-4 V22", stroke: "#6E7B82", sw: 6, flat: true }, { d: "M-28,46 V54 M28,46 V54", stroke: "#5C6A71", sw: 7, flat: true }]; },
    air: function () { return [{ d: "M-40,-18 C-36,-62 36,-62 40,-18", stroke: "#76848B", sw: 5, flat: true }, { d: "M-46,-20 L-32,50 H32 L46,-20 Z", fill: "#A5B1B6" }, { d: "M-40,10 H40", stroke: "#7F8C92", sw: 3, flat: true }, { ellipse: [0, -20, 46, 11], fill: "#5D6970", flat: true }, { ellipse: [0, -18, 39, 8], fill: "#9FD4F0", flat: true, solid: true }]; },
    light: function () { return [{ circle: [0, 0, 54], fill: "#1D3145" }, { d: "M-46,0 H46 M-23,-40 L23,40 M23,-40 L-23,40", stroke: "#F4C95D", sw: 7, flat: true }, { circle: [0, 0, 15], fill: "#F4EFE2", flat: true, solid: true }, { circle: [0, 0, 11], fill: "#2A73C2", flat: true, solid: true }]; },
    space: function () { return [{ d: "M-54,-46 H-38 V-6 H-54 Z M-54,6 H-38 V46 H-54 Z M38,-46 H54 V-6 H38 Z M38,6 H54 V46 H38 Z", fill: "#33619A" }, { d: "M-54,-26 H-38 M-54,26 H-38 M38,-26 H54 M38,26 H54", stroke: "#BBD3E8", sw: 2.5, flat: true }, { d: "M-46,-7 H46 V7 H-46 Z", fill: "#E4E1D6" }, { d: "M-9,-12 H9 V42 H-9 Z", fill: "#F1EDE0" }, { circle: [0, 0, 13], fill: "#D9B25C" }]; }
  };
  V4.icons = ICON; V4.reasons = [{ icon: ICON.ice, label: "The ice" }, { icon: ICON.fridge, label: "The fridge" }, { icon: ICON.air, label: "The air" }, { icon: ICON.light, label: "The light" }, { icon: ICON.space, label: "Space" }];

  // ------------------------------------------------------------------ scenes of this film
  // The squares, top right: hidden until the chapters are named (part c0), then the square of the running chapter is lit; in c6 all five are.
  function open(id, o) {
    var c = +String(window.EPP || "c1").slice(1), q = Object.assign({ date: "", active: c === 0 ? -1 : c === 6 ? "all" : c - 1 }, o || {}), sc = GPS.open(id, q), b = sc.st.reasons;
    if (c === 0 && !q.squares) b.el.style.display = "none"; else if (q.active >= 0) b.items[q.active].label.style.opacity = 0; return sc;
  }
  // The five squares land one by one on their words (scene seconds), each with its name; the last name goes at `end`
  function squares(sc, at, end) { var b = sc.st.reasons, tl = sc.tl; b.items.forEach(function (it, i) { gsap.set(it.el, { opacity: 0 }); tl.fromTo(it.el, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.34, ease: "back.out(1.7)", immediateRender: true }, at[i] - 0.06); Kit.setReason(tl, at[i], i, sc.st); }); b.set(tl, end, null); }

  // ------------------------------------------------------------------ small things of the fridge chapter
  function flake(parent, r, o) { // a snowflake
    o = o || {}; var g = S("g", null, parent), d = ""; for (var i = 0; i < 6; i++) { var a = i * 60 * D2, c = Math.cos(a), s = Math.sin(a), P = function (u, v) { return f2(r * (u * c - v * s)) + "," + f2(r * (u * s + v * c)); }; d += "M0,0 L" + P(1, 0) + " M" + P(0.52, 0) + " L" + P(0.76, 0.2) + " M" + P(0.52, 0) + " L" + P(0.76, -0.2) + " M" + P(0.26, 0) + " L" + P(0.42, 0.14) + " M" + P(0.26, 0) + " L" + P(0.42, -0.14) + " "; }
    S("path", { d: d, stroke: o.color || "#FFFFFF", "stroke-width": f2(o.w || r * 0.13), "stroke-linecap": "round", fill: "none" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  function table(parent, x0, x1, y, o) { // a table from the front, its top at y
    o = o || {}; var g = S("g", null, parent), c = o.color || "#A9713F", c2 = o.legs || "#7A5236"; [x0 + 60, x1 - 120].forEach(function (x) { S("rect", { x: x, y: y + 30, width: 60, height: 1300 - y, fill: paper(parent, c2) }, g); }); S("path", { d: rr(x0 + 30, y + 30, x1 - x0 - 60, 46, 4), fill: paper(parent, c2) }, g); S("path", { d: rr(x0, y, x1 - x0, 44, 8), fill: paper(parent, c), filter: lift(parent) }, g); return g;
  }
  // a small medicine bottle with a blue cap, h high, foot at 0, 0. spoil(0..1): what is in it turns grey
  function vial(parent, h, o) {
    o = o || {}; var g = S("g", null, parent), w = h * 0.46, st = V4.stageOf(parent), id = "cd-v" + st.ctx.id + "-" + (vial.n = (vial.n || 0) + 1), a = w / 2, n = w * 0.27, d = "M" + -a + "," + -h * 0.05 + " Q" + -a + ",0 " + (-a + h * 0.05) + ",0 H" + (a - h * 0.05) + " Q" + a + ",0 " + a + "," + -h * 0.05 + " V" + -h * 0.62 + " C" + a + "," + -h * 0.73 + " " + n + "," + -h * 0.72 + " " + n + "," + -h * 0.82 + " H" + -n + " C" + -n + "," + -h * 0.72 + " " + -a + "," + -h * 0.73 + " " + -a + "," + -h * 0.62 + " Z";
    S("path", { d: d }, S("clipPath", { id: id }, st.ctx.defs)); S("path", { d: d, fill: "#EDF6F7", filter: lift(parent) }, g); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), lq = S("rect", { x: -a, y: -h * 0.55, width: w, height: h * 0.55 }, c); S("path", { d: d, fill: "none", stroke: "#FFFFFF", "stroke-width": f2(h * 0.016), "stroke-linejoin": "round" }, g);
    S("path", { d: "M" + -a + "," + -h * 0.45 + " H" + a + " V" + -h * 0.14 + " H" + -a + " Z", fill: paper(parent, "#FBF6E8") }, g); flake(g, h * 0.095, { color: "#2E7FA6", w: h * 0.014 }).at(0, -h * 0.295); S("path", { d: "M" + -w * 0.36 + "," + -h * 0.6 + " V" + -h * 0.08, stroke: "#FFFFFF", "stroke-width": f2(h * 0.026), "stroke-linecap": "round", opacity: 0.6 }, g);
    S("path", { d: rr(-w * 0.32, -h * 0.9, w * 0.64, h * 0.09, 4), fill: paper(parent, "#A9B4B9") }, g); S("path", { d: rr(-w * 0.37, -h, w * 0.74, h * 0.12, 7), fill: paper(parent, o.cap || "#2E7FA6"), filter: lift(parent) }, g);
    return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, spoil: function (u) { lq.setAttribute("fill", blend("#86C4E8", "#8D887C", u || 0)); return this; } };
  }
  // the blue box that keeps it cold, w wide, foot at 0, 0; lid(degrees); .in: what goes into it
  function coldbox(parent, w) {
    var g = S("g", null, parent), h = w * 0.56, ld0 = S("g", null, g), inn = S("g", null, g), b = S("g", null, g); S("path", { d: rr(-w / 2, -h, w, h, w * 0.05), fill: paper(parent, "#2F7DB3"), filter: lift(parent) }, b); S("path", { d: rr(-w / 2 + w * 0.05, -h + w * 0.05, w * 0.9, h - w * 0.1, w * 0.03), fill: paper(parent, "#4A97C9") }, b); flake(b, h * 0.3, { w: h * 0.045 }).at(0, -h * 0.5);
    S("path", { d: rr(0, -w * 0.13, w * 1.06, w * 0.14, w * 0.03), fill: paper(parent, "#F1F4F2"), filter: lift(parent) }, ld0); S("path", { d: rr(w * 0.4, -w * 0.18, w * 0.26, w * 0.06, w * 0.02), fill: "#C9D3D6" }, ld0);
    var api = { g: g, in: inn, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, lid: function (a) { ld0.setAttribute("transform", "translate(" + f2(-w * 0.53) + "," + f2(-h) + ") rotate(" + f2(-a) + ")"); return this; } }; return api.lid(0);
  }
  var HEART = "M0,34 C-46,4 -40,-34 -18,-34 C-8,-34 -2,-28 0,-20 C2,-28 8,-34 18,-34 C40,-34 46,4 0,34 Z";
  function heart(parent, r, col) { var g = S("g", null, parent); S("path", { d: HEART, fill: paper(parent, col || "#C9452B"), filter: lift(parent), transform: "scale(" + f2(r / 34) + ")" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
  // a closed bottle in the blood bank: only the label with the heart is to be seen
  function blood(parent, h) {
    var g = S("g", null, parent), w = h * 0.5, a = w / 2; S("path", { d: "M" + -a + "," + -h * 0.05 + " Q" + -a + ",0 " + (-a + h * 0.05) + ",0 H" + (a - h * 0.05) + " Q" + a + ",0 " + a + "," + -h * 0.05 + " V" + -h * 0.6 + " C" + a + "," + -h * 0.74 + " " + w * 0.22 + "," + -h * 0.72 + " " + w * 0.22 + "," + -h * 0.86 + " H" + -w * 0.22 + " C" + -w * 0.22 + "," + -h * 0.72 + " " + -a + "," + -h * 0.74 + " " + -a + "," + -h * 0.6 + " Z", fill: paper(parent, "#A9443A"), stroke: "#F6FBFC", "stroke-width": f2(h * 0.02) }, g);
    S("path", { d: rr(-a * 0.88, -h * 0.56, a * 1.76, h * 0.4, 3), fill: "#FBF6E8" }, g); S("path", { d: HEART, fill: "#C9452B", transform: "translate(0," + f2(-h * 0.36) + ") scale(" + f2(h * 0.0044) + ")" }, g); S("path", { d: rr(-w * 0.27, -h, w * 0.54, h * 0.16, 3), fill: "#5D6970" }, g); return { g: g, h: h, w: w, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a line of hills that repeats: at(way) has moved it `way` px to the left
  function hills(parent, y, o) { o = Object.assign({ amp: 26, color: "#A9B587", seed: 0, to: 1300, W: 2400 }, o || {}); var g = S("g", null, parent), d = "M-2500," + o.to, k = 2 * Math.PI / o.W; for (var x = -2500; x <= 5000; x += 50) d += " L" + x + "," + f2(y + o.amp * (0.6 * Math.sin(3 * k * x + o.seed) + 0.4 * Math.sin(7 * k * x + o.seed * 2.3) + 0.2 * Math.sin(16 * k * x + o.seed * 0.7))); S("path", { d: d + " V" + o.to + " Z", fill: paper(parent, o.color) }, g); return { g: g, at: function (way) { g.setAttribute("transform", "translate(" + f2(-(((way % o.W) + o.W) % o.W)) + ",0)"); return this; } }; }
  // a pump in a pipe, cut open; its pipe runs through 0, 0. paint(u, turn): u 0..1: how far it has squeezed
  function pump(parent) {
    var g = S("g", null, parent), wl = V4.pic(g, "jp-wheel", { w: 150, ax: 0.5, ay: 0.5 }), rod = S("path", { stroke: "#5D6970", "stroke-width": 16, "stroke-linecap": "round" }, g); S("path", { d: rr(-92, -128, 184, 196, 16), fill: paper(parent, "#76848B"), filter: lift(parent) }, g); S("path", { d: rr(-70, -108, 140, 156, 8), fill: paper(parent, "#EDF3F3") }, g); var D = dots(g, 9, 9), pl = S("path", { d: rr(-70, -15, 140, 26, 5), fill: paper(parent, "#4B5A64") }, g), P = [[-44, 0.2], [0, 0.12], [44, 0.25], [-30, 0.52], [18, 0.48], [50, 0.62], [-46, 0.86], [-4, 0.82], [36, 0.92]];
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (u, turn, col) { var y = mix(-92, -8, u); pl.setAttribute("transform", "translate(0," + f2(y) + ")"); rod.setAttribute("d", "M0," + f2(y - 8) + " L" + f2(46 * Math.sin(turn)) + "," + f2(-196 - 46 * Math.cos(turn))); wl.at(0, -196, { r: turn * 180 / Math.PI }); P.forEach(function (p, i) { D.put(i, p[0] + 3 * Math.sin(turn * 2 + i), mix(y + 20, 40, p[1]), col || "#C97B5E"); }); return this; } };
  }

  // ------------------------------------------------------------------ small things of the air chapter
  var GAS = { n: "#7C9AB8", o: "#F0B23C", a: "#9A74C6" }; // nitrogen, oxygen, argon: the same colours everywhere
  // a line that draws itself: draw(0..1)
  function chalk(parent, d, o) {
    o = o || {}; var p = S("path", { d: d, fill: "none", stroke: o.color || "#F3F0E4", "stroke-width": o.w || 9, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1000, "stroke-dasharray": "1000 1300", "stroke-opacity": o.o || 0.92 }, parent);
    return { p: p, draw: function (u, a) { p.setAttribute("stroke-dashoffset", f2(1000 * (1 - clamp(u, 0, 1)))); op(p, u <= 0.001 ? 0 : a == null ? 1 : a); return this; } };
  }
  function board(parent, x, y, w, h) { // a blackboard in a wooden frame, its top left corner at x, y
    var g = S("g", null, parent); S("path", { d: rr(x - 26, y - 26, w + 52, h + 52, 12), fill: paper(parent, "#8A5E3B"), filter: lift(parent) }, g); S("path", { d: rr(x, y, w, h, 5), fill: paper(parent, "#2F443F") }, g); S("path", { d: rr(x + w * 0.2, y + h + 18, w * 0.6, 22, 5), fill: paper(parent, "#A9713F"), filter: lift(parent) }, g); S("path", { d: "M" + (x + w * 0.27) + "," + (y + h + 12) + " h70 M" + (x + w * 0.27 + 96) + "," + (y + h + 12) + " h40", stroke: "#F3F0E4", "stroke-width": 11, "stroke-linecap": "round" }, g); return g;
  }
  // a price tag on a string, hanging from 0, 0
  function price(parent, s0, o) {
    o = o || {}; var g = S("g", null, parent), z = o.size || 130, w = o.w || z * 2.5, h = z * 1.45, y = z * 0.62; S("path", { d: "M0,0 Q" + z * 0.12 + "," + y * 0.6 + " 0," + (y + z * 0.2), stroke: "#8A6B3F", "stroke-width": f2(z * 0.05), fill: "none", "stroke-linecap": "round" }, g);
    S("path", { d: "M" + -w * 0.34 + "," + y + " H" + w * 0.34 + " L" + w / 2 + "," + (y + h * 0.26) + " V" + (y + h) + " H" + -w / 2 + " V" + (y + h * 0.26) + " Z", fill: paper(parent, "#FBF3DC"), filter: lift(parent) }, g); S("circle", { cx: 0, cy: y + z * 0.21, r: z * 0.075, fill: "#8A6B3F" }, g); var t = V4.txt(g, s0, { y: y + h * 0.83, size: z, fill: o.color || C.red });
    return { g: g, t: t, at: function (x, y1, q) { xf(g, x, y1, q); return this; }, set: function (v) { t.set(v); return this; } };
  }
  // a teacup from the side, w wide at its rim, foot at 0, 0. o: { dashed, fill }. at(x, y)
  function cup(parent, w, o) {
    o = o || {}; var g = S("g", null, parent), h = w * 0.62, a = w / 2, d = "M" + -a + "," + -h + " C" + -a * 0.96 + "," + -h * 0.3 + " " + -a * 0.62 + ",0 " + -a * 0.42 + ",0 H" + a * 0.42 + " C" + a * 0.62 + ",0 " + a * 0.96 + "," + -h * 0.3 + " " + a + "," + -h + " Z", hd = "M" + a * 0.95 + "," + -h * 0.82 + " C" + a * 1.62 + "," + -h * 1.0 + " " + a * 1.6 + "," + -h * 0.12 + " " + a * 0.76 + "," + -h * 0.24;
    if (o.dashed) { S("path", { d: d + " " + hd + " M" + -a * 1.05 + "," + h * 0.07 + " H" + a * 1.05, fill: "none", stroke: o.color || "#F4EFE2", "stroke-width": f2(w * 0.035), "stroke-dasharray": f2(w * 0.002) + " " + f2(w * 0.075), "stroke-linecap": "round", "stroke-linejoin": "round" }, g); return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
    S("path", { d: hd, fill: "none", stroke: paper(parent, o.fill || "#F4EFE2"), "stroke-width": f2(w * 0.075), "stroke-linecap": "round" }, g); var inn = S("g", null, g); S("path", { d: d, fill: paper(parent, o.fill || "#F4EFE2"), filter: lift(parent) }, g); S("path", { d: "M" + -a * 1.15 + ",0 H" + a * 1.15 + " Q" + a * 0.9 + "," + h * 0.16 + " " + a * 0.5 + "," + h * 0.16 + " H" + -a * 0.5 + " Q" + -a * 0.9 + "," + h * 0.16 + " " + -a * 1.15 + ",0 Z", fill: paper(parent, o.saucer || "#E2D9C3"), filter: lift(parent) }, g);
    return { g: g, w: w, h: h, in: inn, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a tall glass flask with double walls. level 0..1 of what is in it
  function flask(parent, w, h, col) {
    var g = S("g", null, parent), a = w / 2, st = V4.stageOf(parent), id = "cd-k" + st.ctx.id + "-" + (flask.n = (flask.n || 0) + 1), d = "M" + -a + "," + -h + " V" + -a + " A" + a + "," + a + " 0 0 0 " + a + "," + -a + " V" + -h, b = a * 0.72, e = "M" + -b + "," + -h + " V" + -a + " A" + b + "," + b + " 0 0 0 " + b + "," + -a + " V" + -h; S("path", { d: e + " Z" }, S("clipPath", { id: id }, st.ctx.defs));
    S("path", { d: d + " Z", fill: "#DCEBEF", "fill-opacity": 0.3 }, g); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), lq = S("rect", { x: -a, width: w, height: h, fill: col || "#A9DDF2", "fill-opacity": 0.45 }, c), ln = S("path", { d: "M" + -a + ",0 H" + a, stroke: "#FFFFFF", "stroke-width": 7 }, c); S("path", { d: d, fill: "none", stroke: "#F2FAFC", "stroke-width": 8, "stroke-linecap": "round" }, g); S("path", { d: e, fill: "none", stroke: "#CFE4EA", "stroke-width": 5, "stroke-linecap": "round" }, g); S("path", { d: "M" + -a * 0.42 + "," + -h * 0.88 + " V" + -h * 0.4, stroke: "#FFFFFF", "stroke-width": 8, "stroke-opacity": 0.6, "stroke-linecap": "round" }, g);
    return { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, level: function (u, line) { var y = mix(-a * 0.2, -h, u); lq.setAttribute("y", f2(y)); ln.setAttribute("transform", "translate(0," + f2(y) + ")"); op(lq, u > 0.005 ? 1 : 0); op(ln, line == null ? (u > 0.005 ? 1 : 0) : line); return y; } };
  }

  // ------------------------------------------------------------------ the light chapter
  // one atom as a big ball. at(x, y), heat(0 blue .. 1 red)
  function atom(parent, r) {
    var g = S("g", null, parent), c = S("circle", { r: r, stroke: "#F7F3E6", "stroke-width": f2(r * 0.08), filter: lift(parent) }, g); S("path", { d: "M" + f2(-r * 0.64) + "," + f2(-r * 0.16) + " A" + f2(r * 0.66) + "," + f2(r * 0.66) + " 0 0 1 " + f2(-r * 0.1) + "," + f2(-r * 0.65), fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.6, "stroke-width": f2(r * 0.11), "stroke-linecap": "round" }, g);
    return { g: g, r: r, at: function (x, y, q) { xf(g, x, y, q); return this; }, heat: function (u) { c.setAttribute("fill", heat(clamp(u, 0, 1))); return this; } };
  }
  function deep(parent) { SPACE.sheets(V4.stageOf(parent), parent, [["#1B2E44", 1500, 0.4], ["#20384F", 760, 1.8], ["#27455F", 420, 3], ["#2F5470", 180, 4.2]], { x0: -40, x1: 1960, top: -40 }); }

  // ------------------------------------------------------------------ the space chapter
  // a stopwatch: one red hand, ten seconds round the dial. set(seconds, text)
  function stopwatch(parent, R, o) {
    o = o || {}; var n = o.n || 10, g = S("g", null, parent), d = "", e = "", i, a; S("path", { d: rr(-R * 0.1, -R * 1.34, R * 0.2, R * 0.3, R * 0.04), fill: paper(parent, "#8D9AA3"), filter: lift(parent) }, g); S("path", { d: rr(-R * 0.19, -R * 1.44, R * 0.38, R * 0.15, R * 0.05), fill: paper(parent, "#59656C"), filter: lift(parent) }, g);
    S("circle", { r: f2(R * 1.12), fill: paper(parent, "#59656C"), filter: lift(parent) }, g); S("circle", { r: R, fill: paper(parent, "#F9F3E3") }, g); var sec = S("path", { fill: C.red, "fill-opacity": 0.17 }, g);
    for (i = 0; i < n * 5; i++) { a = i / (n * 5) * 6.28319; var r0 = R * (i % 5 ? 0.9 : 0.83), s = "M" + f2(r0 * Math.sin(a)) + "," + f2(-r0 * Math.cos(a)) + " L" + f2(R * 0.955 * Math.sin(a)) + "," + f2(-R * 0.955 * Math.cos(a)); if (i % 5) d += s; else e += s; }
    S("path", { d: d, stroke: C.ink, "stroke-width": f2(R * 0.013), "stroke-opacity": 0.7 }, g); S("path", { d: e, stroke: C.ink, "stroke-width": f2(R * 0.03) }, g); for (i = 0; i < n; i++) { a = i / n * 6.28319; V4.txt(g, String(i * (o.mul || 1)), { x: f2(R * 0.69 * Math.sin(a)), y: f2(-R * 0.69 * Math.cos(a) + R * 0.07), size: R * 0.2, fill: C.ink }); }
    var tx = V4.txt(g, "", { y: -R * 0.24, size: R * 0.27, fill: C.red }), h = S("path", { d: "M0," + f2(R * 0.2) + " V" + f2(-R * 0.84), stroke: C.red, "stroke-width": f2(R * 0.035), "stroke-linecap": "round" }, g); S("circle", { r: f2(R * 0.07), fill: C.red }, g);
    return { g: g, R: R, at: function (x, y, q) { xf(g, x, y, q); return this; }, set: function (v, str) { var b = v / n * 6.28319; h.setAttribute("transform", "rotate(" + f2(v / n * 360) + ")"); sec.setAttribute("d", v <= 0.01 ? "M0,0" : "M0,0 V" + f2(-R) + " A" + R + "," + R + " 0 " + (b > Math.PI ? 1 : 0) + " 1 " + f2(R * Math.sin(b)) + "," + f2(-R * Math.cos(b)) + " Z"); tx.set(str || ""); return this; } };
  }
  // the world that races past something that falls: wide bands and thin streaks, moved up by `way`; v 0..1: how fast it looks
  function rush(parent, o) {
    o = o || {}; var g = S("g", null, parent), H = 1680, bs = [], ls = [], r = Kit.rng(o.seed || "rush"), i, n = o.n == null ? 26 : o.n; for (i = 0; i < 4; i++) bs.push(S("rect", { x: -60, width: 2040, height: o.h || 170, fill: paper(parent, o.band || "#2C4A66"), opacity: o.bo == null ? 0.5 : o.bo }, g)); for (i = 0; i < n; i++) ls.push([S("path", { stroke: o.streak || "#CBE4F8", "stroke-width": o.sw || 5, "stroke-linecap": "round" }, g), 40 + 1840 * r(), r(), 0.8 + 0.5 * r()]);
    return { g: g, paint: function (way, v) { bs.forEach(function (b, i) { b.setAttribute("y", f2((((i * 420 - way) % H) + H) % H - 300)); }); ls.forEach(function (q) { var y = (((q[2] * 1500 - way * q[3] * 1.5) % 1500) + 1500) % 1500 - 200; q[0].setAttribute("d", "M" + f2(q[1]) + "," + f2(y) + " v" + f2(190 * clamp(v, 0, 1) + 1)); op(q[0], 0.5 * clamp(v * 1.5, 0, 1)); }); } };
  }
  // a fir tree h high, its foot at x, y; snow: a white top
  function fir(parent, x, y, h, o) {
    o = o || {}; var g = S("g", { transform: "translate(" + f2(x) + "," + f2(y) + ") scale(" + Math.round(h / 280 * 1000) / 1000 + ")" }, parent); S("path", { d: "M-14,0 H14 V-60 H-14 Z", fill: "#5A4636" }, g); [[-30, 110], [-100, 90], [-160, 66]].forEach(function (k) { S("path", { d: "M" + -k[1] + "," + k[0] + " L0," + (k[0] - 120) + " L" + k[1] + "," + k[0] + " Z", fill: paper(parent, o.color || "#3F6B62") }, g); if (o.snow !== false) S("path", { d: "M" + -k[1] * 0.36 + "," + (k[0] - 77) + " L0," + (k[0] - 120) + " L" + k[1] * 0.36 + "," + (k[0] - 77) + " Q0," + (k[0] - 58) + " " + -k[1] * 0.36 + "," + (k[0] - 77) + " Z", fill: "#F4FAFB" }, g); }); return g;
  }
  // space with stars; the edge of the Earth along the foot of the frame at height y. paint(t)
  function orbitSky(parent, y, o) {
    o = o || {}; var st = V4.stageOf(parent), G = S("g", null, parent); GPS.sky(G, "space"); var s1 = V4.stars(G, o.seed || "osk", 300, [0, 0, 1920, 1080]), s2 = SPACE.bigStars(G, (o.seed || "osk") + "b", 12, [60, 60, 1860, 620]), WD = S("g", null, G), R = o.r || 2300, cy = y + R; SPACE.limb(st, WD, { x: 960, y: cy, r: R, land: o.land || [[-24, -11], [-6, 6], [13, 27]] });
    return { g: G, world: WD, cy: cy, R: R, paint: function (t) { s1(t); s2(t); WD.setAttribute("transform", "rotate(" + f2(-(o.spin == null ? 0.8 : o.spin) * t) + " 960 " + cy + ")"); } };
  }

  // ------------------------------------------------------------------ places
  // a plain room: wall, skirting, floor. o: { wall, floor, y, line }
  function room(parent, o) { o = Object.assign({ wall: "#E9DDC0", floor: "#B98F62", y: 890, x0: -300, x1: 2220 }, o || {}); var g = S("g", null, parent), w = o.x1 - o.x0; S("rect", { x: o.x0, y: -300, width: w, height: o.y + 300, fill: paper(parent, o.wall) }, g); S("rect", { x: o.x0, y: o.y, width: w, height: 700, fill: paper(parent, o.floor) }, g); S("rect", { x: o.x0, y: o.y - 24, width: w, height: 26, fill: paper(parent, o.line || blend(o.wall, "#4A3A28", 0.22)) }, g); S("rect", { x: o.x0, y: o.y, width: w, height: 9, fill: "#2A1D10", opacity: 0.18 }, g); return g; }
  // inside the space station: a wall of racks between two rows of lamps, handrails
  function station(parent, o) {
    o = o || {}; var g = S("g", null, parent), x0 = -260, i, d = "", pn = ["#CBD3D3", "#C2CCCE", "#D2D8D6"]; S("rect", { x: x0, y: -200, width: 2440, height: 1500, fill: paper(parent, "#B7C2C6") }, g);
    for (i = 0; i < 8; i++) S("path", { d: rr(x0 + 8 + i * 305, 118, 289, 850, 16), fill: paper(parent, pn[i % 3]), filter: lift(parent) }, g);
    for (i = 0; i < 8; i++) { var x = x0 + 8 + i * 305; d += "M" + (x + 24) + ",330 H" + (x + 265) + " M" + (x + 24) + ",560 H" + (x + 265) + " M" + (x + 24) + ",790 H" + (x + 265) + " "; } S("path", { d: d, stroke: "#97A5AB", "stroke-width": 5, fill: "none" }, g);
    [[-200, 118, "#8FA0A8"], [968, 1300, "#8FA0A8"]].forEach(function (q) { S("rect", { x: x0, y: q[0], width: 2440, height: q[1] - q[0], fill: paper(parent, q[2]) }, g); }); [66, 1012].forEach(function (y) { for (var k = 0; k < 6; k++) S("path", { d: rr(x0 + 60 + k * 400, y - 15, 300, 30, 15), fill: "#FFF9E2", filter: lift(parent) }, g); });
    [230, 905].forEach(function (y) { S("path", { d: "M" + x0 + "," + y + " H2180", stroke: "#5D7280", "stroke-width": 7, "stroke-dasharray": "3 299", "stroke-linecap": "butt", transform: "translate(0,14)" }, g); S("path", { d: "M" + x0 + "," + y + " H2180", stroke: "#3C6E94", "stroke-width": 13, "stroke-linecap": "round" }, g); }); return g;
  }
  // the edge of the Earth at night with the lights of its cities. o: { x, y, r }
  function night(parent, o) {
    var st = V4.stageOf(parent), g = S("g", null, parent), r = Kit.rng("cold-city"), i, j, a = SPACE.limb(st, g, { x: o.x, y: o.y, r: o.r, sea: "#1B3246", land: [[-31, -9], [-5, 17], [22, 40]], landC: "#2C4454", air: [["#7FBFD6", 0.12, 0.06], ["#8FD0DE", 0.18, 0.034], ["#C4E8EC", 0.3, 0.013]] });
    S("circle", { cx: o.x, cy: o.y, r: o.r + 2, fill: "#0E1C2C", opacity: 0.62 }, g); var d1 = "", d2 = "", d3 = "", C0 = [[-27, 60, 1.5], [-22, 130, 2.2], [-16.5, 70, 1.6], [-13, 190, 1.8], [-2, 80, 1.7], [2.2, 180, 2.4], [6.5, 70, 1.8], [11, 160, 2], [14.5, 80, 1.3], [25, 90, 1.8], [30, 170, 2.2], [35, 80, 1.6], [-9.8, 120, 1.1], [18, 230, 1.4]];
    C0.forEach(function (c) { for (i = 0; i < 46; i++) { var z = Math.pow(r(), 1.7), q = r() * 6.283, p = a.on(c[0] + c[2] * z * Math.cos(q), -c[1] - 74 * z * Math.sin(q)), s = "M" + f2(p[0]) + "," + f2(p[1]) + "h.01 "; if (i % 5 === 0) d2 += s; else d1 += s; } for (j = 0; j < 5; j++) { var A = a.on(c[0], -c[1]), B = a.on(c[0] + (r() - 0.5) * 8, -c[1] - (r() - 0.5) * 130); d3 += "M" + f2(A[0]) + "," + f2(A[1]) + " L" + f2(B[0]) + "," + f2(B[1]) + " "; } });
    S("path", { d: d3, stroke: "#E9B65A", "stroke-width": 1.6, "stroke-opacity": 0.34, "stroke-dasharray": "2 7", fill: "none" }, g); C0.forEach(function (c) { var p = a.on(c[0], -c[1]); halo(g, "#F2BE62", 95).at(p[0], p[1], 0.4); }); S("path", { d: d1, stroke: "#F6CE7E", "stroke-width": 4.4, "stroke-linecap": "round", fill: "none" }, g); S("path", { d: d2, stroke: "#FFF0C4", "stroke-width": 7.5, "stroke-linecap": "round", fill: "none" }, g); return { g: g, on: a.on };
  }

  // the frozen pond: sky, far shore, ice. o: { y (the far edge of the ice), k (size), x, ice }. Its ice runs down to the foot of the frame
  function pond(parent, o) {
    o = Object.assign({ y: 610, k: 1, x: 960 }, o || {}); var st = V4.stageOf(parent), g = S("g", null, parent), r = Kit.rng("cold-pond"), d = "", i; S("rect", { x: -500, y: -600, width: 2920, height: 2200, fill: paper(parent, "#F1ECDF") }, g); SPACE.sheets(st, g, [["#E6E9E4", 560, 0.5], ["#D8E2E3", 420, 1.8], ["#C6D7DE", 280, 3], ["#B3CAD6", 130, 4.1]], { x0: -500, x1: 2420, top: -600 });
    var w = 2150 * o.k, h = 1210 * o.k, by = o.y + 0.13 * h; S("rect", { x: -500, y: o.y + 0.04 * h, width: 2920, height: 1200, fill: paper(parent, "#CBDCE4") }, g); V4.strip(g, "pond-winter", { w: w, x: o.x - w / 2, y: o.y - 0.855 * h, tiles: [-1, 0, 1] }); S("rect", { x: -500, y: by, width: 2920, height: 1200, fill: paper(parent, "#C9DAE2") }, g);
    for (i = 0; i < 9; i++) { var x = -200 + 260 * i + 120 * r(), y = by + 40 + 330 * r(); d += "M" + f2(x) + "," + f2(y) + " l" + f2(90 + 90 * r()) + "," + f2(-16 + 30 * r()) + " l" + f2(60 + 80 * r()) + "," + f2(-20 + 40 * r()) + " M" + f2(x + 100) + "," + f2(y + 6) + " l" + f2(30 + 40 * r()) + "," + f2(34 + 20 * r()) + " "; } S("path", { d: d, stroke: "#F1F8FA", "stroke-width": 4, "stroke-linejoin": "round", "stroke-linecap": "round", fill: "none", opacity: 0.9 }, g); return { g: g, by: by };
  }
  // dark water in a hole of the ice, w wide
  function hole(parent, w, h) { var g = S("g", null, parent); S("path", { d: "M" + -w / 2 + "," + -h * 0.4 + " L" + -w * 0.3 + "," + -h / 2 + " L" + w * 0.36 + "," + -h * 0.48 + " L" + w / 2 + "," + -h * 0.1 + " L" + w * 0.42 + "," + h / 2 + " L" + -w * 0.36 + "," + h * 0.46 + " Z", fill: paper(parent, "#2F6076"), stroke: "#EEF6F9", "stroke-width": 9, "stroke-linejoin": "round" }, g); S("path", { d: "M" + -w * 0.3 + "," + h * 0.02 + " q30,-14 60,0 t60,0 M" + w * 0.02 + "," + h * 0.24 + " q30,-14 60,0 t60,0", stroke: "#7FB0C2", "stroke-width": 5, "stroke-linecap": "round", fill: "none" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }

  // an ice house, cut open: two walls with sawdust between them. w x h inside, foot at 0, 0; .in: what stands in it (behind the front edge), .W: half its outer width
  function iceHouse(parent, w, h, o) {
    o = Object.assign({ gap: 46, wall: 20 }, o || {}); var g = S("g", null, parent), a = w / 2, b = a + o.wall, c = b + o.gap, W = c + o.wall, rh = w * 0.3, r = Kit.rng("cold-dust"), i, d = "", L = function (x, y) { return f2(x) + "," + f2(y); };
    S("path", { d: "M" + L(-W - 60, -h - 8) + " L" + L(0, -h - rh - 40) + " L" + L(W + 60, -h - 8) + " Z", fill: paper(parent, "#7A5236"), filter: lift(parent) }, g); S("path", { d: "M" + L(-W + 40, -h - 14) + " L" + L(0, -h - rh + 10) + " L" + L(W - 40, -h - 14) + " Z", fill: paper(parent, "#D8B173") }, g);
    var bx = function (x, y, c1, f) { S("path", { d: "M" + -x + ",0 V" + -y + " H" + x + " V0 Z", fill: paper(parent, c1), filter: f ? lift(parent) : null }, g); }; bx(W, h + 44, "#8A5E3B", 1); bx(c, h + 26, "#D8B173"); bx(b, h - 0 + (o.gap ? 2 : 22), "#A9713F"); bx(a, h - 18, "#43362B");
    for (i = 0; i < 90; i++) { var sd = i % 2 ? 1 : -1, x = sd * (b + 5 + (o.gap - 10) * r()), y = -6 - (h + 10) * r(); if (o.gap) d += "M" + L(x, y) + "l" + L(5 + 5 * r(), -4 + 8 * r()); } for (i = 0; i < 60; i++) d += "M" + L((r() * 2 - 1) * c, -h - 4 - 16 * r()) + "l" + L(6, -3 + 6 * r()); S("path", { d: d, stroke: "#B98A4C", "stroke-width": 4, "stroke-linecap": "round", fill: "none" }, g);
    var inn = S("g", null, g); S("path", { d: "M" + -(W + 40) + ",-8 H" + (W + 40) + " V26 H" + -(W + 40) + " Z", fill: paper(parent, "#7F7466"), filter: lift(parent) }, g); return { g: g, in: inn, W: W, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // the hold of a wooden ship, cut open: the deck at y0 with a hatch from x0 to x1, the floor at y1. .in: the cargo; .lid(degrees); .hull(u): 1 = the planks still hide the hold; .light(a)
  function hold(parent, o) {
    o = Object.assign({ y0: 300, y1: 985, x0: 690, x1: 1230 }, o || {}); var g = S("g", null, parent), i, d = "", d2 = ""; GPS.sky(g, "day", { dy: -300 }); S("rect", { x: -300, y: o.y0 - 70, width: 2520, height: 200, fill: paper(parent, "#7FA6B4") }, g);
    S("rect", { x: -300, y: o.y0, width: 2520, height: 1200, fill: paper(parent, "#4C3728") }, g); for (i = 0; i < 12; i++) d += "M" + (-280 + i * 210) + "," + o.y0 + " C" + (-268 + i * 210) + "," + (o.y0 + 300) + " " + (-268 + i * 210) + "," + (o.y1 - 200) + " " + (-250 + i * 210) + "," + o.y1 + " "; for (i = 0; i < 9; i++) d2 += "M-300," + (o.y0 + 60 + i * 84) + " H2220 "; S("path", { d: d2, stroke: "#3E2C20", "stroke-width": 5, fill: "none" }, g); S("path", { d: d, stroke: "#6B4E38", "stroke-width": 34, fill: "none" }, g);
    var li = S("path", { d: "M" + o.x0 + "," + (o.y0 + 30) + " H" + o.x1 + " L" + (o.x1 + 210) + "," + o.y1 + " H" + (o.x0 - 210) + " Z", fill: "#FFE9B0" }, g), inn = S("g", null, g); S("rect", { x: -300, y: o.y1, width: 2520, height: 300, fill: paper(parent, "#7A5638") }, g); S("path", { d: "M-300," + (o.y1 + 4) + " H2220 M-300," + (o.y1 + 52) + " H2220", stroke: "#5A3E28", "stroke-width": 6 }, g);
    var hu = S("g", null, g), hc = ["#8A5E3B", "#7D5435", "#93663F"]; for (i = 0; i < 10; i++) S("rect", { x: -300, y: o.y0 + 34 + i * 84, width: 2520, height: 86, fill: paper(parent, hc[i % 3]), stroke: "#5A3E28", "stroke-width": 4 }, hu); d = ""; for (i = 0; i < 40; i++) d += "M" + (-240 + (i % 10) * 250 + (Math.floor(i / 10) % 2) * 120) + "," + (o.y0 + 76 + Math.floor(i / 10) * 168) + "h.01 "; S("path", { d: d, stroke: "#4A3320", "stroke-width": 15, "stroke-linecap": "round" }, hu); S("rect", { x: o.x0 - 20, y: o.y0 - 34, width: o.x1 - o.x0 + 40, height: 76, fill: paper(parent, "#7A5236") }, hu); // the front board of the hatch
    [[-300, o.x0], [o.x1, 2220]].forEach(function (q) { S("rect", { x: q[0], y: o.y0, width: q[1] - q[0], height: 40, fill: paper(parent, "#B98F62"), filter: lift(parent) }, g); }); S("path", { d: "M" + (o.x0 - 26) + "," + (o.y0 + 40) + " V" + (o.y0 - 34) + " H" + (o.x0 + 4) + " V" + (o.y0 + 40) + " Z M" + (o.x1 + 26) + "," + (o.y0 + 40) + " V" + (o.y0 - 34) + " H" + (o.x1 - 4) + " V" + (o.y0 + 40) + " Z", fill: paper(parent, "#7A5236"), filter: lift(parent) }, g);
    var ld = S("g", null, g), lw = o.x1 - o.x0 + 44, ll = S("g", null, ld); S("path", { d: rr(0, -30, lw, 34, 7), fill: paper(parent, "#A9713F"), filter: lift(parent) }, ll); S("path", { d: "M" + lw * 0.2 + ",-30 V4 M" + lw * 0.8 + ",-30 V4", stroke: "#5A3E28", "stroke-width": 16 }, ll); S("path", { d: "M" + (lw / 2 - 30) + ",-32 q30,-34 60,0", stroke: "#4B4038", "stroke-width": 9, fill: "none", "stroke-linecap": "round" }, ll); ld.setAttribute("transform", "translate(" + (o.x0 - 22) + "," + (o.y0 - 34) + ")");
    return { g: g, in: inn, o: o, lid: function (a) { ll.setAttribute("transform", "rotate(" + f2(-a) + ")"); return this; }, light: function (a) { op(li, a * 0.3); return this; }, hull: function (u) { hu.setAttribute("transform", "translate(0," + f2(900 * (1 - u)) + ")"); op(hu, u > 0.001 ? 1 : 0); return this; } };
  }
  // a glass of lemonade, foot at 0, 0; .in: the ice, clipped to the glass; .paint(t, level)
  function glass(parent, w, h, o) {
    o = o || {}; var g = S("g", null, parent), id = "cd-g" + V4.stageOf(parent).ctx.id + "-" + (glass.n = (glass.n || 0) + 1), b = w * 0.4, d = "M" + -w / 2 + "," + -h + " L" + -b + ",-14 Q" + -b + ",0 " + (-b + 16) + ",0 H" + (b - 16) + " Q" + b + ",0 " + b + ",-14 L" + w / 2 + "," + -h + " Z"; S("path", { d: d, fill: "#EAF4F5", "fill-opacity": 0.55, filter: lift(parent) }, g); S("path", { d: d }, S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g), lq = S("path", { fill: o.color || "#F5D66E", opacity: 0.92 }, c), inn = S("g", null, c); S("path", { d: d, fill: "none", stroke: "#FFFFFF", "stroke-width": f2(w * 0.035), "stroke-linejoin": "round" }, g); S("path", { d: "M" + -w * 0.36 + "," + -h * 0.88 + " L" + -b * 0.74 + "," + -h * 0.12, stroke: "#FFFFFF", "stroke-width": f2(w * 0.05), "stroke-opacity": 0.75, "stroke-linecap": "round" }, g);
    var le = S("g", { transform: "translate(" + f2(w * 0.43) + "," + f2(-h * 0.98) + ")" }, g), R = w * 0.25; S("circle", { r: R, fill: paper(parent, "#F0C440"), filter: lift(parent) }, le); S("circle", { r: R * 0.84, fill: "#FFF6CF" }, le); var q = ""; for (var i = 0; i < 6; i++) { var a = i * 60 * D2; q += "M" + f2(R * 0.14 * Math.cos(a)) + "," + f2(R * 0.14 * Math.sin(a)) + " L" + f2(R * 0.74 * Math.cos(a - 0.4)) + "," + f2(R * 0.74 * Math.sin(a - 0.4)) + " A" + R * 0.74 + "," + R * 0.74 + " 0 0 1 " + f2(R * 0.74 * Math.cos(a + 0.4)) + "," + f2(R * 0.74 * Math.sin(a + 0.4)) + " Z "; } S("path", { d: q, fill: "#F5D66E" }, le);
    return { g: g, in: inn, w: w, h: h, at: function (x, y, a) { xf(g, x, y, a); return this; }, paint: function (t, lv) { var y = -h * lv; lq.setAttribute("d", "M" + -w + ",20 V" + f2(y) + " Q" + -w * 0.25 + "," + f2(y + 5 * Math.sin(t * 2)) + " 0," + f2(y) + " T" + w + "," + f2(y) + " V20 Z"); return this; } };
  }
  // a big pair of scales. .at(x, y); .tilt(degrees, positive = the left pan goes down): left and right: groups that hang there, foot at 0, 0
  function scales(parent, o) {
    o = Object.assign({ L: 530, drop: 330, pan: 330, h: 760 }, o || {}); var g = S("g", null, parent); S("path", { d: "M-22,0 L-14," + -o.h + " H14 L22,0 Z", fill: paper(parent, "#8D6A2C"), filter: lift(parent) }, g); S("path", { d: "M-190,0 Q0,-86 190,0 V22 H-190 Z", fill: paper(parent, "#A9813A"), filter: lift(parent) }, g);
    var side = [-1, 1].map(function () { var a = S("g", null, g), ro = S("path", { d: "M0,0 L" + -o.pan + "," + o.drop + " M0,0 L" + o.pan + "," + o.drop, stroke: "#6F5524", "stroke-width": 7 }, a), c = S("g", { transform: "translate(0," + o.drop + ")" }, a); S("path", { d: "M" + -o.pan + ",0 H" + o.pan + " Q" + o.pan * 0.6 + ",64 0,64 Q" + -o.pan * 0.6 + ",64 " + -o.pan + ",0 Z", fill: paper(parent, "#C39A4C"), filter: lift(parent) }, a).setAttribute("transform", "translate(0," + o.drop + ")"); return { a: a, c: S("g", null, c), ro: ro }; }), bm = S("g", null, g);
    side.forEach(function (q) { g.appendChild(q.a); }); S("path", { d: "M" + -o.L + ",-9 Q0,-54 " + o.L + ",-9 V9 Q0,-14 " + -o.L + ",9 Z", fill: paper(parent, "#C39A4C"), filter: lift(parent) }, bm); S("circle", { r: 26, fill: paper(parent, "#8D6A2C"), filter: lift(parent) }, bm); g.appendChild(bm);
    return { g: g, left: side[0].c, right: side[1].c, at: function (x, y, q) { xf(g, x, y, q); return this; }, tilt: function (a) { bm.setAttribute("transform", "translate(0," + -o.h + ") rotate(" + f2(-a) + ")"); [-1, 1].forEach(function (s, i) { side[i].a.setAttribute("transform", "translate(" + f2(s * o.L * Math.cos(a * D2)) + "," + f2(-o.h - s * o.L * Math.sin(-a * D2) * -1) + ")"); }); return this; } };
  }

  // one of the wide backgrounds under a sky. o: { sky, y (its top edge), k, x (its middle), foot (colour below it) }
  function place(parent, name, o) { o = Object.assign({ sky: "day", y: -130, k: 1, x: 960, foot: "#8F6B4E" }, o || {}); var g = S("g", null, parent), w = 2150 * o.k, h = 1210 * o.k; if (o.sky) GPS.sky(g, o.sky); S("rect", { x: -700, y: o.y + h - 8, width: 3320, height: 1400, fill: paper(parent, o.foot) }, g); V4.strip(g, name, { w: w, x: o.x - w / 2, y: o.y, tiles: [-1, 0, 1] }); return g; }

  // ------------------------------------------------------------------ the cabinet from the space station, h high, its foot at 0, 0
  // in: a group behind the eight-sided window, its origin in the middle of it, half size .R; .at(x, y, {s}); .warm(u): the metal turns warm; .cut(u): the front opens
  function cabinet(parent, h) {
    var g = S("g", null, parent), k = h / 1000, q = S("g", { transform: "scale(" + f2(k * 100) / 100 + ")" }, g), st = V4.stageOf(parent), id = "cd-c" + st.ctx.id + "-" + (cabinet.n = (cabinet.n || 0) + 1), oc = function (r, y) { var d = ""; for (var i = 0; i < 8; i++) d += (i ? " L" : "M") + f2(r * Math.cos((i + 0.5) * Math.PI / 4)) + "," + f2((y || 0) + r * Math.sin((i + 0.5) * Math.PI / 4)); return d + " Z"; }, WY = -590;
    var hd = function (x, y, H, c) { S("path", { d: "M" + x + "," + y + " h" + (x < 0 ? 20 : -20) + " v" + H + " h" + (x < 0 ? -20 : 20), fill: "none", stroke: c || "#7C8A92", "stroke-width": 10, "stroke-linejoin": "round", "stroke-linecap": "round" }, q); };
    S("path", { d: rr(-262, -1000, 524, 1000, 20), fill: paper(parent, "#E9EAE4"), filter: lift(parent) }, q); S("path", { d: rr(-244, -982, 488, 964, 12), fill: paper(parent, "#BFC9CC") }, q);
    // the top unit: screens and lamps
    S("path", { d: rr(-234, -972, 468, 150, 9), fill: paper(parent, "#566A78"), filter: lift(parent) }, q); hd(-214, -940, 86, "#A9B7BE"); hd(214, -940, 86, "#A9B7BE"); S("path", { d: rr(-168, -950, 170, 106, 7), fill: "#1C2E3D" }, q); S("path", { d: "M-152,-880 q14,-46 28,0 t28,0 t28,0 t28,0 t28,0", fill: "none", stroke: "#7FC6B4", "stroke-width": 6, "stroke-linecap": "round" }, q); ["#F2C766", "#7FC6B4", "#E9EAE4", "#7FC6B4", "#E9EAE4", "#F2C766"].forEach(function (c, i) { S("circle", { cx: 42 + (i % 3) * 52, cy: -924 + Math.floor(i / 3) * 52, r: 11, fill: c }, q); });
    // the middle unit with the window
    S("path", { d: rr(-234, -810, 468, 440, 9), fill: paper(parent, "#DDE2E0"), filter: lift(parent) }, q); hd(-216, -660, 140); hd(216, -660, 140); [[-206, -782], [206, -782], [-206, -398], [206, -398]].forEach(function (p) { S("circle", { cx: p[0], cy: p[1], r: 8, fill: "#93A1A8" }, q); });
    // the two units below
    [[-358, 158, "#CDD5D5"], [-190, 160, "#566A78"]].forEach(function (u, i) { S("path", { d: rr(-234, u[0], 468, u[1], 9), fill: paper(parent, u[2]), filter: lift(parent) }, q); hd(-214, u[0] + 38, 82, i ? "#A9B7BE" : null); hd(214, u[0] + 38, 82, i ? "#A9B7BE" : null); var d = ""; for (var j = 0; j < 9; j++) d += "M" + (-128 + j * 32) + "," + (u[0] + 44) + " v70 "; S("path", { d: d, stroke: i ? "#3A4B58" : "#97A5AB", "stroke-width": 11, "stroke-linecap": "round", fill: "none" }, q); });
    S("path", { d: "M-210,-14 v16 M210,-14 v16", stroke: "#4B5A64", "stroke-width": 26 }, q);
    var hot = S("path", { d: rr(-262, -1000, 524, 1000, 20), fill: "#C9632E" }, q); op(hot, 0);
    S("path", { d: oc(186, WY), fill: paper(parent, "#8D9BA3"), filter: lift(parent) }, q); for (var i = 0; i < 8; i++) S("circle", { cx: f2(170 * Math.cos(i * Math.PI / 4)), cy: f2(WY + 170 * Math.sin(i * Math.PI / 4) * 0.985), r: 7, fill: "#5F6E77" }, q);
    S("path", { d: oc(152), }, S("clipPath", { id: id }, st.ctx.defs)); var w = S("g", { transform: "translate(0," + WY + ")" }, q); S("path", { d: oc(152), fill: paper(parent, "#132236") }, w); var cg = S("g", { "clip-path": "url(#" + id + ")" }, w), inn = S("g", null, cg); S("path", { d: oc(152), fill: "none", stroke: "#33475A", "stroke-width": 12 }, w); S("path", { d: "M-112,38 V-48 L-52,-110 H6", fill: "none", stroke: "#FFFFFF", "stroke-width": 7, "stroke-opacity": 0.3, "stroke-linecap": "round", "stroke-linejoin": "round" }, w);
    var X = 0, Y = 0, Z = 1; return { g: g, in: inn, R: 140, k: k, h: h, w: 524 * k, at: function (x, y, a) { a = a || {}; X = x; Y = y; Z = a.s == null ? 1 : a.s; xf(g, x, y, a); return this; }, win: function () { return [X, Y + WY * k * Z, 152 * k * Z]; }, warm: function (u) { op(hot, 0.58 * u); return this; } };
  }
  function pluto(parent, r) { var g = S("g", null, parent), id = "cd-p" + V4.stageOf(parent).ctx.id + "-" + (pluto.n = (pluto.n || 0) + 1), cp = S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs); S("circle", { r: r }, cp); S("circle", { r: r, fill: paper(parent, "#C9A983"), filter: lift(parent) }, g); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), P = function (d, f, o) { S("path", { d: d, fill: f, opacity: o, transform: "scale(" + r / 100 + ")" }, c); }; P("M-110,-20 C-60,-40 -30,10 -10,46 C-20,90 -80,96 -110,70 Z", "#8D6A4C", 0.75); P("M60,-110 C110,-90 116,-30 92,0 C70,-10 50,-60 60,-110 Z", "#A98460", 0.8); P("M8,64 C-26,30 -34,2 -14,-14 C2,-26 18,-14 24,2 C34,-16 62,-22 72,0 C82,26 48,48 8,64 Z", "#F1E3CC", 1); P("M-60,-90 C-20,-70 20,-76 50,-104 L-50,-120 Z", "#E3CDAE", 0.8); S("circle", { r: r, cx: r * 0.28, cy: -r * 0.2, fill: "none", stroke: "#22303A", "stroke-opacity": 0.2, "stroke-width": r * 0.5 }, c); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }

  window.COLD = { stopwatch: stopwatch, rush: rush, fir: fir, orbitSky: orbitSky, atom: atom, deep: deep, GAS: GAS, chalk: chalk, board: board, price: price, cup: cup, flask: flask, flake: flake, table: table, vial: vial, coldbox: coldbox, heart: heart, blood: blood, hills: hills, pump: pump, place: place, iceHouse: iceHouse, hold: hold, glass: glass, scales: scales, pond: pond, hole: hole, open: open, squares: squares, room: room, station: station, night: night, cabinet: cabinet, pluto: pluto, RED: RED, BLUE: BLUE, GOLD: GOLD, heat: heat, ramp: ramp, blend: blend, halo: halo, dots: dots, gas: gas, cloud: cloud, stairs: stairs, kid: kid, counter: counter, panel: panel, badge: badge, therm: therm, ice: ice, pile: pile, drops: drops, puddle: puddle, warm: warm, pipe: pipe, round: round, beam: beam, bowl: bowl, chamber: chamber, jar: jar, bucket: bucket, mist: mist, paper: paper, lift: lift, icons: ICON };
})();
