/* ep-008: the ice, the top of the mountain and what the drone needs. window.PEAK, load after h8/wild.js.
 *   PEAK.ice(parent, { x0, x1, y, rows, step, size, seed })   rows of ice blocks, far to near; .rows[i].g can be moved, .slot(node, i) puts something in front of row i; .paint(t, a) lets them rock a little
 *   PEAK.tower(parent, h)      one tall block of ice, its foot at 0, 0; .paint(crack 0..1)
 *   PEAK.ladder(parent, x0, x1, y)     PEAK.flags(parent, [[x, y], ..], { h, n, sag }).paint(t, wind)
 *   PEAK.summit(st, g, { x0, x1 })     the white top (y about 765 from x 760 to 1160) over a sea of clouds
 *   PEAK.tent(parent, w, colour)       PEAK.seat(parent, h)      PEAK.broom(parent, h)     PEAK.chip(parent, s).paint(t)
 *   PEAK.quad(parent, R).at().paint(turn, { v, a, b })   the drone from above: a / b light up the half that turns one way / the other way
 *   PEAK.carry(parent, W, { h })       the drone with a net on its line: .at(x, y, q).paint(turn, q).load("oxygen" | "trash" | null, L, degrees)
 *   PEAK.ghost(parent, W, colour)      a helicopter drawn in dashes, nose to the left     PEAK.crew(m, list)   heads behind the windows of a machine */
