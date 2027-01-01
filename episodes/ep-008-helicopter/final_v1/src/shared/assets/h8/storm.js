/* ep-008, chapter three: the storm, the broken boat, the helicopter with a line. window.STORM, load after h8/show.js.
 *   STORM.gale(st, g, { x0, x1, y, amp, wl, over })  dark sky, high waves, rain; .rows[i], .slot(node, i) puts a node behind row i, .paint(t, rain 0..1)
 *   STORM.wreck(parent, W)     the flat boat, W wide; 0, 0 = its middle at the water line. .men(2 | 1 | 0), .at(x, y), .paint(t, { crack, apart, rock }), .hand(1 | 2) = where that man's raised hand is
 *   STORM.hoist(parent, W)     the helicopter of 1945 with its line; 0, 0 = under its blades. .at(x, y, q).paint(turn, q), .line(x, y, { b: bow, o }), .man(1 | 2, x, y, q)
 *   STORM.beach(st, g, { x0, x1, y })   sand under a storm sky     STORM.factory(parent, w)   the hall; 0, 0 = the middle of its foot, .door = x of the door */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, paper = H8.paper, lift = H8.lift, D2 = Math.PI / 180;

  function gale(st, g, o) {
    o = Object.assign({ x0: -500, x1: 2420, y: 760, amp: 30, wl: 330, step: 64, rain: 120, seed: "gale", top: -500, sky: true }, o || {});
    if (o.sky) PLACE.storm(st, g, { x0: o.x0, x1: o.x1, top: o.top });
    var w = PLACE.waves(g, { x0: o.x0, x1: o.x1, y: o.y, rows: 5, step: o.step, wl: o.wl, amp: o.amp }), r = GPS.rain(o.over || g, { n: o.rain, seed: o.seed, color: "#E6EDEE" });
    return { rows: w.rows, slot: function (node, i) { g.insertBefore(node, w.rows[i]); return node; }, paint: function (t, a) { w.paint(t * 1.75); r.paint(t, a == null ? 0.55 : a, { vx: -620, vy: 1650 }); } };
  }

  // the boat breaks in the middle along a zigzag line
  function wreck(parent, W) {
    var g = S("g", null, parent), st = V4.stageOf(parent), k = W / 1500, H = W * 500 / 2355, Z = [[0, -0.9], [0.014, -0.62], [-0.012, -0.5], [0.012, -0.36], [-0.014, -0.22], [0.01, -0.08], [-0.006, 0.3]].map(function (q) { return [q[0] * W, q[1] * H]; }), zz = function (d) { return Z.map(function (q) { return f2(q[0] + d) + "," + f2(q[1]); }).join(" L"); };
    var ax = 0.5, ay = 0.84, half = function (s) {
      var o = S("g", null, g), id = "wr" + st.ctx.id + "-" + (wreck.n = (wreck.n || 0) + 1); S("path", { d: "M" + zz(0) + " L" + s * W + "," + 0.3 * H + " V" + -2 * H + " H0 Z" }, S("clipPath", { id: id }, st.ctx.defs));
      var c = S("g", { "clip-path": "url(#" + id + ")" }, o), P = (s < 0 ? ["barge-2"] : ["barge-2", "barge-1", "barge-0"]).map(function (n) { var p = V4.pic(c, n, { w: W, ax: ax, ay: ay }); p.at(0, 0); return p; }), ed = S("path", { d: "M" + [[0.002, -0.3], [-0.014, -0.22], [0.01, -0.08], [-0.004, 0.145]].map(function (q) { return f2(q[0] * W - s * 3 * k) + "," + f2(q[1] * H); }).join(" L"), stroke: "#3F221A", "stroke-width": f2(9 * k), fill: "none", "stroke-linejoin": "round" }, c); return { g: o, P: P, ed: ed, T: [0, 0, 0] };
    }, L = half(-1), R = half(1), HAND = { 1: [0.7645, 0.05], 2: [0.9145, 0.045] };
    var api = { g: g, W: W, H: H, L: L, R: R, x: 0, y: 0, at: function (x, y) { this.x = x; this.y = y; xf(g, x, y); return this; }, men: function (n) { R.P.forEach(function (p, i) { op(p.g, i === 2 - n ? 1 : 0); }); return this; },
      hand: function (i) { var q = HAND[i], x = (q[0] - ax) * W, y = (q[1] - ay) * H, a = R.T[2] * D2; return [this.x + R.T[0] + x * Math.cos(a) - y * Math.sin(a), this.y + R.T[1] + x * Math.sin(a) + y * Math.cos(a)]; },
      paint: function (t, q) {
        q = q || {}; var u = q.apart == null ? 1 : q.apart, rk = q.rock == null ? 1 : q.rock, c = q.crack == null ? 1 : q.crack; var b = clamp(u, 0, 1), y0 = 7 * k * rk * Math.sin(t * 2.1), r0 = 1.2 * rk * Math.sin(t * 1.9); L.T = [-24 * k * u, y0 + 6 * k * u, r0 - 4.2 * u]; R.T = [26 * k * u, mix(y0, 7 * k * rk * Math.sin(t * 2.1 + 0.7), b) + 5 * k * u, 2.4 * u + mix(r0, 1.4 * rk * Math.sin(t * 1.7 + 1), b)];
        [L, R].forEach(function (h) { h.g.setAttribute("transform", "translate(" + f2(h.T[0]) + "," + f2(h.T[1]) + ") rotate(" + f2(h.T[2]) + ")"); op(h.ed, c); }); return this; } };
    return api.men(2);
  }

  function hoist(parent, W, o) {
    o = Object.assign({ mh: 0.175 }, o || {}); var m = H8.machine(parent, "r5", { w: W, ax: 0.686, ay: 0.5 }), P0 = [0.772, 0.34], p = m.pt(P0), q = m.pt([0.75, 0.3]);
    var ln = S("path", { stroke: "#2F3437", "stroke-width": f2(Math.max(3, W * 0.0052)), fill: "none", "stroke-linecap": "round" }, parent), arm = S("path", { d: "M" + f2(q[0]) + "," + f2(q[1]) + " L" + f2(p[0]) + "," + f2(p[1] - 2), stroke: "#3E4347", "stroke-width": f2(W * 0.011), "stroke-linecap": "round" }, m.front); S("circle", { cx: f2(p[0]), cy: f2(p[1]), r: f2(W * 0.0085), fill: "#565E63" }, m.front);
    var men = { 1: V4.pic(parent, "man-line1", { h: W * o.mh, ax: 0.9, ay: 0.05, shadow: true }), 2: V4.pic(parent, "man-line", { h: W * o.mh, ax: 0.9, ay: 0.05, shadow: true }) }; op(men[1].g, 0); op(men[2].g, 0);
    return { m: m, W: W, ln: ln, men: men, start: function () { return m.on(P0); }, at: function (x, y, r) { m.at(x, y, r); return this; }, paint: function (turn, r) { m.paint(turn, r); return this; },
      line: function (x, y, r) { r = r || {}; var a = this.start(), b = r.b || 0; op(ln, r.o == null ? 1 : r.o); ln.setAttribute("d", "M" + f2(a[0]) + "," + f2(a[1]) + " Q" + f2((a[0] + x) / 2 + b) + "," + f2((a[1] + y) / 2) + " " + f2(x) + "," + f2(y)); return this; },
      man: function (i, x, y, r) { op(men[3 - i].g, 0); men[i].at(x, y, Object.assign({ o: 1 }, r || {})); return this; } };
  }

  function beach(st, g, o) {
    o = Object.assign({ x0: -500, x1: 2420, y: 830, top: -500 }, o || {}); PLACE.storm(st, g, { x0: o.x0, x1: o.x1, top: o.top }); var w = PLACE.waves(g, { x0: o.x0, x1: o.x1, y: o.y - 150, rows: 3, step: 40, wl: 210, amp: 17 }), foam = S("path", { fill: "#EEF1EA", opacity: 0.85 }, g); PLACE.hill(g, o, o.y, 12, "#CDBB93", 0.7); PLACE.hill(g, o, o.y + 105, 12, "#BDA87C", 2.7);
    var gr = PLACE.grass(g, { x0: o.x0, x1: o.x1, y: o.y + 150, dy: 110, n: 46, h: 44, color: "#8E8A56", seed: "beach" });
    return { rows: w.rows, paint: function (t) { w.paint(t * 1.6); var d = "M" + o.x0 + "," + (o.y + 60), x; for (x = o.x0; x <= o.x1; x += 40) d += " L" + x + "," + f2(o.y - 12 - 9 * Math.sin(t * 1.5 + x / 260) + 12 * (0.6 * Math.sin(x / 310 + 0.7) + 0.4 * Math.sin(x / 137 + 1.6))); foam.setAttribute("d", d + " L" + o.x1 + "," + (o.y + 60) + " Z"); gr.paint(t, 0.7, 4000); } };
  }

  function factory(parent, w) {
    var g = S("g", null, parent), h = w * 0.3, i, n = 5, b = S("g", { filter: lift(parent) }, g), d = "M" + -w / 2 + ",0 V" + -h * 0.74; for (i = 0; i < n; i++) { var x = -w / 2 + i * w / n; d += " L" + f2(x + w / n * 0.7) + "," + f2(-h * 1.05) + " L" + f2(x + w / n * 0.74) + "," + f2(-h * 0.74) + " L" + f2(x + w / n) + "," + f2(-h * 0.74); }
    S("path", { d: d + " V0 Z", fill: paper(parent, "#9A5A41") }, b); var r = ""; for (i = 0; i < n; i++) { var y = -w / 2 + i * w / n; r += "M" + f2(y) + "," + f2(-h * 0.76) + " L" + f2(y + w / n * 0.7) + "," + f2(-h * 1.07) + " L" + f2(y + w / n * 0.735) + "," + f2(-h * 1.0) + " L" + f2(y + w / n * 0.1) + "," + f2(-h * 0.73) + " Z "; } S("path", { d: r, fill: paper(parent, "#5E6A70") }, g);
    var dx = w * 0.24, dw = w * 0.2; [-0.42, -0.3, -0.18, -0.06, 0.06].forEach(function (u) { S("rect", { x: f2(u * w - w * 0.04), y: f2(-h * 0.56), width: f2(w * 0.08), height: f2(h * 0.3), fill: paper(parent, "#E9D9A2") }, g); S("path", { d: "M" + f2(u * w) + "," + f2(-h * 0.56) + " V" + f2(-h * 0.26) + " M" + f2(u * w - w * 0.04) + "," + f2(-h * 0.41) + " H" + f2(u * w + w * 0.04), stroke: "#7A4530", "stroke-width": f2(w * 0.005) }, g); });
    S("rect", { x: f2(dx - dw / 2), y: f2(-h * 0.62), width: f2(dw), height: f2(h * 0.62), fill: "#3A2E2A" }, g); S("rect", { x: f2(dx - dw / 2 + dw * 0.05), y: f2(-h * 0.58), width: f2(dw * 0.9), height: f2(h * 0.58), fill: "#E8C982", opacity: 0.35 }, g); [-1, 1].forEach(function (s) { S("rect", { x: f2(dx + s * dw * 0.72 - dw * 0.22), y: f2(-h * 0.63), width: f2(dw * 0.44), height: f2(h * 0.63), fill: paper(parent, "#6E7B81"), filter: lift(parent) }, g); });
    return { g: g, w: w, h: h, door: dx, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  window.STORM = { gale: gale, wreck: wreck, hoist: hoist, beach: beach, factory: factory };
})();
