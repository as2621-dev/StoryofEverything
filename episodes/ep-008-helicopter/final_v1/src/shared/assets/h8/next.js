/* ep-008: what comes next. window.NEXT, load after h8/far.js.
 *   NEXT.biker(parent, h).at(x, y, q).paint(turn)      the man on the frame of a bicycle (no wheels), two pictures; his foot = 0, 0
 *   NEXT.atlas(parent).at(x, y, q).paint(turn, { v, pedal, up })    four giant rotors, 1700 wide in all, the man (66 high) hangs in the middle; 0, 0 = the floor under the man; up = how high it is
 *   NEXT.hall(st, parent, { x0, x1, y })       a big sports hall with a green floor
 *   NEXT.battery(parent, h).at(x, y, q).paint(full 0..1)
 *   NEXT.roof(st, parent, { x0, x1, y })       a city in the morning and our flat roof in front (its floor from y down); .ring = the white landing circle
 *   NEXT.taxi(parent, W).at(x, y, q).paint(turn, { v })    a flying taxi with six small rotors, nose to the left; 0, 0 = its wheels
 *   NEXT.planets(parent)       the Sun's edge and the eight planets in a row, y = 0; .P = { name: [x, r] }
 *   NEXT.titan(parent, R)      the orange moon from space      NEXT.scale(parent, w).at().paint(number)     a scale to stand on
 *   NEXT.haze(parent, list, { x0, x1 })     sheets of haze: [[y, colour, amp, phase], ..]; .paint(t) lets them drift */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, C = V4.C, paper = H8.paper, lift = H8.lift, n = 0;
  var uid = function (p, k) { return "nx" + k + V4.stageOf(p).ctx.id + "-" + (++n); };

  function biker(parent, h) {
    var g = S("g", null, parent), k = h / 814, a = V4.pic(g, "bike-a", { w: 603 * k, ax: 0.345, ay: 1, shadow: true }), b = V4.pic(g, "bike-b", { w: 603 * k, ax: 0.345 + 2 / 603, ay: 814 / 826, shadow: true }); a.at(0, 0); b.at(0, 0);
    return { g: g, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (turn) { var u = turn - Math.floor(turn); op(a.g, u < 0.5 ? 1 : 0); op(b.g, u < 0.5 ? 0 : 1); return this; } };
  }

  function atlas(parent) {
    var g = S("g", null, parent), K = 0.22, R = 364, D = 485, HY = -58, hubs = [[-D * 0.93, -D * K, 0.94], [D * 0.93, -D * K, 0.94], [-D, D * K, 1], [D, D * K, 1]], T = -112;
    var bar = function (p, a, b, w) { // a light arm made of two tubes and thin struts
      var N = 15, d = "M" + f2(a[0]) + "," + f2(a[1]) + " L" + f2(b[0]) + "," + f2(b[1]) + " M" + f2(a[0]) + "," + f2(a[1] - w) + " L" + f2(b[0]) + "," + f2(b[1] - w * 0.35), z = "M", i; for (i = 0; i <= N; i++) { var u = i / N, x = mix(a[0], b[0], u), y = mix(a[1], b[1], u) - (i % 2 ? mix(w, w * 0.35, u) : 0); z += (i ? " L" : "") + f2(x) + "," + f2(y); }
      S("path", { d: z, stroke: "#8D979B", "stroke-width": 1.6, fill: "none" }, p); S("path", { d: d, stroke: "#59646A", "stroke-width": 4, fill: "none", "stroke-linecap": "round" }, p); };
    var far = S("g", null, g), near = S("g", null, g), Q = hubs.map(function (h, i) {
      var p = i < 2 ? far : near, s = h[2]; bar(p, [0, T], [h[0], h[1] + HY - 6], 26); S("path", { d: "M" + f2(h[0]) + "," + f2(h[1] + HY - 16) + " v26", stroke: "#4B555B", "stroke-width": 7, "stroke-linecap": "round" }, p);
      var bk = S("g", { transform: "translate(" + f2(h[0]) + "," + f2(h[1] + HY) + ")" }, p), fr = S("g", { transform: "translate(" + f2(h[0]) + "," + f2(h[1] + HY) + ")" }, p); return H8.rotor(fr, { R: R * s, n: 2, k: K, w: 25 * s, shape: "blade", pitch: 7, twist: 6, color: "#FBF7EA", under: "#D9D1BC", back: bk, dir: i === 0 || i === 3 ? 1 : -1, th0: i * 0.75 + 0.35, hub: 8, hubColor: "#5B656C", diskColor: "#FBF7EA", disk: 0.16 }); });
    S("path", { d: "M-10," + (T - 26) + " L10," + (T - 26) + " L10," + T + " L-10," + T + " Z", fill: "#59646A" }, near); var man = S("g", null, g); S("path", { d: "M-4," + T + " L-15.2,-11 M4," + T + " L20,-32 M-4," + T + " L20,-32", stroke: "#59646A", "stroke-width": 1.6, fill: "none" }, man); var bi = biker(man, 66); bi.at(0, 0);
    var api = { g: g, x: 0, y: 0, W: 1700, hubs: hubs.map(function (h) { return [h[0], h[1] + HY]; }), at: function (x, y, q) { api.x = x; api.y = y; api.q = q; return api; }, paint: function (turn, q) {
      q = q || {}; xf(g, api.x, api.y - (q.up || 0), api.q); Q.forEach(function (r) { r.paint(turn, { v: q.v == null ? 0.15 : q.v, cone: 0.02 + 0.05 * (q.load || 0), droop: 0.05 * (1 - (q.load || 0)) }); }); bi.paint(q.pedal || 0); return api; } };
    return api;
  }

  function hall(st, g, o) {
    o = Object.assign({ x0: -400, x1: 2320, y: 700, top: -300 }, o || {}); S("rect", { x: o.x0, y: o.top, width: o.x1 - o.x0, height: o.y - o.top + 20, fill: paper(g, "#C5D2D2") }, g); var i, x, d = "";
    for (x = o.x0 + 40; x < o.x1; x += 330) { S("path", { d: "M" + x + "," + (o.top) + " V" + o.y, stroke: "#A9BABC", "stroke-width": 22 }, g); S("path", { d: V4.rr(x + 60, o.y - 520, 210, 130, 8), fill: paper(g, "#EAF3F2"), filter: lift(g) }, g); S("path", { d: "M" + (x + 165) + "," + (o.y - 520) + " v130", stroke: "#A9BABC", "stroke-width": 7 }, g); }
    S("rect", { x: o.x0, y: o.y - 84, width: o.x1 - o.x0, height: 90, fill: paper(g, "#8FA6A8") }, g); S("rect", { x: o.x0, y: o.y, width: o.x1 - o.x0, height: 900, fill: paper(g, "#86A06A"), filter: lift(g) }, g);
    [[26, 5], [128, 8], [300, 12]].forEach(function (q) { d += "M" + o.x0 + "," + (o.y + q[0]) + " H" + o.x1 + " "; S("path", { d: "M" + o.x0 + "," + (o.y + q[0]) + " H" + o.x1, stroke: "#F3F0E0", "stroke-width": q[1], opacity: 0.75 }, g); });
    for (i = -6; i <= 6; i++) S("path", { d: "M" + f2(960 + i * 170) + "," + (o.y + 26) + " L" + f2(960 + i * 330) + "," + (o.y + 420), stroke: "#F3F0E0", "stroke-width": 6, opacity: 0.6 }, g); return g;
  }

  function battery(parent, h) {
    var g = S("g", null, parent), w = h * 0.56, r = h * 0.07; S("path", { d: V4.rr(-w * 0.2, -h * 0.58, w * 0.4, h * 0.12, r * 0.6), fill: paper(parent, "#7D878D") }, g); S("path", { d: V4.rr(-w / 2, -h / 2, w, h, r), fill: paper(parent, "#3F4A51"), filter: lift(parent) }, g); S("path", { d: V4.rr(-w * 0.39, -h * 0.42, w * 0.78, h * 0.84, r * 0.6), fill: "#CBD6D3" }, g);
    var id = uid(parent, "b"), cr = S("rect", { x: -w * 0.39, width: w * 0.78, y: 0, height: 1 }, S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs)); S("path", { d: V4.rr(-w * 0.39, -h * 0.42, w * 0.78, h * 0.84, r * 0.6), fill: paper(parent, "#7DA844"), "clip-path": "url(#" + id + ")" }, g); S("path", { d: "M" + 0.06 * h + "," + -0.24 * h + " L" + -0.13 * h + "," + 0.04 * h + " H" + -0.01 * h + " L" + -0.06 * h + "," + 0.25 * h + " L" + 0.14 * h + "," + -0.05 * h + " H" + 0.02 * h + " Z", fill: "#FFF6DF" }, g);
    var api = { g: g, h: h, w: w, at: function (x, y, q) { xf(g, x, y, q); return api; }, paint: function (u) { u = clamp(u == null ? 1 : u, 0, 1); cr.setAttribute("y", f2(h * 0.42 - h * 0.84 * u)); cr.setAttribute("height", f2(Math.max(0.01, h * 0.84 * u))); return api; } }; return api.paint(1);
  }

  function houses(g, o, y, h0, h1, w0, w1, seed, cols, win, glow) {
    var r = Kit.rng(seed), q = S("g", { filter: lift(g) }, g), x = o.x0; while (x < o.x1) {
      var w = w0 + (w1 - w0) * r(), h = h0 + (h1 - h0) * r(), c = cols[Math.floor(r() * cols.length)], X = x, W = w; S("rect", { x: f2(X), y: f2(y - h), width: f2(W + 2), height: f2(h + 700), fill: paper(g, c) }, q); if (r() > 0.55) S("rect", { x: f2(X + W * 0.2), y: f2(y - h - 22), width: f2(W * 0.3), height: 24, fill: paper(g, c) }, q);
      if (win) { var nx = Math.max(2, Math.floor(W / win[0])), ny = Math.max(2, Math.floor((h - 20) / win[1])), d = "", e = "", i, j; for (j = 0; j < ny; j++) for (i = 0; i < nx; i++) { var cx = X + W * (i + 0.5) / nx, cy = y - h + 26 + j * win[1], p = "M" + f2(cx - win[2] / 2) + "," + f2(cy) + " h" + win[2] + " v" + win[3] + " h" + -win[2] + " Z "; if (r() > 0.8) e += p; else d += p; } S("path", { d: d, fill: "#5F7380", opacity: 0.42 }, q); S("path", { d: e || "M0,0", fill: glow || "#FBE6A8", opacity: 0.9 }, q); }
      x += w; } return q;
  }

  function roof(st, g, o) {
    o = Object.assign({ x0: -500, x1: 2420, y: 800, top: -400 }, o || {}); PLACE.sky(st, g, "#FBE7C4", [["#F9DDB6", 640, 0.4], ["#F2CFAE", 470, 1.7], ["#D9C9BE", 300, 3], ["#B2C4CC", 130, 4.2]], { x0: o.x0, x1: o.x1, top: o.top });
    var sun = V4.glow(g, "warm", 520); sun.at(330, 560, 0.9, 1); S("circle", { cx: 330, cy: 560, r: 74, fill: paper(g, "#FBD98A") }, g);
    houses(g, o, 690, 60, 210, 80, 170, "rf1", ["#D9C3AE", "#CFB7A6", "#C6BBB3"]); houses(g, o, 760, 60, 250, 120, 240, "rf2", ["#C79A7C", "#B98B78", "#A9A7A2", "#D3AE84"], [38, 46, 15, 21]);
    var f = S("g", { filter: lift(g) }, g); S("rect", { x: o.x0, y: o.y - 74, width: o.x1 - o.x0, height: 90, fill: paper(g, "#B9AC97") }, f); S("rect", { x: o.x0, y: o.y - 84, width: o.x1 - o.x0, height: 16, fill: "#D9CDB6" }, f); S("rect", { x: o.x0, y: o.y, width: o.x1 - o.x0, height: 900, fill: paper(g, "#CDBFA4"), filter: lift(g) }, g);
    var tk = S("g", { filter: lift(g) }, g), pot = function (x, y, s, c) { var p = S("g", { transform: "translate(" + x + "," + y + ") scale(" + s + ")", filter: lift(g) }, g); S("path", { d: "M-26,-46 H26 L20,0 H-20 Z", fill: paper(g, "#B5573C") }, p); [[-34, -92, -24], [-14, -118, -8], [12, -122, 8], [34, -94, 24], [0, -86, 0]].forEach(function (q, i) { S("ellipse", { cx: q[0], cy: q[1], rx: 15, ry: 40, fill: paper(g, i % 2 ? "#5E8A55" : c || "#7DA35F"), transform: "rotate(" + q[2] + "," + q[0] + "," + q[1] + ")" }, p); }); };
    S("path", { d: "M1690," + (o.y + 6) + " v-120 M1840," + (o.y + 6) + " v-120", stroke: "#6D5B47", "stroke-width": 12 }, tk); S("path", { d: "M1668," + (o.y - 112) + " v-150 q98,-44 194,0 v150 Z", fill: paper(g, "#8A6A4C") }, tk); S("path", { d: "M1668," + (o.y - 214) + " h194 M1668," + (o.y - 152) + " h194", stroke: "#5F4833", "stroke-width": 6 }, tk);
    pot(80, o.y + 34, 1.25); pot(172, o.y + 60, 1.0, "#8DB06E");
    var ring = S("g", null, g), cx = o.cx == null ? 860 : o.cx, cy = o.y + 118; S("ellipse", { cx: cx, cy: cy, rx: 430, ry: 74, fill: "none", stroke: "#FBF6E8", "stroke-width": 15 }, ring); S("path", { d: "M" + (cx - 62) + "," + (cy - 28) + " L" + (cx - 72) + "," + (cy + 28) + " M" + (cx + 62) + "," + (cy - 28) + " L" + (cx + 72) + "," + (cy + 28) + " M" + (cx - 67) + "," + cy + " H" + (cx + 67), stroke: "#FBF6E8", "stroke-width": 14, "stroke-linecap": "round" }, ring);
    return { g: g, ring: ring, cx: cx, cy: cy };
  }

  function taxi(parent, W) {
    var g = S("g", null, parent), k = W / 1000, q = S("g", { transform: "scale(" + k + ") translate(0,-150)" }, g), bk = S("g", null, q), bd = S("g", null, q), fr = S("g", null, q), P = function (p, d, c, x) { return S("path", Object.assign({ d: d, fill: c }, x || {}), p); }, wh = "#F6F2E6", bl = "#2F6E9E";
    var rot = function (p, x, y, R, i) { S("path", { d: "M" + x + "," + (y + 4) + " v26", stroke: "#8D979B", "stroke-width": 13, "stroke-linecap": "round" }, p); var a = S("g", { transform: "translate(" + x + "," + y + ")" }, p), b = S("g", { transform: "translate(" + x + "," + y + ")" }, p); return H8.rotor(b, { R: R, n: 5, k: 0.13, w: 11, shape: "blade", pitch: 12, color: "#4B565E", under: "#39444B", back: a, dir: i % 2 ? 1 : -1, th0: i * 0.7, hub: 10, disk: 0.2 }); };
    P(bk, "M-150,-134 L60,-142 L118,-128 L-120,-118 Z", paper(parent, "#C9CFCB")); var R = [rot(bk, -168, -178, 118, 0), rot(bk, 74, -186, 118, 1), rot(bk, 420, -176, 96, 2)]; P(bk, "M356,-34 L416,-142 L452,-142 L440,-26 Z", paper(parent, "#C9CFCB"));
    P(bd, "M-486,34 C-478,-26 -400,-92 -262,-122 C-130,-142 40,-134 170,-98 C300,-62 410,-34 486,-26 L488,2 C390,30 262,72 124,94 C-20,114 -226,114 -346,94 C-430,78 -484,60 -486,34 Z", paper(parent, wh), { filter: lift(parent) }); P(bd, "M-484,44 C-470,66 -420,80 -346,94 C-226,114 -20,114 124,94 C262,72 390,30 488,2 L487,-10 C390,14 250,44 120,58 C-60,74 -330,72 -484,44 Z", paper(parent, bl));
    P(bd, "M-424,-24 C-386,-66 -316,-96 -238,-110 L-214,-14 C-290,-8 -366,-12 -424,-24 Z", "#7FA9BF"); P(bd, "M-196,-116 C-130,-124 -70,-124 -16,-118 L-6,-18 L-176,-14 Z", "#7FA9BF"); P(bd, "M14,-114 C70,-106 122,-94 166,-80 L156,-24 L24,-19 Z", "#7FA9BF"); P(bd, "M-404,-26 C-372,-60 -320,-84 -262,-98 L-300,-20 Z M-170,-108 L-120,-114 L-150,-24 L-168,-22 Z", "#FFFFFF", { opacity: 0.3 });
    P(bd, "M-330,96 v34 M70,98 v32", "none", { stroke: "#7D878D", "stroke-width": 13 }); [-330, 70].forEach(function (x) { S("circle", { cx: x, cy: 132, r: 20, fill: "#3B4348" }, bd); S("circle", { cx: x, cy: 132, r: 8, fill: "#C9CFD2" }, bd); });
    P(fr, "M-120,-122 L122,-128 L196,-104 L-84,-96 Z", paper(parent, "#E9E4D3"), { filter: lift(parent) }); P(fr, "M392,-20 L470,-150 L508,-150 L486,-10 Z", paper(parent, bl), { filter: lift(parent) }); R.push(rot(fr, -118, -146, 134, 3), rot(fr, 150, -154, 134, 4), rot(fr, 490, -176, 104, 5));
    var api = { g: g, W: W, at: function (x, y, p) { api.x = x; api.y = y; xf(g, x, y, p); return api; }, paint: function (turn, p) { R.forEach(function (r) { r.paint(turn, p); }); return api; } }; return api;
  }

  function ball(parent, r, c, bands, id0) {
    var g = S("g", null, parent), id = uid(parent, "p"); S("circle", { r: r }, S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs)); S("circle", { r: r, fill: paper(parent, c), filter: lift(parent) }, g); var q = S("g", { "clip-path": "url(#" + id + ")" }, g);
    (bands || []).forEach(function (b) { S("path", { d: "M" + f2(-r) + "," + f2(b[0] * r) + " Q0," + f2((b[0] + 0.14) * r) + " " + f2(r) + "," + f2(b[0] * r) + " V" + f2((b[0] + b[1]) * r) + " Q0," + f2((b[0] + b[1] + 0.14) * r) + " " + f2(-r) + "," + f2((b[0] + b[1]) * r) + " Z", fill: b[2] }, q); }); S("path", { d: "M" + f2(0.15 * r) + "," + f2(-r) + " C" + f2(0.78 * r) + "," + f2(-0.6 * r) + " " + f2(0.78 * r) + "," + f2(0.6 * r) + " " + f2(0.15 * r) + "," + f2(r) + " H" + f2(r) + " V" + f2(-r) + " Z", fill: "#1B2430", opacity: 0.2 }, q); g.inn = q; return g;
  }

  function planets(parent) {
    var g = S("g", null, parent), P = { sun: [-330, 420], mercury: [250, 15], venus: [352, 27], earth: [474, 30], mars: [588, 20], jupiter: [810, 122], saturn: [1190, 88], uranus: [1530, 48], neptune: [1700, 46] }, E = {}, put = function (k, e) { e.setAttribute("transform", "translate(" + P[k][0] + ",0)"); E[k] = e; };
    var gl = V4.glow(g, "warm", 760); gl.at(-330, 0, 0.8, 1); put("sun", ball(g, 420, "#F6B84A", [])); put("mercury", ball(g, 15, "#A79A8C")); put("venus", ball(g, 27, "#E3C07C", [[-0.3, 0.25, "#EFD59A"]])); var ea = ball(g, 30, "#3F86B0"); S("path", { d: "M-22,-18 C-8,-28 6,-22 4,-10 C0,0 -10,4 -8,16 C-16,12 -26,-4 -22,-18 Z M10,2 C20,-2 28,4 24,14 C16,22 8,14 10,2 Z", fill: "#8FB06A" }, ea.inn); put("earth", ea); put("mars", ball(g, 20, "#C8603C", [[-1, 0.28, "#F3E3D2"]]));
    var ju = ball(g, 122, "#E2C093", [[-0.72, 0.2, "#C58E5E"], [-0.3, 0.17, "#F0DDB6"], [0.0, 0.22, "#BC7F52"], [0.42, 0.18, "#D9AE7C"]]); S("ellipse", { cx: 40, cy: 36, rx: 25, ry: 14, fill: "#B5523A" }, ju.inn); put("jupiter", ju); var sa = FAR.saturn(g, 88); sa.at(P.saturn[0], 0, { r: -9 }); E.saturn = sa.g; put("uranus", ball(g, 48, "#9FD0D6", [[-0.2, 0.3, "#B5DEE0"]])); put("neptune", ball(g, 46, "#3F6FB5", [[-0.1, 0.22, "#5B8AC9"]]));
    return { g: g, P: P, E: E, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  function titan(parent, R) { var g = S("g", null, parent); S("circle", { r: R * 1.085, fill: "#7C74B8", opacity: 0.35 }, g); S("circle", { r: R * 1.05, fill: "#C79A6A", opacity: 0.45 }, g); g.appendChild(ball(parent, R, "#E3A24C", [[-0.75, 0.3, "#D9933F"], [-0.2, 0.34, "#EBB163"], [0.4, 0.3, "#D68F3C"]])); return { g: g, R: R, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }

  function scale(parent, w) {
    var g = S("g", null, parent), h = w * 0.2; S("path", { d: V4.rr(-w / 2, 0, w, h * 0.5, h * 0.14), fill: paper(parent, "#7A868C"), filter: lift(parent) }, g); S("path", { d: V4.rr(-w * 0.45, h * 0.4, w * 0.9, h * 1.15, h * 0.16), fill: paper(parent, "#4B565E"), filter: lift(parent) }, g); S("path", { d: V4.rr(-w * 0.3, h * 0.52, w * 0.6, h * 0.9, h * 0.1), fill: "#E9F0DF" }, g); var t = V4.txt(g, "0", { size: h * 0.72, fill: "#26323A" }).at(0, h * 1.2, {});
    var api = { g: g, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return api; }, paint: function (s) { t.set(String(s)); return api; } }; return api;
  }

  function haze(parent, L, o) {
    o = Object.assign({ x0: -300, x1: 2220 }, o || {}); var P = L.map(function (q) { var d = "M" + (o.x0 - 260) + ",1500", x; d = ""; for (x = o.x0 - 260; x <= o.x1 + 260; x += 44) d += (d ? " L" : "M") + x + "," + f2(q[0] + q[2] * Math.sin(x / 250 + q[3]) + 0.45 * q[2] * Math.sin(x / 97 + 2.2 * q[3])); return [S("path", { d: d + " L" + (o.x1 + 260) + "," + (q[5] || q[0] + 1500) + " L" + (o.x0 - 260) + "," + (q[5] || q[0] + 1500) + " Z", fill: q[4] ? q[1] : paper(parent, q[1]), opacity: q[4] || 1, filter: q[4] ? "none" : lift(parent) }, parent), q[3]]; });
    return { paint: function (t) { P.forEach(function (p, i) { p[0].setAttribute("transform", "translate(" + f2(60 * Math.sin(t * 0.32 + p[1] * 3)) + "," + f2(7 * Math.sin(t * 0.5 + i)) + ")"); }); return this; } };
  }
  window.NEXT = { houses: houses, biker: biker, atlas: atlas, hall: hall, battery: battery, roof: roof, taxi: taxi, ball: ball, planets: planets, titan: titan, scale: scale, haze: haze };
})();
