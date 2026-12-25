/* c7 helpers: chapter-local paper cutouts in the kit's style (Grenada flag, Poivre cameo, pots, cups, bags...).
 * Every piece is a texture-filled paper sheet with the kit's "piece" filter; the whole object sits on a "lift" shadow.
 * Load after assets/kit/kit.js. Global: window.C8. */
(function () {
  "use strict";
  if (window.C8) return;
  var NS = "http://www.w3.org/2000/svg";
  function S(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function f2(n) { return Math.round(n * 100) / 100; }
  function col(c) { return Kit.tok(c) || c; }

  // same piece grammar as the kit's cutouts: {d|circle|ellipse|text|group, fill, stroke, sw, flat, opacity, transform, name}
  function art(parent, pieces) {
    pieces.forEach(function (p) {
      if (p.group) {
        var gg = S("g", { transform: p.transform, filter: p.flat ? null : Kit.filter(parent, "piece"), opacity: p.opacity }, parent);
        art(gg, p.group.map(function (q) { return Object.assign({ flat: true }, q); }));
        if (p.name) { parent.__parts = parent.__parts || {}; parent.__parts[p.name] = gg; }
        return;
      }
      var a = { fill: p.fill ? (p.solid ? col(p.fill) : Kit.paperFill(parent, col(p.fill))) : "none", transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(parent, "piece") }, e;
      if (p.stroke) { a.stroke = col(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round"; if (p.dash) a["stroke-dasharray"] = p.dash; }
      if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; e = S("circle", a, parent); }
      else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; e = S("ellipse", a, parent); }
      else if (p.text != null) {
        a.x = p.x || 0; a.y = p.y || 0; a["text-anchor"] = p.anchor || "middle"; a["font-family"] = p.font || "Newsreader"; a["font-size"] = p.size || 40;
        a["font-weight"] = p.weight || 600; if (p.italic) a["font-style"] = "italic"; if (p.tracking) a["letter-spacing"] = p.tracking;
        a.fill = col(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
      } else { a.d = p.d; e = S("path", a, parent); }
      if (p.name) { parent.__parts = parent.__parts || {}; parent.__parts[p.name] = e; }
    });
  }
  // a cutout object compatible with Kit.place / Kit.wobble / Kit.dim
  function obj(parent, pieces, o) {
    o = o || {};
    var x = o.x || 0, y = o.y || 0, sc = o.scale != null ? o.scale : (o.size ? o.size / 200 : 1), rot = o.rotate || 0;
    var outer = S("g", { class: "c7-cutout", transform: "translate(" + x + "," + y + ") rotate(" + rot + ") scale(" + sc + ")" }, parent);
    if (o.id) outer.id = o.id;
    var body = S("g", null, outer), wob = S("g", null, body);
    var a = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    art(a, pieces);
    var ob = { el: outer, body: body, wob: wob, art: a, parts: a.__parts || {}, x: x, y: y, scale: sc,
      place: function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; },
      wobble: function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; },
      out: function (tl, t, dur) { tl.to(body, { opacity: 0, duration: dur || 0.3, ease: "power1.inOut" }, t); return ob; },
      setPose: function (px, py, ang, flip) { ob.x = px; ob.y = py; outer.setAttribute("transform", "translate(" + f2(px) + "," + f2(py) + ") rotate(" + f2(ang || 0) + ") scale(" + f2(sc * (flip || 1)) + "," + f2(sc) + ")"); } };
    return ob;
  }

  function star(cx, cy, R, rr) {
    var pts = [], r = rr || R * 0.4;
    for (var i = 0; i < 10; i++) { var a = (-90 + i * 36) * Math.PI / 180, q = i % 2 ? r : R; pts.push((i ? "L" : "M") + f2(cx + Math.cos(a) * q) + "," + f2(cy + Math.sin(a) * q)); }
    return pts.join("") + "Z";
  }

  // ---------------------------------------------------------------- pieces
  var P = {};
  // Grenada (adopted 1974): red border with 3 + 3 yellow stars, diagonals make yellow (top/bottom) and green
  // (hoist/fly) triangles, a red disc with a yellow star in the centre, a nutmeg in the hoist triangle. 5:3.
  P.grenadaFlag = function (o) {
    o = o || {};
    var W = 600, H = 360, b = 52, x0 = -W / 2 + b, x1 = W / 2 - b, y0 = -H / 2 + b, y1 = H / 2 - b;
    var red = o.red || "#C4362B", yel = o.yellow || "#EDC33F", grn = o.green || "#2C6E4C";
    var out = [
      { d: "M" + (-W / 2) + "," + (-H / 2) + " H" + (W / 2) + " V" + (H / 2) + " H" + (-W / 2) + "Z", fill: red },
      { d: "M" + x0 + "," + y0 + " L" + x1 + "," + y0 + " L0,0Z", fill: yel, flat: true },
      { d: "M" + x0 + "," + y1 + " L" + x1 + "," + y1 + " L0,0Z", fill: yel, flat: true },
      { d: "M" + x0 + "," + y0 + " L" + x0 + "," + y1 + " L0,0Z", fill: grn, flat: true, name: "hoist" },
      { d: "M" + x1 + "," + y0 + " L" + x1 + "," + y1 + " L0,0Z", fill: grn, flat: true },
      { circle: [0, 0, 60], fill: red },
      { d: star(0, 0, 46, 18), fill: yel, flat: true }
    ];
    var stars = [];
    [-150, 0, 150].forEach(function (sx) { stars.push({ d: star(sx, -H / 2 + b / 2 + 1, 20, 8), fill: yel, solid: true }); stars.push({ d: star(sx, H / 2 - b / 2 + 1, 20, 8), fill: yel, solid: true }); });
    out.push({ group: stars, flat: true });
    // the nutmeg: a yellow split pod with the red mace showing, tilted, in the hoist triangle
    var nx = -180, ny = 4;
    out.push({ group: [
      { d: "M0,-46 C24,-46 36,-20 36,4 C36,30 20,48 0,48 C-22,48 -36,30 -36,4 C-36,-20 -24,-46 0,-46Z", fill: yel },
      { d: "M2,-34 C18,-26 22,0 18,18 C14,34 6,40 0,40 C-10,30 -16,10 -14,-8 C-12,-22 -6,-32 2,-34Z", fill: red },
      { d: "M-2,-26 C6,-12 6,10 0,32 M-10,-10 C-2,-4 8,-6 14,-12 M-12,12 C-4,18 8,16 16,10", stroke: yel, sw: 3, flat: true },
      { d: "M0,-46 C2,-56 6,-60 12,-64", stroke: yel, sw: 4, flat: true }
    ], transform: "translate(" + nx + "," + ny + ") rotate(-28)", name: "nutmeg" });
    return out;
  };
  P.grenadaNut = { x: -180, y: 4 };

  // Pierre Poivre: a profile silhouette in a tricorn on an oval cameo
  P.poivre = function () {
    return [
      { ellipse: [0, 0, 92, 116], fill: "ochre" },
      { ellipse: [0, 0, 82, 106], fill: "ivory" },
      { group: [
        { d: "M-62,96 C-64,58 -44,40 -24,30 C-32,12 -34,-8 -28,-24 C-20,-42 2,-48 18,-40 C26,-34 30,-24 30,-16 L40,-2 L31,2 C33,7 33,11 29,13 C31,17 29,23 23,25 C17,27 13,29 12,36 C30,44 56,56 62,96Z", fill: "ink2" },
        { d: "M-30,-10 C-40,-2 -44,10 -40,22 C-36,28 -30,26 -30,18 C-30,8 -28,0 -24,-6Z", fill: "ink2" },
        { d: "M-36,20 L-46,30 L-38,34 L-34,26 L-30,36 L-24,30Z", fill: "ink" },
        { d: "M-54,-26 L-44,-50 C-22,-44 4,-48 30,-62 L44,-34 C30,-30 4,-26 -16,-26 C-32,-26 -44,-24 -54,-26Z", fill: "ink" },
        { d: "M-38,-40 C-34,-60 8,-66 20,-48 C4,-44 -20,-40 -38,-40Z", fill: "ink" },
        { d: "M-50,-28 C-30,-30 6,-30 40,-36", stroke: "ochre", sw: 2, opacity: 0.7 }
      ], transform: "translate(4,6)" }
    ];
  };
  P.pot = function () { // a terracotta pot of soil with a seedling
    return [
      { d: "M-28,-6 L28,-6 L20,40 C14,44 -14,44 -20,40Z", fill: "#B5653E" },
      { d: "M-33,-14 L33,-14 L31,-2 L-31,-2Z", fill: "#C77A4E" },
      { ellipse: [0, -12, 26, 5], fill: "#4E3220", flat: true },
      { d: "M0,-12 C-1,-24 0,-34 2,-44", stroke: "#2E5651", sw: 4 },
      { d: "M1,-30 C-10,-40 -22,-38 -26,-30 C-16,-24 -6,-26 1,-30Z", fill: "#4A7D73" },
      { d: "M2,-38 C12,-50 24,-48 28,-40 C18,-34 8,-34 2,-38Z", fill: "#2E5651" }
    ];
  };
  P.garden = function () { // a walled bed at Pamplemousses with a nutmeg sapling
    var stones = [];
    for (var i = 0; i < 12; i++) { var a = i / 12 * Math.PI * 2; stones.push({ ellipse: [f2(Math.cos(a) * 92), f2(Math.sin(a) * 38 + 30), 11, 7], fill: "stone" }); }
    return [
      { ellipse: [0, 30, 100, 46], fill: "#6E8A4E" },
      { ellipse: [0, 30, 86, 34], fill: "#5E3E24" },
      { group: stones },
      { d: "M-6,30 C-5,10 -3,-10 -2,-26 L4,-26 C5,-10 6,10 8,30Z", fill: "darkBrown" },
      { ellipse: [1, -46, 40, 30], fill: "leaf" },
      { ellipse: [-16, -56, 22, 18], fill: "teal" },
      { ellipse: [16, -62, 20, 16], fill: "leafLight" },
      { circle: [-14, -38, 5], fill: "apricot" }, { circle: [14, -46, 5], fill: "apricot" },
      { d: "M60,26 C70,18 74,6 70,-6 M60,26 C52,14 50,2 54,-8", stroke: "leafLight", sw: 3, flat: true }
    ];
  };
  P.sun = function () {
    var rays = [];
    for (var i = 0; i < 12; i++) rays.push({ d: "M-9,-120 L9,-120 L0,-176Z", fill: "#EDC56A", transform: "rotate(" + (i * 30 + 15) + ")" });
    return [{ group: rays }, { circle: [0, 0, 104], fill: "#E2AF51" }, { circle: [0, 0, 84], fill: "#EDC56A", flat: true }];
  };
  P.cup = function () { // the two-dollar coffee
    return [
      { ellipse: [0, 58, 70, 12], fill: "#D8CFB8" },
      { d: "M38,-8 C66,-12 70,30 34,34", stroke: "#F1ECE0", sw: 10 },
      { d: "M-46,-30 L46,-30 L38,44 C30,54 -30,54 -38,44Z", fill: "#F1ECE0" },
      { d: "M-43,-4 L43,-4 L40,20 L-40,20Z", fill: "#7A4E2D", flat: true },
      { ellipse: [0, -30, 46, 8], fill: "#5E3A22", flat: true },
      { d: "M-12,-44 C-20,-56 -4,-64 -12,-78 M10,-44 C2,-56 18,-64 10,-78", stroke: "#8C836F", sw: 3, flat: true, opacity: 0.6 }
    ];
  };
  P.bag = function (o) { // a 1 kg paper bag; o.kind = "nutmeg" | "sugar"
    var sugar = o && o.kind === "sugar", fill = sugar ? "#F1ECE0" : "#C9A877", dark = sugar ? "#D8CFB8" : "#A9885A";
    var out = [
      { d: "M-72,-84 L-62,-100 L-48,-86 L-34,-100 L-20,-86 L-6,-100 L8,-86 L22,-100 L36,-86 L50,-100 L64,-86 L74,-96 L78,96 C40,104 -40,104 -78,96Z", fill: fill },
      { d: "M-72,-66 L76,-66", stroke: dark, sw: 3, flat: true },
      { d: "M-58,-40 L-60,80 M58,-40 L60,80", stroke: dark, sw: 2, flat: true, opacity: 0.8 }
    ];
    if (sugar) out.push({ d: "M-60,-10 L60,-10 L60,46 L-60,46Z", fill: "#24506C" },
      { text: "SUGAR", y: 16, font: "IBM Plex Mono", size: 24, weight: 700, tracking: "0.16em", fill: "#F4EFE2", flat: true },
      { text: "1 KG", y: 38, font: "IBM Plex Mono", size: 16, weight: 600, tracking: "0.18em", fill: "#F4EFE2", flat: true });
    else out.push({ d: "M-58,-12 L58,-12 L58,46 L-58,46Z", fill: "#F4EFE2" },
      { text: "NUTMEG", y: 14, font: "IBM Plex Mono", size: 22, weight: 700, tracking: "0.14em", fill: "#5E3A22", flat: true },
      { text: "1 KG", y: 38, font: "IBM Plex Mono", size: 16, weight: 600, tracking: "0.18em", fill: "#5E3A22", flat: true },
      { ellipse: [-30, 72, 10, 13], fill: "#5E3A22" }, { ellipse: [-6, 76, 10, 13], fill: "#80542F" }, { ellipse: [18, 71, 10, 13], fill: "#5E3A22" });
    return out;
  };
  P.marker5 = function (o) { // marker 5 from 1b: numbered paper disc with a tiny Grenada flag
    var g = o && o.grey;
    var red = g ? "#9C968A" : "#C4362B", yel = g ? "#C9C3B6" : "#EDC33F", grn = g ? "#77736A" : "#2C6E4C";
    var fl = P.grenadaFlag({ red: red, yellow: yel, green: grn }).map(function (p) { return p; });
    return [
      { circle: [0, 0, 64], fill: "#F4EFE2" },
      { circle: [0, 0, 56], stroke: g ? "#A69C86" : "#242018", sw: 3, flat: true },
      { group: fl, transform: "translate(0,8) scale(0.13)" },
      { text: "5", y: -18, font: "IBM Plex Mono", size: 26, weight: 700, fill: g ? "#A69C86" : "#242018", flat: true }
    ];
  };
  P.tree = function () { // nutmeg tree, trunk base at y=96 (same art as the kit's nutmegTree)
    return [
      { d: "M-12,96 C-10,60 -8,20 -4,-20 L6,-20 C8,20 10,60 14,96Z", fill: "darkBrown" },
      { ellipse: [0, -44, 80, 58], fill: "leaf" },
      { ellipse: [-34, -62, 46, 38], fill: "teal" },
      { ellipse: [30, -76, 42, 34], fill: "leafLight" },
      { circle: [-40, -30, 9], fill: "apricot" }, { circle: [22, -40, 9], fill: "apricot" }, { circle: [-8, -74, 9], fill: "apricot" }
    ];
  };

  // Manhattan outline (same lon/lat as the kit's manhattanIsland cutout) and Central Park's corners
  var MANHATTAN = [[-74.017, 40.7005], [-74.0195, 40.706], [-74.0175, 40.712], [-74.014, 40.72], [-74.0125, 40.728], [-74.011, 40.736], [-74.0105, 40.745],
    [-74.007, 40.754], [-74.002, 40.762], [-73.996, 40.772], [-73.99, 40.78], [-73.985, 40.788], [-73.979, 40.796], [-73.97, 40.808], [-73.96, 40.822],
    [-73.952, 40.835], [-73.946, 40.847], [-73.938, 40.86], [-73.93, 40.871], [-73.924, 40.877], [-73.917, 40.8795], [-73.911, 40.878], [-73.912, 40.872],
    [-73.917, 40.865], [-73.926, 40.856], [-73.932, 40.846], [-73.935, 40.834], [-73.934, 40.82], [-73.933, 40.808], [-73.929, 40.798], [-73.936, 40.789],
    [-73.943, 40.78], [-73.95, 40.771], [-73.958, 40.76], [-73.966, 40.749], [-73.971, 40.739], [-73.973, 40.728], [-73.975, 40.719], [-73.978, 40.711],
    [-73.987, 40.708], [-73.997, 40.706], [-74.006, 40.703], [-74.012, 40.7005]];
  var PARK = [[-73.9730, 40.7644], [-73.9819, 40.7681], [-73.9582, 40.8006], [-73.9497, 40.7968]]; // SE, SW, NW, NE
  function smoothClosed(pts, n) {
    var out = [], m = pts.length;
    for (var i = 0; i < m; i++) {
      var p0 = pts[(i - 1 + m) % m], p1 = pts[i], p2 = pts[(i + 1) % m], p3 = pts[(i + 2) % m];
      for (var k = 0; k < n; k++) {
        var t = k / n, t2 = t * t, t3 = t2 * t;
        out.push([0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
          0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
      }
    }
    return out;
  }
  function d(pts) { return pts.map(function (p, i) { return (i ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join("") + "Z"; }

  window.C8 = { S: S, art: art, obj: obj, star: star, P: P, MANHATTAN: MANHATTAN, PARK: PARK, smoothClosed: smoothClosed, d: d, f2: f2 };
})();

/* c8 additions: kitchen table, eggnog mug, grater, like / comment / subscribe paper pieces, a balance. */
(function () {
  "use strict";
  var C8 = window.C8, S = C8.S, f2 = C8.f2;
  // a warm wooden kitchen table top across the lower part of the frame (an SVG paper sheet in st.svg)
  C8.table = function (st, y) {
    y = y == null ? 640 : y;
    var g = S("g", { filter: Kit.filter(st.svg, "cut") }, st.svg);
    S("path", { d: "M-30," + y + " L1950," + (y - 6) + " L1950,1110 L-30,1110Z", fill: Kit.paperFill(st.svg, "#C9A57A") }, g);
    [0.28, 0.55, 0.8].forEach(function (k, i) {
      var yy = y + (1080 - y) * k;
      S("path", { d: "M-30," + f2(yy) + " C600," + f2(yy - 4 + i * 2) + " 1300," + f2(yy + 5) + " 1950," + f2(yy - 2), stroke: "#A9845A", "stroke-width": 2.5, fill: "none", opacity: 0.55 }, g);
    });
    S("path", { d: "M-30," + y + " L1950," + (y - 6), stroke: "#E3CBA4", "stroke-width": 4, fill: "none", opacity: 0.8 }, g);
    return g;
  };
  // a mug of eggnog, base at y = 120, foam top at y = -96
  C8.P.mug = function () {
    return [
      { ellipse: [6, 122, 150, 20], fill: "#A9845A", opacity: 0.45, flat: true },
      { d: "M118,-50 C196,-58 206,70 112,72 L112,46 C168,44 166,-26 118,-22Z", fill: "#EDE4D0" },
      { d: "M-128,-96 L128,-96 L116,104 C100,124 -100,124 -116,104Z", fill: "#EDE4D0" },
      { d: "M-124,-30 L124,-30 L121,6 L-121,6Z", fill: "#24506C", flat: true },
      { d: "M-120,22 L120,22 L119,34 L-119,34Z", fill: "#C03F27", flat: true },
      { ellipse: [0, -96, 128, 22], fill: "#D9CDB4", flat: true },
      { ellipse: [0, -98, 116, 17], fill: "#F3E3B4", flat: true },
      { d: "M-84,-104 C-70,-128 -40,-130 -26,-112 C-14,-136 22,-138 34,-114 C50,-132 80,-126 88,-104 C60,-96 -60,-96 -84,-104Z", fill: "#F7EBC6" }
    ];
  };
  // a small box grater, top view, held at an angle
  C8.P.grater = function () {
    var holes = [];
    for (var r = 0; r < 6; r++) for (var c = 0; c < 3; c++) holes.push({ ellipse: [-22 + c * 22 + (r % 2) * 6, -66 + r * 22, 5, 3], fill: "#5E5A52", solid: true });
    return [
      { d: "M-12,-150 L12,-150 L14,-100 L-14,-100Z", fill: "#7A4E2D" },
      { d: "M-44,-96 L44,-96 L48,74 L-48,74Z", fill: "#B9BDB8" },
      { group: holes, flat: true },
      { d: "M-44,-96 L44,-96", stroke: "#8C908A", sw: 4, flat: true }
    ];
  };
  // like (a paper thumbs-up) on a round paper token
  C8.P.like = function () {
    return [
      { circle: [0, 0, 80], fill: "#EFE9D9" },
      { circle: [0, 0, 70], stroke: "#C9BFA8", sw: 3, flat: true },
      { d: "M-46,-6 L-26,-6 L-26,44 L-46,44Z", fill: "#24506C" },
      { d: "M-18,-6 L2,-30 C8,-38 10,-48 8,-58 C20,-62 28,-50 26,-36 L20,-14 L44,-14 C54,-14 58,-6 56,4 L46,36 C44,42 38,46 32,46 L-18,46Z", fill: "#24506C" }
    ];
  };
  // a paper speech bubble
  C8.P.bubble = function () {
    return [
      { d: "M-90,-60 C-90,-74 -78,-84 -64,-84 L64,-84 C78,-84 90,-74 90,-60 L90,20 C90,34 78,44 64,44 L-10,44 L-44,78 L-38,44 L-64,44 C-78,44 -90,34 -90,20Z", fill: "#EFE9D9" },
      { d: "M-58,-46 L58,-46 M-58,-20 L58,-20 M-58,6 L20,6", stroke: "#8C836F", sw: 7, flat: true }
    ];
  };
  // a balance whose pans carry groups. Pivot at x,y; beam half-length L; pans hang `hang` below the beam ends.
  C8.balance = function (st, o) {
    var x = o.x, y = o.y, L = o.L, hang = o.hang, post = o.post, pw = o.panW || 220;
    var wood = Kit.paperFill(st.top, "#9A6B3F"), dark = Kit.paperFill(st.top, "#4E3220"), gold = Kit.paperFill(st.top, "#E2AF51"), ochre = Kit.paperFill(st.top, "#C99A4B");
    var piece = Kit.filter(st.top, "piece");
    var g = S("g", { transform: "translate(" + x + "," + y + ")" }, st.top);
    var body = S("g", null, g), lifted = S("g", { filter: Kit.filter(st.top, "lift") }, body);
    S("path", { d: "M-110," + (post + 30) + " L110," + (post + 30) + " L84," + post + " L-84," + post + "Z", fill: dark, filter: piece }, lifted);
    S("path", { d: "M-11," + post + " L11," + post + " L8,-10 L-8,-10Z", fill: wood, filter: piece }, lifted);
    var beam = S("g", null, lifted);
    S("path", { d: "M" + (-L) + ",-7 L" + L + ",-7 L" + L + ",7 L" + (-L) + ",7Z", fill: ochre, filter: piece }, beam);
    S("path", { d: "M-34,-8 L0,-44 L34,-8Z", fill: gold, filter: piece }, lifted);
    S("circle", { cx: 0, cy: 0, r: 18, fill: gold, filter: piece }, lifted);
    function pan() {
      var pg = S("g", null, lifted);
      S("path", { d: "M0,0 L" + (-pw * 0.5) + "," + hang + " M0,0 L" + (pw * 0.5) + "," + hang, stroke: "#3D3B37", "stroke-width": 2.4, fill: "none" }, pg);
      var items = S("g", { transform: "translate(0," + hang + ")" }, pg);
      S("path", { d: "M" + (-pw * 0.58) + "," + hang + " C" + (-pw * 0.45) + "," + (hang + 40) + " " + (pw * 0.45) + "," + (hang + 40) + " " + (pw * 0.58) + "," + hang + "Z", fill: gold, filter: piece }, pg);
      return { g: pg, items: items };
    }
    var pl = pan(), pr = pan(), state = { a: 0 };
    function set(a) {
      state.a = a; var r = a * Math.PI / 180;
      beam.setAttribute("transform", "rotate(" + f2(a) + ")");
      pl.g.setAttribute("transform", "translate(" + f2(-L * Math.cos(r)) + "," + f2(-L * Math.sin(r)) + ")");
      pr.g.setAttribute("transform", "translate(" + f2(L * Math.cos(r)) + "," + f2(L * Math.sin(r)) + ")");
    }
    set(o.angle || 0);
    return { el: g, body: body, left: pl, right: pr, set: set, state: state, x: x, y: y, scale: 1 };
  };
})();

/* round 5: v4 chapter time -> v5 chapter time (piecewise-linear through timemap.json) */
(function () {
  var M = [[0.0,0.0],[0.11,2.78],[1.29,3.98],[1.71,4.2],[2.01,4.52],[2.27,4.72],[2.65,5.06],[2.99,5.44],[3.27,5.8],[3.75,6.28],[4.29,6.8],[4.71,7.0],[5.27,7.98],[6.13,8.3],[6.31,8.48],[6.67,8.82],[6.89,8.98],[7.13,9.26],[7.23,9.36],[7.95,10.04],[8.63,10.68],[8.85,10.96],[9.13,11.36],[9.71,11.96],[10.13,12.52],[10.51,12.72],[11.95,14.4],[12.83,15.22],[13.31,15.66],[13.61,16.0],[13.73,16.12],[14.01,16.46],[14.19,16.6],[14.45,16.8],[15.01,17.5],[15.17,17.78],[16.35,19.0],[17.03,19.64],[17.29,19.88],[17.53,20.12],[17.75,20.3],[18.15,20.62],[19.27,21.62],[19.47,21.86],[19.97,22.38],[20.85,23.04],[21.15,23.22],[21.37,24.12],[23.07,25.28],[23.75,25.6],[24.25,26.02],[24.63,26.36],[24.87,26.6],[25.15,26.8],[25.63,27.22],[26.23,27.7],[26.47,27.9],[27.23,28.58],[27.43,28.8],[27.65,29.06],[28.85,29.96],[29.53,30.6],[29.89,30.92],[30.27,31.3],[30.43,31.44],[30.63,31.66],[30.83,31.82],[31.21,32.12],[31.77,32.54],[32.07,32.78],[32.29,32.98],[32.73,33.32],[32.91,33.54],[33.25,33.86],[33.49,34.1],[34.15,34.9],[34.83,35.22],[35.15,35.46],[35.43,35.74],[35.99,36.32],[36.13,36.44],[36.39,36.66],[37.01,37.18],[37.59,37.72],[37.81,37.92],[38.25,38.28],[38.63,38.72],[38.97,39.08],[39.23,39.32],[39.61,39.66],[40.13,40.18],[40.37,40.42],[40.57,40.62],[40.87,40.96],[42.31,42.14],[42.99,42.66],[43.49,43.04],[43.79,43.3],[44.23,43.72],[44.49,43.92],[45.71,45.32],[46.55,46.04],[47.53,46.84],[47.75,47.06],[48.39,47.52],[48.69,47.84],[49.03,47.98],[49.41,48.3],[49.67,48.7],[50.01,48.94],[50.73,49.84],[51.33,50.36],[51.57,50.56],[51.97,51.08],[52.39,51.46],[53.21,52.22],[53.45,52.44],[53.67,52.62],[54.09,52.9],[54.51,53.22],[54.67,53.38],[55.67,54.22],[56.27,54.76],[56.47,55.22],[56.65,55.32],[56.93,55.48],[57.57,56.1],[58.17,56.62],[58.41,56.78],[58.59,56.9],[58.81,57.04],[59.35,57.56],[59.77,58.08],[60.15,58.34],[60.53,58.7],[60.91,59.1],[61.71,59.68],[62.15,59.94],[62.51,60.24],[63.09,60.74],[64.45,61.66],[65.05,62.18],[65.17,62.28],[65.29,62.36],[66.17,63.12],[66.77,63.64],[66.91,63.76],[67.03,63.88],[67.13,63.96],[68.41,65.02],[69.01,65.54],[69.41,65.8],[69.63,65.96],[69.91,66.18],[70.05,66.3],[70.35,66.54],[70.61,66.76],[70.87,66.92],[71.55,67.4],[72.41,68.12],[72.81,68.44],[73.07,68.66],[74.03,69.46],[75.63,70.54],[76.27,71.06],[76.53,71.36],[76.93,71.78],[77.29,72.06],[78.51,72.72],[79.15,73.24],[79.43,73.42],[79.77,73.64],[80.25,74.04],[80.49,74.28],[80.73,74.5],[81.01,74.7],[81.25,74.86],[81.53,75.12],[82.33,75.62],[82.59,75.82],[82.87,76.02],[83.75,76.58],[84.39,77.1],[84.57,77.3],[84.89,77.64],[85.27,77.94],[89.77,82.7]];
  window.C8.v5 = function (x) {
    if (x <= M[0][0]) return M[0][1];
    for (var i = 1; i < M.length; i++) if (x <= M[i][0]) { var a = M[i - 1], b = M[i]; return b[0] > a[0] ? a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) : a[1]; }
    return M[M.length - 1][1];
  };
})();

/* round 5: 1a's kitchen (brown table, red mug of eggnog, box grater), the same art as c1's opener, for both bookends of c8 */
(function () {
  var C8 = window.C8, S = C8.S;
  C8.kitchen1a = function (st, o) {
    o = o || {};
    var PF = function (c) { return Kit.paperFill(st.svg, c); }, PIECE = Kit.filter(st.svg, "piece"), LIFT = Kit.filter(st.svg, "lift");
    var table = S("g", null, st.svg); // behind the cards and bars
    var tableA = S("g", { filter: PIECE }, table);
    S("path", { d: "M-40,700 C400,690 1500,690 1960,700 L1960,1120 L-40,1120Z", fill: PF("#B07A48") }, tableA);
    ["M-40,800 C500,794 1400,796 1960,802", "M-40,925 C600,918 1300,922 1960,930", "M-40,1045 C500,1040 1400,1042 1960,1050"].forEach(function (d) {
      S("path", { d: d, fill: "none", stroke: "#8E5E34", "stroke-width": 3, opacity: 0.55 }, tableA); });
    S("path", { d: "M-40,700 C400,690 1500,690 1960,700", fill: "none", stroke: "#D1A273", "stroke-width": 5, opacity: 0.8 }, tableA);
    var MX = 1060, MY = 480;
    var mug = S("g", { transform: "translate(" + MX + "," + MY + ")" }, st.top), mugB = S("g", null, mug), mugA = S("g", { filter: LIFT }, mugB);
    // v6 (owner note 7b-1, as 1a-1): a tight contact shadow just under the base, not a wide ellipse up over the mug
    S("ellipse", { cx: 12, cy: 246, rx: 128, ry: 12, fill: "#3B2A1A", opacity: 0.22 }, mugB);
    S("path", { d: "M150,-60 C262,-78 270,118 142,118", fill: "none", stroke: "#A2402B", "stroke-width": 38, "stroke-linecap": "round", filter: PIECE }, mugA);
    S("path", { d: "M-158,-96 L158,-96 L146,196 C144,222 124,234 96,234 L-96,234 C-124,234 -144,222 -146,196Z", fill: PF("#BE5238"), filter: PIECE }, mugA);
    S("path", { d: "M-154,4 L154,4 L151,56 L-151,56Z", fill: PF("#EFE4CC"), filter: PIECE }, mugA);
    [-110, -55, 0, 55, 110].forEach(function (x) { S("circle", { cx: x, cy: 30, r: 9, fill: "#BE5238" }, mugA); });
    S("ellipse", { cx: 0, cy: -96, rx: 158, ry: 36, fill: PF("#9E3E29"), filter: PIECE }, mugA);
    S("ellipse", { cx: 0, cy: -92, rx: 142, ry: 28, fill: PF("#F4E4B4"), filter: PIECE }, mugA);
    S("path", { d: "M-80,-94 C-40,-110 20,-74 70,-96 C90,-104 104,-98 112,-92", fill: "none", stroke: "#FFF6DC", "stroke-width": 6, "stroke-linecap": "round" }, mugA);
    var g = o.grater || { x: 1520, y: 500, rotate: 16, scale: 1 };
    var grater = S("g", { transform: "translate(" + g.x + "," + g.y + ") rotate(" + g.rotate + ") scale(" + (g.scale || 1) + ")" }, st.top), grB = S("g", null, grater), grW = S("g", null, grB), grA = S("g", { filter: LIFT }, grW);
    S("path", { d: "M-58,-150 L58,-150 L70,180 L-70,180Z", fill: PF("#C9C5BA"), filter: PIECE }, grA);
    for (var r = 0; r < 10; r++) for (var c = 0; c < 5; c++) {
      var x = -44 + c * 22 + (r % 2 ? 11 : 0), y = -120 + r * 28; if (x > 50) continue;
      S("path", { d: "M" + (x - 6) + "," + (y + 3) + " C" + (x - 4) + "," + (y - 6) + " " + (x + 4) + "," + (y - 6) + " " + (x + 6) + "," + (y + 3) + "Z", fill: "#7F7B71" }, grA);
    }
    S("path", { d: "M-34,-150 C-34,-220 34,-220 34,-150", fill: "none", stroke: "#6E4A2C", "stroke-width": 16, "stroke-linecap": "round", filter: PIECE }, grA);
    return { table: table, tableA: tableA, mug: { el: mug, body: mugB, x: MX, y: MY, scale: 1 }, grater: { el: grater, body: grB, wob: grW, x: g.x, y: g.y, scale: 1 }, MX: MX, MY: MY };
  };
})();
