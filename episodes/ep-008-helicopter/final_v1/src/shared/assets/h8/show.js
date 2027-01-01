/* ep-008: drawings that explain. window.SHOW, load after h8/places.js.
 *   SHOW.cubes(parent, s, [[x, y, z], ..]).at().paint({ yaw, pitch, o: [..], up: [..], hot: [..] })   building blocks; pitch 0 = from the side, 90 = from above
 *   SHOW.top(parent, R).at().paint(turn, { v, body: degrees, tail: 0..1 })    a helicopter from above, nose to the left; 0, 0 = its mast
 *   SHOW.weight(parent, h)          an iron weight, its foot at 0, 0
 *   SHOW.flapper(parent, w)         Leonardo's machine with flapping wings
 *   SHOW.dream(parent, h)           the machine a boy wants: a chair under turning blades; 0, 0 = its foot
 *   SHOW.badge(parent, r, kind)     a round picture: "blades", "engine", "you", "motor"; .paint({ s, o, x: the red cross 0..1, dim }) */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, paper = H8.paper, lift = H8.lift, D2 = Math.PI / 180;
  var hex = function (c) { return [1, 3, 5].map(function (i) { return parseInt(c.substr(i, 2), 16); }); }, blend = function (a, b, u) { a = hex(a); b = hex(b); return "rgb(" + a.map(function (x, i) { return Math.round(mix(x, b[i], u)); }).join(",") + ")"; };

  function cubes(parent, s, list, o) {
    o = Object.assign({ top: "#E8B981", left: "#D99E63", right: "#B87440", edge: "#F4DFBE", gap: 0.045 }, o || {}); var g = S("g", null, parent), h = (1 - o.gap) / 2;
    var q = list.map(function () { var c = S("g", null, g); return { g: c, f: [0, 1, 2, 3, 4].map(function () { return S("path", { "stroke-linejoin": "round", "stroke-width": 1.6 }, c); }) }; }), N = [[1, 0], [0, 1], [-1, 0], [0, -1]];
    return { g: g, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (p) {
      var cy = Math.cos(p.yaw * D2), sy = Math.sin(p.yaw * D2), ct = Math.cos(p.pitch * D2), st = Math.sin(p.pitch * D2), P = function (x, y, z) { var X = x * cy - y * sy, D = x * sy + y * cy; return f2(X * s) + "," + f2((D * st - z * ct) * s); };
      var ord = list.map(function (c, i) { return [i, (c[0] * sy + c[1] * cy) * ct + (c[2] + (p.up && p.up[i] || 0)) * st]; }).sort(function (a, b) { return a[1] - b[1]; });
      ord.forEach(function (e) { var i = e[0], c = list[i], z = c[2] + (p.up && p.up[i] || 0), a = p.o ? p.o[i] : 1, w = p.hot ? p.hot[i] : 0, x = c[0], y = c[1], k = q[i]; op(k.g, a); if (a <= 0.004) return; g.appendChild(k.g);
        N.forEach(function (n, j) { var see = n[0] * sy + n[1] * cy > 0.01 && ct > 0.01, f = k.f[j]; op(f, see ? 1 : 0); if (!see) return; var X = n[0] * cy - n[1] * sy, col = blend(X > 0 ? o.right : o.left, "#FFFFFF", 0.5 * w), t = [-n[1], n[0]]; f.setAttribute("fill", col); f.setAttribute("stroke", col);
          f.setAttribute("d", "M" + P(x + n[0] * h - t[0] * h, y + n[1] * h - t[1] * h, z - h) + " L" + P(x + n[0] * h + t[0] * h, y + n[1] * h + t[1] * h, z - h) + " L" + P(x + n[0] * h + t[0] * h, y + n[1] * h + t[1] * h, z + h) + " L" + P(x + n[0] * h - t[0] * h, y + n[1] * h - t[1] * h, z + h) + " Z"); });
        var T = k.f[4], ct2 = blend(o.top, "#FFFFFF", 0.6 * w); T.setAttribute("fill", ct2); T.setAttribute("stroke", ct2); T.setAttribute("d", "M" + P(x - h, y - h, z + h) + " L" + P(x + h, y - h, z + h) + " L" + P(x + h, y + h, z + h) + " L" + P(x - h, y + h, z + h) + " Z"); });
      return this; } };
  }

  function top(parent, R, o) {
    o = Object.assign({ body: "#8C99A1", glass: "#CFE3EC", disk: "#CDDFE9" }, o || {}); var g = S("g", null, parent), dk = S("circle", { r: R * 1.04, fill: o.disk, opacity: 0.75 }, g), bd = S("g", null, g);
    S("path", { d: "M" + 0.5 * R + "," + -0.085 * R + " L" + 2.22 * R + "," + -0.035 * R + " V" + 0.035 * R + " L" + 0.5 * R + "," + 0.085 * R + " Z", fill: paper(parent, "#7D8A92"), filter: lift(parent) }, bd);
    S("path", { d: "M" + -0.82 * R + ",0 C" + -0.8 * R + "," + -0.2 * R + " " + -0.5 * R + "," + -0.27 * R + " " + -0.2 * R + "," + -0.27 * R + " C" + 0.2 * R + "," + -0.27 * R + " " + 0.46 * R + "," + -0.16 * R + " " + 0.72 * R + "," + -0.07 * R + " V" + 0.07 * R + " C" + 0.46 * R + "," + 0.16 * R + " " + 0.2 * R + "," + 0.27 * R + " " + -0.2 * R + "," + 0.27 * R + " C" + -0.5 * R + "," + 0.27 * R + " " + -0.8 * R + "," + 0.2 * R + " " + -0.82 * R + ",0 Z", fill: paper(parent, o.body), filter: lift(parent) }, bd);
    S("path", { d: "M" + -0.76 * R + ",0 C" + -0.74 * R + "," + -0.16 * R + " " + -0.52 * R + "," + -0.21 * R + " " + -0.36 * R + "," + -0.21 * R + " V" + 0.21 * R + " C" + -0.52 * R + "," + 0.21 * R + " " + -0.74 * R + "," + 0.16 * R + " " + -0.76 * R + ",0 Z", fill: paper(parent, o.glass) }, bd); S("path", { d: "M" + -0.77 * R + ",0 H" + -0.36 * R, stroke: o.body, "stroke-width": f2(R * 0.025) }, bd);
    var tl = S("g", { transform: "translate(" + f2(2.18 * R) + ",0)" }, bd), hub = S("rect", { x: f2(-0.03 * R), y: f2(-0.05 * R), width: f2(0.1 * R), height: f2(0.1 * R), fill: "#4B565E" }, tl), bar = S("rect", { x: f2(0.045 * R), y: f2(-0.27 * R), width: f2(0.05 * R), height: f2(0.54 * R), rx: f2(0.02 * R), fill: "#414C55", filter: lift(parent) }, tl);
    var ro = H8.rotor(g, { R: R, n: 3, k: 1, w: R * 0.085, pitch: 4, color: "#48535B", under: "#48535B", hub: R * 0.075, hubColor: "#39434A", disk: 0.35, diskColor: "#8FA3AE", dir: -1 });
    return { g: g, body: bd, tail: tl, R: R, tip: function (deg) { var a = deg * D2; return [2.24 * R * Math.cos(a), 2.24 * R * Math.sin(a)]; }, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (turn, q) {
      q = q || {}; ro.paint(turn, { v: q.v || 0, cone: 0, droop: 0 }); bd.setAttribute("transform", "rotate(" + f2(q.body || 0) + ")"); var u = q.tail == null ? 1 : q.tail; op(tl, u > 0.01 ? 1 : 0); var l = 0.27 * R * Math.max(0.12, Math.abs(Math.cos(turn * 11))) * (u < 1 ? V4.E.back(u) : 1); if (!q.v) l = 0.27 * R * (u < 1 ? V4.E.back(u) : 1); bar.setAttribute("y", f2(-l)); bar.setAttribute("height", f2(2 * l)); return this; } };
  }

  function weight(parent, h, o) {
    o = o || {}; var g = S("g", null, parent), w = h * 0.86; S("path", { d: "M" + -0.17 * h + "," + -0.7 * h + " C" + -0.24 * h + "," + -1.05 * h + " " + 0.24 * h + "," + -1.05 * h + " " + 0.17 * h + "," + -0.7 * h, stroke: "#3E4850", "stroke-width": f2(h * 0.09), fill: "none" }, g);
    S("path", { d: "M" + -w * 0.36 + "," + -0.7 * h + " Q" + -w * 0.36 + "," + -0.74 * h + " " + -w * 0.31 + "," + -0.74 * h + " H" + w * 0.31 + " Q" + w * 0.36 + "," + -0.74 * h + " " + w * 0.36 + "," + -0.7 * h + " L" + w * 0.5 + "," + -0.04 * h + " Q" + w * 0.5 + ",0 " + w * 0.45 + ",0 H" + -w * 0.45 + " Q" + -w * 0.5 + ",0 " + -w * 0.5 + "," + -0.04 * h + " Z", fill: paper(parent, o.color || "#4B565E"), filter: lift(parent) }, g);
    return { g: g, at: function (x, y, p) { xf(g, x, y, p); return this; } };
  }

  function flapper(parent, w) {
    var g = S("g", null, parent), wing = function (s) {
      var h = S("g", null, g), q = S("g", { transform: "scale(" + s + ",1)" }, h), p = function (a) { return a.map(function (e) { return f2(e[0] * w) + "," + f2(e[1] * w); }).join(" "); };
      S("path", { d: "M" + p([[0.02, 0]]) + " C" + p([[0.12, -0.19], [0.36, -0.25], [0.52, -0.09]]) + " C" + p([[0.45, -0.07], [0.42, 0], [0.41, 0.05]]) + " C" + p([[0.34, -0.01], [0.29, 0.01], [0.26, 0.08]]) + " C" + p([[0.19, 0.01], [0.1, 0.01], [0.02, 0.07]]) + " Z", fill: paper(parent, "#EBDAB2"), filter: lift(parent) }, q);
      S("path", { d: "M" + p([[0.02, 0]]) + " C" + p([[0.12, -0.19], [0.36, -0.25], [0.52, -0.09]]) + " M" + p([[0.12, -0.125]]) + " L" + p([[0.26, 0.08]]) + " M" + p([[0.27, -0.183]]) + " L" + p([[0.41, 0.05]]), stroke: "#8A5F3E", "stroke-width": f2(w * 0.013), fill: "none", "stroke-linecap": "round" }, q); return h; };
    var L = wing(-1), R = wing(1); S("path", { d: "M" + -0.035 * w + "," + -0.05 * w + " C" + -0.05 * w + "," + 0.05 * w + " " + -0.03 * w + "," + 0.16 * w + " 0," + 0.2 * w + " C" + 0.03 * w + "," + 0.16 * w + " " + 0.05 * w + "," + 0.05 * w + " " + 0.035 * w + "," + -0.05 * w + " Z", fill: paper(parent, "#9A6B45"), filter: lift(parent) }, g);
    return { g: g, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (t) { var a = 20 * Math.sin(t * 5.2) - 4; L.setAttribute("transform", "rotate(" + f2(a) + ")"); R.setAttribute("transform", "rotate(" + f2(-a) + ")"); return this; } };
  }

  function dream(parent, h) {
    var g = S("g", null, parent), bk = S("g", null, g), m = S("g", null, g), fr = S("g", { transform: "translate(0," + -h + ")" }, g), W = function (d, c, w) { S("path", { d: d, stroke: c, "stroke-width": f2(w), fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, m); }, u = h / 100;
    W("M0," + -98 * u + " V" + -76 * u, "#6D777E", 2.6 * u); W("M" + -27 * u + "," + -6 * u + " L" + -17 * u + "," + -76 * u + " H" + 17 * u + " L" + 27 * u + "," + -6 * u + " M" + -24.5 * u + "," + -22 * u + " H" + 24.5 * u, "#B98A45", 3 * u); W("M" + -40 * u + "," + -3 * u + " H" + 36 * u + " Q" + 42 * u + "," + -3 * u + " " + 44 * u + "," + -9 * u, "#8A5F3E", 3.4 * u);
    S("path", { d: "M" + -13 * u + "," + -58 * u + " H" + -7 * u + " V" + -34 * u + " H" + 15 * u + " V" + -28 * u + " H" + -13 * u + " Z", fill: paper(parent, "#B5502F"), filter: lift(parent) }, m); W("M" + -10 * u + "," + -28 * u + " V" + -22 * u + " M" + 12 * u + "," + -28 * u + " V" + -22 * u, "#7A3A24", 2.6 * u);
    var ro = H8.rotor(fr, { R: 64 * u, n: 2, k: 0.15, w: 9 * u, shape: "paddle", pitch: 13, twist: 10, color: "#EBCF93", under: "#D6B272", hub: 2.4 * u, back: S("g", { transform: "translate(0," + -h + ")" }, bk), disk: 0.24, diskColor: "#F3DFAE" });
    return { g: g, at: function (x, y, p) { xf(g, x, y, p); return this; }, paint: function (turn, v) { ro.paint(turn, { v: v == null ? 2 : v }); return this; } };
  }

  function badge(parent, r, kind, o) {
    o = o || {}; var g = S("g", null, parent), st = V4.stageOf(parent), id = "h8b-" + st.ctx.id + "-" + (badge.n = (badge.n || 0) + 1), u = r / 100; S("circle", { r: f2(r + 9), fill: paper(parent, "#FBF6E8"), filter: lift(parent) }, g); S("circle", { r: f2(r), fill: paper(parent, "#D3E3EA") }, g); S("circle", { r: f2(r) }, S("clipPath", { id: id }, st.ctx.defs)); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), ro = null, fl = null, P = function (d, f, x) { return S("path", Object.assign({ d: d, fill: f }, x || {}), c); };
    var sc = S("g", { transform: "scale(" + f2(u * 100) / 100 + ")" }, c), D = function (d, f, x) { return S("path", Object.assign({ d: d, fill: f, "stroke-linejoin": "round" }, x || {}), sc); };
    if (kind === "blades") { D("M-26,20 H26 L18,52 H-18 Z", paper(parent, "#8A979F")); D("M-5,-22 H5 V22 H-5 Z", "#5B666E"); ro = H8.rotor(S("g", { transform: "translate(0,-24)" }, sc), { R: 78, n: 2, k: 0.16, w: 17, pitch: 12, color: "#5B666E", under: "#434D55", hub: 8, disk: 0.25, diskColor: "#8FA3AE" }); }
    if (kind === "engine") { D("M-46,-6 H30 V46 H-46 Z", paper(parent, "#7F8C94")); D("M-38,-40 H-22 V-6 H-38 Z M-14,-40 H2 V-6 H-14 Z M10,-40 H26 V-6 H10 Z", paper(parent, "#93A0A8")); D("M30,8 H58 V32 H30 Z", "#5B666E"); D("M-42,-34 H-18 V-28 H-42 Z M-18,-34 H6 V-28 H-18 Z M6,-34 H30 V-28 H6 Z M-42,-22 H30 V-16 H-42 Z", "#6E7B83"); fl = S("g", { transform: "translate(-8,38)" }, sc); S("path", { d: "M0,0 C-22,-4 -20,-24 -8,-38 C-6,-28 2,-30 2,-46 C16,-34 24,-6 0,0 Z", fill: "#E8833A" }, fl); S("path", { d: "M0,0 C-10,-2 -8,-14 0,-22 C8,-14 12,-3 0,0 Z", fill: "#F7C558" }, fl); }
    if (kind === "motor") { D("M-34,-30 H22 V34 H-34 Z", paper(parent, "#C88A3C")); D("M-26,-30 V34 M-14,-30 V34 M-2,-30 V34 M10,-30 V34", "none", { stroke: "#9A6424", "stroke-width": 5 }); D("M-44,-22 H-34 V26 H-44 Z M22,-22 H32 V26 H22 Z", "#6E7B83"); D("M32,-6 H60 V10 H32 Z", "#4B565E"); D("M-6,-70 L-22,-44 H-8 L-14,-24 L12,-54 H-2 L8,-70 Z", "#F4C95D"); }
    if (kind === "you") { var im = V4.pic(sc, "mask-kid", { w: 250, ax: 0.52, ay: 0.21 }); im.at(0, 6); }
    var X = GPS.cross(g, r * 0.72); return { g: g, r: r, at: function (x, y, p) { this.x = x; this.y = y; xf(g, x, y, p); return this; }, paint: function (t, q) { q = q || {}; if (ro) ro.paint(t * (q.v == null ? 1.2 : q.v), { v: q.v == null ? 1.2 : q.v }); if (fl) { var f = (q.fire == null ? 1 : q.fire) * (1 + 0.09 * Math.sin(t * 17) + 0.06 * Math.sin(t * 29)); fl.setAttribute("transform", "translate(-8,38) scale(" + f2(Math.max(0.01, f)) + ")"); } op(c, q.dim == null ? 1 : 1 - 0.6 * q.dim); X.at(0, 0, { u: q.x || 0 }); return this; } };
  }
  window.SHOW = { cubes: cubes, top: top, weight: weight, flapper: flapper, dream: dream, badge: badge, blend: blend };
})();