(function () {
  "use strict";
  var S = V4.S, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, xf = V4.xf, paper = H8.paper, lift = H8.lift, D2 = Math.PI / 180;
  var poly = function (P) { return "M" + P.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" L") + " Z"; }, face = function (g, P, c, x) { return S("path", Object.assign({ d: poly(P), fill: c }, x || {}), g); };
  var ROW = [["#EDF2F0", "#C6DCE3", "#A5C6D2"], ["#F3F5F1", "#B7D3DD", "#8DB5C4"], ["#F8F9F4", "#A6C9D6", "#76A5B8"], ["#FCFBF6", "#97BECD", "#6595AA"]]; // the snow on top, the front, the shady side

  // one lump of ice, its foot at 0, 0: a broken crystal with a cap of snow; F = how far its foot goes on below
  function block(parent, w, h, r, c, F) {
    var g = S("g", null, parent), v = function (m, d) { return m + d * (2 * r() - 1); }; F = F || 70; var P = [[-w / 2, F], [-w * v(0.45, 0.06), -h * v(0.42, 0.16)], [-w * v(0.24, 0.1), -h * v(0.84, 0.1)], [w * v(0.05, 0.14), -h * v(1, 0.06)], [w * v(0.31, 0.08), -h * v(0.78, 0.12)], [w * v(0.47, 0.05), -h * v(0.36, 0.16)], [w / 2, F]], Q = [[w * v(-0.04, 0.12), -h * v(0.6, 0.09)], [w * v(0.02, 0.14), -h * v(0.2, 0.1)], [w * v(0, 0.16), F]], m = c[1], n = c[2];
    face(g, [P[0], P[1], Q[1], Q[2]], paper(parent, m)); face(g, [P[1], P[2], Q[0], Q[1]], paper(parent, r() > 0.5 ? c[0] : m)); face(g, [Q[0], P[4], P[5], Q[1]], paper(parent, n)); face(g, [Q[1], P[5], P[6], Q[2]], paper(parent, n)); face(g, [P[2], P[3], P[4], Q[0]], paper(parent, c[0]));
    face(g, [P[1], Q[0], Q[1]], "#FFFFFF", { opacity: 0.22 }); face(g, [Q[1], P[5], P[6], Q[2]], "#2F5F78", { opacity: 0.16 }); if (r() > 0.5) face(g, [P[0], P[1], [-w * 0.2, -h * 0.05]], "#2F5F78", { opacity: 0.1 }); return g;
  }

  function ice(parent, o) {
    o = Object.assign({ x0: -500, x1: 2420, y: 620, rows: 4, step: 95, size: 210, seed: "ice", base: "#79A7BA", to: 1500 }, o || {}); var g = S("g", null, parent), rows = [], i;
    S("rect", { x: o.x0, y: o.y - 10, width: o.x1 - o.x0, height: o.to - o.y, fill: paper(parent, o.base) }, g);
    for (i = 0; i < o.rows; i++) {
      var r = Kit.rng(o.seed + i), q = S("g", { filter: lift(parent) }, g), k = o.size * (0.72 + 0.2 * i), c = ROW[Math.round(i * 3 / Math.max(1, o.rows - 1))], y = o.y + i * o.step, x = o.x0 - r() * 100, P = [];
      while (x < o.x1) { var w = k * (0.6 + 0.8 * r()), h = k * (0.42 + 0.85 * r() * r()), e = block(q, w * 1.3, h, r, c, i === o.rows - 1 ? 900 : 90); P.push([e, x + w / 2, y + 0.12 * k * (r() - 0.5), r() * 6.28]); xf(e, x + w / 2, P[P.length - 1][2]); x += w * 0.9; }
      rows.push({ g: q, P: P, y: y });
    }
    return { g: g, rows: rows, slot: function (n, i) { g.insertBefore(n, i + 1 < rows.length ? rows[i + 1].g : null); return n; }, paint: function (t, a) { a = a == null ? 0.7 : a; rows.forEach(function (w) { w.P.forEach(function (p) { xf(p[0], p[1], p[2] + 1.6 * a * Math.sin(t * 0.9 + p[3]), { r: a * 0.8 * Math.sin(t * 0.7 + p[3] * 2) }); }); }); return this; } };
  }

  function tower(parent, h) {
    var g = S("g", { filter: lift(parent) }, parent), u = h / 100, c = ROW[2], F = function (P, k, x) { return face(g, P.map(function (q) { return [q[0] * u, q[1] * u]; }), paper(parent, k), x); };
    F([[-30, 14], [-27, -40], [-33, -72], [-20, -92], [2, -84], [6, -40], [2, 14]], c[1]); F([[2, 14], [6, -40], [2, -84], [24, -90], [30, -58], [25, -30], [33, 14]], c[2]); F([[-20, -92], [-2, -103], [24, -90], [2, -84]], c[0]); F([[-33, -72], [-20, -92], [2, -84], [-10, -66]], "#D8E8EC"); F([[2, -84], [24, -90], [12, -52]], "#5E8FA5", { opacity: 0.5 });
    var ck = S("path", { d: "M" + [[-31, 3], [-19, -5], [-9, 4], [3, -6], [13, 3], [23, -5], [32, 2]].map(function (q) { return f2(q[0] * u) + "," + f2(q[1] * u); }).join(" L"), stroke: "#2F5468", "stroke-width": f2(2.6 * u), fill: "none", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": "0 2" }, g);
    return { g: g, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (v) { ck.setAttribute("stroke-dasharray", f2(Math.max(0, v)) + " 2"); op(ck, v > 0.01 ? 1 : 0); return this; } };
  }

  function ladder(parent, x0, x1, y) {
    var g = S("g", { filter: lift(parent) }, parent), d = "", n = Math.round((x1 - x0) / 46), i; for (i = 1; i < n; i++) d += "M" + f2(mix(x0, x1, i / n)) + "," + y + " l22,-24 "; S("path", { d: d, stroke: "#8E9BA3", "stroke-width": 8 }, g);
    S("path", { d: "M" + (x0 + 22) + "," + (y - 24) + " H" + (x1 + 22), stroke: "#AEB9BF", "stroke-width": 9, "stroke-linecap": "round" }, g); S("path", { d: "M" + x0 + "," + y + " H" + x1, stroke: "#D3DADD", "stroke-width": 13, "stroke-linecap": "round" }, g); return g;
  }

  function flags(parent, pts, o) {
    o = Object.assign({ h: 44, n: 9, sag: 40, col: ["#3F78A8", "#F4EFE2", "#C4472F", "#5E8F5A", "#E5B84B"] }, o || {}); var g = S("g", null, parent), Q = [], i, j;
    for (i = 0; i < pts.length - 1; i++) { var ln = S("path", { stroke: "#6B5B4A", "stroke-width": f2(Math.max(2.5, o.h * 0.07)), fill: "none" }, g), F = []; for (j = 0; j < o.n; j++) F.push(S("path", { fill: paper(parent, o.col[(j + i * 2) % 5]) }, g)); Q.push([pts[i], pts[i + 1], ln, F]); }
    return { g: g, paint: function (t, w) {
      w = w == null ? 1 : w; Q.forEach(function (s, k) {
        var a = s[0], b = s[1], sag = o.sag + 5 * Math.sin(t * 1.9 + k), P = function (u) { return [mix(a[0], b[0], u), mix(a[1], b[1], u) + 4 * sag * u * (1 - u)]; }, d = [], i; for (i = 0; i <= 16; i++) d.push(P(i / 16).map(f2).join(",")); s[2].setAttribute("d", "M" + d.join(" L"));
        s[3].forEach(function (f, j) { var p = P((j + 0.12) / o.n), q = P((j + 0.88) / o.n), h = o.h, v = w * h * (0.26 + 0.17 * Math.sin(t * 8.3 + j * 1.7 + k)), v2 = w * h * (0.26 + 0.17 * Math.sin(t * 8.3 + j * 1.7 + k + 0.9)), up = w * h * 0.1 * Math.sin(t * 9 + j);
          f.setAttribute("d", "M" + f2(p[0]) + "," + f2(p[1]) + " L" + f2(q[0]) + "," + f2(q[1]) + " Q" + f2(q[0] + v2 * 0.3) + "," + f2(q[1] + h * 0.5) + " " + f2(q[0] + v2) + "," + f2(q[1] + h * 0.95 + up) + " L" + f2(p[0] + v) + "," + f2(p[1] + h * 0.95 - up) + " Q" + f2(p[0] + v * 0.3) + "," + f2(p[1] + h * 0.5) + " " + f2(p[0]) + "," + f2(p[1]) + " Z"); }); }); return this; } };
  }

  // sharp mountains side by side: sunny side, shady side, snow
  function peaks(g, o, y, h, step, c, c2, snow, seed) {
    var r = Kit.rng(seed), x = o.x0 - step * r(), A = "", B = "", D = ""; while (x < o.x1 + step) {
      var w = step * (0.8 + 0.7 * r()), H = h * (0.6 + 0.65 * r()), p = x + w * (0.4 + 0.2 * r()), L = x - w * 0.3, R = x + w * 1.3, q = function (a, b) { return f2(p + a * w) + "," + f2(y - b * H); };
      A += "M" + f2(L) + "," + (y + 500) + " V" + y + " L" + q(0, 1) + " L" + q(0.07, 0.4) + " L" + q(-0.04, 0) + " V" + (y + 500) + " Z "; B += "M" + q(-0.04, 0) + " L" + q(0.07, 0.4) + " L" + q(0, 1) + " L" + f2(R) + "," + y + " V" + (y + 500) + " H" + f2(p - 0.04 * w) + " Z ";
      D += "M" + q(0, 1) + " L" + q(-0.2, 0.62) + " L" + q(-0.11, 0.6) + " L" + q(-0.05, 0.7) + " L" + q(0.03, 0.5) + " L" + q(0.1, 0.66) + " L" + q(0.2, 0.56) + " Z "; x += w * 0.86; }
    S("path", { d: A, fill: paper(g, c) }, g); S("path", { d: B, fill: paper(g, c2) }, g); S("path", { d: D, fill: snow }, g); return g;
  }

  function summit(st, g, o) {
    o = Object.assign({ x0: -500, x1: 2420 }, o || {}); PLACE.sky(st, g, "#EDF0E6", [["#D3E3E6", 740, 0.4], ["#A6C8D9", 540, 1.7], ["#76A5C5", 350, 3], ["#5188B0", 170, 4.2]], { x0: o.x0, x1: o.x1, top: o.top == null ? -300 : o.top });
    peaks(g, o, 930, 150, 250, "#B9CDD5", "#93AFBC", "#F3F6F2", "pk1"); PLACE.hill(g, o, 905, 24, "#F3F3EC", 0.8); peaks(g, o, 1010, 110, 330, "#A5BDC8", "#7F9FAF", "#F3F6F2", "pk2"); PLACE.hill(g, o, 985, 22, "#FAF9F2", 2.7);
    var m = S("g", { filter: lift(g) }, g); face(m, [[-700, 1500], [-100, 1120], [240, 1010], [470, 905], [640, 812], [760, 770], [960, 760], [1160, 766], [1290, 808], [1470, 915], [1730, 1030], [2050, 1150], [2700, 1500]], paper(g, "#F8F8F2"));
    face(m, [[1160, 766], [1290, 808], [1470, 915], [1730, 1030], [2050, 1150], [2700, 1500], [1500, 1500], [1330, 1120], [1220, 940]], paper(g, "#D6E4E9")); face(m, [[1290, 808], [1470, 915], [1730, 1030], [2050, 1150], [2700, 1500], [2000, 1500], [1640, 1160], [1420, 960]], paper(g, "#B6CFDA")); face(m, [[240, 1010], [470, 905], [640, 812], [700, 860], [560, 960], [330, 1090]], "#FFFFFF", { opacity: 0.7 });
    [[[560, 905], [645, 862], [725, 884], [690, 936], [608, 962]], [[415, 1012], [520, 962], [572, 1004], [480, 1064]], [[1250, 872], [1335, 890], [1362, 952], [1290, 942]], [[905, 966], [1012, 934], [1064, 988], [962, 1034]], [[1470, 1010], [1560, 1030], [1590, 1090], [1500, 1080]]].forEach(function (P, i) { face(m, P, paper(g, i % 2 ? "#57504B" : "#6F665F")); face(m, [P[0], P[1], [(P[0][0] + P[2][0]) / 2, (P[0][1] + P[2][1]) / 2]], "#8C827A", { opacity: 0.6 }); }); return g;
  }

  function tent(parent, w, c) {
    var g = S("g", { filter: lift(parent) }, parent), u = w / 100, d = function (s) { return s.replace(/-?\d+(\.\d+)?/g, function (n) { return f2(+n * u); }); };
    S("path", { d: d("M-50,0 C-46,-32 -24,-52 0,-54 C24,-52 46,-32 50,0 Z"), fill: paper(parent, c || "#F0B23C") }, g); S("path", { d: d("M0,-54 C24,-52 46,-32 50,0 H16 C16,-22 10,-42 0,-54 Z"), fill: "#A9701A", opacity: 0.28 }, g); S("path", { d: d("M-34,0 C-30,-20 -20,-34 -10,-40 C-6,-28 -4,-14 -4,0 Z"), fill: "#4B4038" }, g); S("path", { d: d("M0,-54 C-14,-40 -24,-20 -26,0 M0,-54 C10,-42 16,-22 16,0"), stroke: "#8A5F20", "stroke-width": f2(1.4 * u), fill: "none", opacity: 0.6 }, g); return g;
  }

  function seat(parent, h) {
    var g = S("g", null, parent), u = h / 100, k = S("g", { transform: "scale(" + f2(u * 100) / 100 + ")" }, g); S("path", { d: "M-26,-2 L-20,-34 M24,-2 L18,-34 M-34,-2 H-14 M12,-2 H34", stroke: "#8E9BA3", "stroke-width": 5, "stroke-linecap": "round", fill: "none" }, k);
    S("path", { d: "M-40,-98 Q-41,-106 -31,-106 H-24 Q-16,-106 -15,-98 L-9,-44 H-34 Z", fill: paper(parent, "#8E4B3A"), filter: lift(parent) }, k); S("path", { d: "M-36,-48 H26 Q36,-48 36,-40 V-36 Q36,-30 28,-30 H-30 Q-37,-30 -36,-38 Z", fill: paper(parent, "#A65B45"), filter: lift(parent) }, k); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  function broom(parent, h) {
    var g = S("g", null, parent), u = h / 100, d = function (s) { return s.replace(/-?\d+(\.\d+)?/g, function (n) { return f2(+n * u); }); }; S("path", { d: d("M0,0 V-72"), stroke: "#B98A45", "stroke-width": f2(2.8 * u), "stroke-linecap": "round", filter: null }, g);
    S("path", { d: d("M-5,-71 H5 L15,-99 Q8,-103 0,-101 Q-8,-103 -15,-99 Z"), fill: paper(parent, "#DDB765"), filter: lift(parent) }, g); S("path", { d: d("M-3,-74 L-9,-99 M-1,-74 L-3,-100 M1,-74 L3,-100 M3,-74 L9,-99"), stroke: "#B08A3E", "stroke-width": f2(0.8 * u), fill: "none" }, g); S("path", { d: d("M-5.6,-76 H5.6 L5,-70 H-5 Z"), fill: "#B5502F" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  function chip(parent, s) {
    var g = S("g", null, parent), d = "", i; for (i = -2; i <= 2; i++) d += "M" + f2(i * 0.17 * s) + "," + f2(-0.62 * s) + " V" + f2(0.62 * s) + " M" + f2(-0.62 * s) + "," + f2(i * 0.17 * s) + " H" + f2(0.62 * s) + " "; S("path", { d: d, stroke: "#D9B25F", "stroke-width": f2(0.06 * s) }, g); S("path", { d: V4.rr(-0.5 * s, -0.5 * s, s, s, 0.08 * s), fill: paper(parent, "#2E4A43"), filter: lift(parent) }, g); S("path", { d: V4.rr(-0.33 * s, -0.33 * s, 0.66 * s, 0.66 * s, 0.05 * s), fill: "#3F665C" }, g);
    var l = S("circle", { r: f2(0.13 * s), fill: "#F7C558" }, g), h = S("circle", { r: f2(0.24 * s), fill: "#F7C558" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (t, k) { var b = 0.5 + 0.5 * Math.sin(t * (k || 26)); op(l, 0.35 + 0.65 * b); op(h, 0.35 * b); return this; } };
  }

  function quad(parent, R) {
    var g = S("g", null, parent), bd = S("g", null, g), k = Math.SQRT1_2 * R, A = [[-1, -1, 1], [1, -1, -1], [1, 1, 1], [-1, 1, -1]], hi = A.map(function (a) { return S("circle", { cx: f2(a[0] * k), cy: f2(a[1] * k), r: f2(0.56 * R), fill: a[2] > 0 ? "#F4C95D" : "#5C8DB5", opacity: 0 }, bd); });
    S("path", { d: A.map(function (a) { return "M" + f2(a[0] * 0.16 * R) + "," + f2(a[1] * 0.16 * R) + " L" + f2(a[0] * k) + "," + f2(a[1] * k); }).join(" "), stroke: "#4B565F", "stroke-width": f2(0.085 * R), "stroke-linecap": "round", filter: lift(parent) }, bd); var b = 0.3 * R, c = 0.13 * R, oct = function (z, y) { return poly([[-z + y, -z], [z - y, -z], [z, -z + y], [z, z - y], [z - y, z], [-z + y, z], [-z, z - y], [-z, -z + y]]); };
    S("path", { d: oct(b, c), fill: paper(parent, "#5A6670"), filter: lift(parent) }, bd); S("path", { d: oct(b * 0.62, c * 0.6), fill: paper(parent, "#7C8993") }, bd);
    var ro = A.map(function (a) { var q = S("g", { transform: "translate(" + f2(a[0] * k) + "," + f2(a[1] * k) + ")" }, bd); S("circle", { r: f2(0.075 * R), fill: "#2E373E" }, q); return H8.rotor(q, { R: 0.47 * R, n: 2, k: 1, w: 0.06 * R, pitch: 4, color: "#39434A", under: "#39434A", hub: 0.05 * R, hubColor: "#20272C", disk: 0.3, diskColor: "#A9BAC4", dir: a[2] }); });
    var ar = A.map(function (a) { var q = S("g", { transform: "translate(" + f2(a[0] * k) + "," + f2(a[1] * k) + ")" }, bd), P = [], i; for (i = 0; i <= 60; i++) { var w = (-150 + a[2] * i * 4.2) * D2; P.push([0.6 * R * Math.cos(w), 0.6 * R * Math.sin(w)]); } return { g: q, b: H8.bow(q, P, { w: 0.05 * R, color: a[2] > 0 ? "#D9912A" : "#2E6A9E" }) }; });
    return { g: g, R: R, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (turn, q) { q = q || {}; ro.forEach(function (r) { r.paint(turn, { v: q.v == null ? 1 : q.v, cone: 0, droop: 0 }); }); A.forEach(function (a, i) { var u = (a[2] > 0 ? q.a : q.b) || 0; hi[i].setAttribute("opacity", f2(0.5 * clamp(u * 2, 0, 1))); ar[i].b.draw(u); }); return this; } };
  }

  function carry(parent, W, o) {
    o = Object.assign({ h: 0.62 }, o || {}); var ln = S("path", { stroke: "#2F3437", "stroke-width": f2(Math.max(3, W * 0.008)), fill: "none", "stroke-linecap": "round" }, parent), N = { oxygen: V4.pic(parent, "net-oxygen", { h: W * o.h, ax: 0.5, ay: 0.02, shadow: true }), trash: V4.pic(parent, "net-trash", { h: W * o.h, ax: 0.5, ay: 0.03, shadow: true }) }, m = H8.machine(parent, "drone", { w: W, ax: 0.5, ay: 0.5 });
    return { m: m, W: W, h: W * o.h, at: function (x, y, q) { m.at(x, y, q); return this; }, paint: function (turn, q) { m.paint(turn, q || { v: 2.6 }); return this; }, start: function () { return m.on([0.5, 0.58]); }, load: function (kind, L, deg, a) {
      var s = this.start(), w = (deg || 0) * D2, x = s[0] + L * Math.sin(w), y = s[1] + L * Math.cos(w); a = a == null ? 1 : a; op(ln, kind === false ? 0 : a); ln.setAttribute("d", "M" + f2(s[0]) + "," + f2(s[1]) + " L" + f2(x) + "," + f2(y)); ["oxygen", "trash"].forEach(function (k) { N[k].at(x, y, { r: -(deg || 0), o: k === kind ? a : 0 }); }); return [x, y]; } };
  }

  function ghost(parent, W, color) {
    var g = S("g", null, parent), u = W / 100, d = "M-42,6 C-44,-4 -34,-16 -20,-18 H2 C10,-18 14,-12 18,-8 L56,-6 L61,-18 L65,-18 L63,2 L20,6 C14,14 4,16 -8,16 H-28 C-36,16 -41,12 -42,6 Z M-8,-18 V-26 M-58,-26 H44 M-36,27 H12 M-22,16 L-26,27 M0,16 L2,27".replace(/-?\d+(\.\d+)?/g, function (n) { return f2(+n * u); });
    S("path", { d: d, stroke: color || H8.RED, "stroke-width": f2(Math.max(5, 2.6 * u)), "stroke-dasharray": f2(4.4 * u) + " " + f2(4.6 * u), "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  // heads from our own pictures behind the windows: [[u0, v0, u1, v1, picture, u of the face, v of the face, height of the whole picture, mirrored], ..]
  function crew(m, list) {
    var st = V4.stageOf(m.g), g = S("g", null, m.front); list.forEach(function (q, i) {
      var a = m.pt([q[0], q[1]]), b = m.pt([q[2], q[3]]), id = "cw" + st.ctx.id + "-" + (crew.n = (crew.n || 0) + 1); S("path", { d: V4.rr(a[0], a[1], b[0] - a[0], b[1] - a[1], (b[0] - a[0]) * 0.12) }, S("clipPath", { id: id }, st.ctx.defs)); var c = S("g", { "clip-path": "url(#" + id + ")" }, g); S("rect", { x: a[0], y: a[1], width: b[0] - a[0], height: b[1] - a[1], fill: "#B9D0DA" }, c);
      V4.pic(c, q[4], { h: q[7], ax: q[5], ay: q[6], flip: !!q[8] }).at((a[0] + b[0]) / 2, mix(a[1], b[1], 0.56)); }); return g;
  }
  // a soft line through the points (for H8.bow)
  function curve(P, n) { var R = [], i, j, m = P.length - 1; n = n || 8; for (i = 0; i < m; i++) { var a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(m, i + 2)]; for (j = 0; j < n; j++) { var u = j / n, q = [0, 1].map(function (k) { return 0.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u * u * u); }); R.push(q); } } R.push(P[m]); return R; }
  window.PEAK = { curve: curve, ice: ice, tower: tower, ladder: ladder, flags: flags, peaks: peaks, summit: summit, tent: tent, seat: seat, broom: broom, chip: chip, quad: quad, carry: carry, ghost: ghost, crew: crew };
})();
