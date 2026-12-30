/* ep-004 v4: the Atlantic in section. Newfoundland on the left, Ireland on the right, two miles of water between them.
 * World: x -3300..3300, sea level y = 600, sea floor y about 2650; at camera scale 0.3 the whole ocean fills the frame.
 *   const A = ATL(st, group, { night })   A.cable (V4.path from pole to pole), A.run (the part under water), A.bed(x) floor height,
 *   A.n(u, v) / A.i(u, v): a point in the Newfoundland / Ireland picture, A.paint(t).  Load after v4.js. */
(function () {
  "use strict";
  window.ATL = function (st, parent, o) {
    o = o || {}; var S = V4.S, C = V4.C, f2 = V4.f2, SEA = 600, W = 2208, H = W * 1210 / 2150, XN = -3300, XI = 3300 - W, yN = SEA - 0.852 * H, yI = SEA - 0.872 * H, g = S("g", null, parent);
    var n = function (u, v) { return [XN + u * W, yN + v * H]; }, i = function (u, v) { return [XI + u * W, yI + v * H]; };
    var dc = o.night ? ["#1D3449", "#182C41", "#142537", "#101E2E", "#0C1724"] : [C.sea[2], C.sea[3], C.sea[4], C.sea[5], C.sea[6]], sc = o.night ? ["#2C4A60", "#233E54"] : [C.sea[0], C.sea[1]];
    var deep = V4.deep(g, { x0: -3500, x1: 3500, y: SEA + 70, to: 3700, at: [0, 300, 720, 1200, 1660], colors: dc });
    var clip = "atl-" + st.ctx.id, cp = S("clipPath", { id: clip }, st.ctx.defs); S("rect", { x: -1960, y: 0, width: 3900, height: 3000 }, cp);
    var seaG = S("g", { "clip-path": "url(#" + clip + ")" }, g), sea = V4.sea(seaG, { x0: -2100, x1: 2100, y: SEA, rows: 2, step: 62, wl: 190, amp: 16, to: SEA + 210, colors: sc }), slot = S("g", null, seaG); seaG.insertBefore(slot, sea.rows[1]);
    S("image", { href: "assets/v4/coast-newfoundland.webp", x: XN, y: f2(yN), width: W, height: f2(H), preserveAspectRatio: "none" }, g);
    S("image", { href: "assets/v4/coast-ireland.webp", x: XI, y: f2(yI), width: W, height: f2(H), preserveAspectRatio: "none" }, g);
    var B = [[-2140, 590], [-2010, 560], [-1920, 572], [-1840, 620], [-1740, 760], [-1600, 1080], [-1440, 1520], [-1230, 2000], [-960, 2380], [-640, 2585], [-300, 2652], [0, 2640], [320, 2660], [660, 2596], [980, 2396], [1240, 2010], [1450, 1500], [1610, 1040], [1730, 740], [1810, 622], [1900, 572], [2010, 560], [2140, 574]], bc = V4.curve(B, 12);
    var und = function (a, b, c) { return V4.toD(bc.map(function (p, k) { var e = Math.min(1, Math.max(0, (Math.abs(p[0]) - 1500) / 520)); return [p[0], p[1] + a * (1 - e) + b * e]; })) + (a ? " L3500," + f2(590 + b) + " V3900 H-3500 V" + f2(600 + b) + " Z" : " L2140,3900 H-2140 Z"); };
    [-1, 1].forEach(function (k) { S("path", { d: k < 0 ? "M-3400,640 H-2000 L-1900,3900 H-3400 Z" : "M3400,640 H2000 L1900,3900 H3400 Z", fill: Kit.paperFill(st.svg, C.soil[1]) }, g); });
    V4.draw(g, [{ d: und(0, 0), fill: o.night ? "#4A5254" : "#C6B489", flat: true }, { d: und(46, 40).replace(/ L3500.*$/, " L2140,3900 H-2140 Z"), fill: o.night ? "#3B3F41" : "#A28560", flat: true }, { d: und(140, 96), fill: C.soil[1], flat: true }, { d: und(420, 330), fill: C.soil[2], flat: true }]);
    if (o.night) S("path", { d: "M-3500,560 H3500 V3900 H-3500 Z", fill: "#0E1A26", opacity: 0.34 }, g);
    var run = bc.filter(function (p) { return p[0] >= -1960 && p[0] <= 1960; }).map(function (p) { return [p[0], p[1] - 9]; });
    var pN = n(0.487, 0.535), pI = i(0.611, 0.425), left = V4.sag(pN, run[0], 26, 12), right = V4.sag(run[run.length - 1], pI, 26, 12);
    var cable = V4.path(left.concat(run, right));
    var floor = function (x) { var k = 0; while (k < bc.length - 2 && bc[k + 1][0] < x) k++; var a = bc[k], b = bc[k + 1]; return a[1] + (b[1] - a[1]) * (x - a[0]) / ((b[0] - a[0]) || 1); };
    var L0 = V4.path(left).L, api = { g: g, slot: slot, SEA: SEA, n: n, i: i, pN: pN, pI: pI, cable: cable, run: V4.path(run), L0: L0, floor: floor, sea: sea, y: sea.y,
      lenAt: function (x) { for (var q = 0; q < cable.pts.length; q++) if (cable.pts[q][0] >= x) return cable.acc[q]; return cable.L; },
      paint: function (t) { sea.paint(t); deep.paint(t); } };
    return api;
  };
  // a rowing boat that takes the end of the cable ashore; sg = 1: to the right, -1: to the left. paint(t, x, y, { s, o, r, row })
  var nb = 0;
  ATL.boat = function (st, parent, sg) {
    var S = V4.S, f2 = V4.f2, g = S("g", null, parent), b = S("g", { transform: "scale(" + sg + ",1)" }, g), id = "atl-bt" + (nb++) + "-" + st.ctx.id, cp = S("clipPath", { id: id }, st.ctx.defs); S("rect", { x: -73, y: -110, width: 140, height: 96 }, cp);
    S("image", { href: "assets/v4/sailors.webp", x: -72, y: -92, width: f2(1885 * 0.262), height: f2(573 * 0.262) }, S("g", { "clip-path": "url(#" + id + ")" }, b));
    var oars = [-34, 14].map(function (x) { var o = S("g", null, b); V4.draw(o, [{ d: "M0,0 L-34,40", stroke: "#8A6A44", sw: 5, flat: true }, { d: "M-31,34 l-13,18 l9,6 l12,-19 Z", fill: "#A9845A", flat: true }]); return [o, x]; });
    V4.draw(b, [{ d: "M-88,-24 L92,-30 L66,14 Q0,24 -64,14 Z", fill: "#7A5433" }, { d: "M-89,-25 L93,-31 L90,-20 L-86,-14 Z", fill: "#C9A36B", flat: true }]);
    return { g: g, paint: function (t, x, y, p) { V4.xf(g, x, y, { s: p.s, o: p.o, r: p.r }); oars.forEach(function (o) { o[0].setAttribute("transform", "translate(" + o[1] + ",-18) rotate(" + f2(p.row ? 24 * Math.sin(t * 17) : 10) + ")"); }); } };
  };
})();
