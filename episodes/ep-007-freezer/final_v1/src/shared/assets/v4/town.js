/* ep-004 v4: the Tongan town at night, used by three scenes of chapter 5. window.TOWN, load after fx.js.
 *   const T = TOWN(st, parent, { ash: true });  T.G (transform it freely)  T.at(u, v): a point in the picture
 *   T.paint(t, { win: 0..1 lit windows, sig: (i, h) => 0..1 each house's connection, a, b: the lit part of the wire (0..1), fl: 0..1 })
 *   T.HS[i] = { p: [x, y], u }: where each connection sits */
(function () {
  "use strict";
  window.TOWN = function (st, parent, o) {
    o = o || {}; var S = V4.S, f2 = V4.f2, uid = st.ctx.id + (TOWN.n = (TOWN.n || 0) + 1), G = S("g", null, parent), paper = function (c) { return Kit.paperFill(st.svg, c); }, R = function (x, y, w, h, c) { return S("rect", { x: x, y: y, width: w, height: h, fill: paper(c) }, G); };
    R(-300, -1500, 2520, 2400, "#152535"); R(-300, 330, 2520, 700, "#1C3044"); R(-300, 560, 2520, 500, "#243C50"); var tw = V4.stars(G, "town-st", 230, [-200, -1300, 2120, 600]);
    if (o.ash) V4.draw(G, [{ d: "M-300,120 C200,60 420,190 760,130 S1400,40 1700,110 S2100,80 2300,120 V-300 H-300 Z", fill: "#363C44" }, { d: "M-300,30 C100,-10 500,90 860,40 S1500,-30 2300,40 V-300 H-300 Z", fill: "#474D54" }]);
    var W = 2060, H = W * 1210 / 2150, x0 = -70, y0 = 1100 - H, dk = FX.tint(st, "tn-dk" + uid, [0.36, 0, 0, 0, 0.03, 0.02, 0.38, 0, 0, 0.06, 0, 0.06, 0.42, 0, 0.11, 0, 0, 0, 1, 0]);
    var p = V4.pic(G, "island-town", { w: W, ax: 0, ay: 0 }), l = V4.pic(G, "island-town-lit", { w: W, ax: 0, ay: 0 }); p.at(x0, y0); l.at(x0, y0); p.im.setAttribute("filter", dk); S("rect", { x: -300, y: 1088, width: 2520, height: 900, fill: "#17120F" }, G);
    var at = function (u, v) { return [x0 + u * W, y0 + v * H]; }, wr = V4.path([[-300, y0 + 0.655 * H]].concat([at(0.292, 0.662)], V4.sag(at(0.325, 0.662), at(0.81, 0.662), 56, 16), [[2220, y0 + 0.655 * H]]));
    V4.wire(G, wr, [["#0E1822", 9], ["#6F8791", 4]]); var wf = V4.flow(G, wr, { color: "#8FF0DE", r: 5, dash: 20, gap: 70, halo: 0.5 });
    var HS = [[0.07, 0.735], [0.165, 0.745], [0.255, 0.7], [0.395, 0.74], [0.485, 0.755], [0.565, 0.74], [0.693, 0.585], [0.905, 0.685], [0.125, 0.67], [0.355, 0.675], [0.445, 0.665]].map(function (q, i) {
      var g = S("g", null, G), gl = V4.glow(g, "teal", 74); gl.at(0, -22, 0.55); S("circle", { cx: 0, cy: 0, r: 8, fill: "#C9FFF5" }, g);
      return { g: g, p: at(q[0], q[1]), u: q[0], k: i > 7 ? 0.72 : 1, ar: [24, 44, 64].map(function (r) { return S("path", { d: "M" + f2(-r * 0.72) + "," + f2(-r * 0.7) + " A" + r + "," + r + " 0 0 1 " + f2(r * 0.72) + "," + f2(-r * 0.7), fill: "none", stroke: "#8FF0DE", "stroke-width": 8, "stroke-linecap": "round" }, g); }) };
    });
    return { G: G, at: at, HS: HS, wire: wr, paint: function (t, q) {
      tw(t); l.o(q.win == null ? 1 : q.win); HS.forEach(function (h, i) { var k = q.sig ? q.sig(i, h) : 0; V4.xf(h.g, h.p[0], h.p[1], { s: h.k * (1.18 - 0.18 * k), o: k }); h.ar.forEach(function (a, j) { a.setAttribute("opacity", f2(0.35 + 0.65 * Math.max(0, Math.sin(t * 5 - j * 0.9 + i)))); }); });
      wf.paint(-t * 260, wr.L * (q.a || 0), wr.L * (q.b == null ? 1 : q.b), q.fl == null ? 1 : q.fl);
    } };
  };
})();
