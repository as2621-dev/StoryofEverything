/* c7 helpers: chapter-local paper cutouts in the kit's style (Grenada flag, Poivre cameo, pots, cups, bags...).
 * Every piece is a texture-filled paper sheet with the kit's "piece" filter; the whole object sits on a "lift" shadow.
 * Load after assets/kit/kit.js. Global: window.C7. */
(function () {
  "use strict";
  if (window.C7) return;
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

  // Fort Belgica: a pentagonal fort with five bastions (top view), stone walls, a courtyard
  P.belgica = function () {
    var pts = [], inner = [], i, a;
    for (i = 0; i < 5; i++) {
      a = -90 + i * 72;
      [[-36, 50], [-17, 56], [-14, 62], [0, 84], [14, 62], [17, 56]].forEach(function (q) { var b = (a + q[0]) * Math.PI / 180; pts.push([f2(Math.cos(b) * q[1]), f2(Math.sin(b) * q[1])]); });
      var c = a * Math.PI / 180; inner.push([f2(Math.cos(c) * 34), f2(Math.sin(c) * 34)]);
    }
    var dd = function (ps) { return ps.map(function (p, k) { return (k ? "L" : "M") + p[0] + "," + p[1]; }).join("") + "Z"; };
    var ditch = pts.map(function (p) { return [f2(p[0] * 1.16), f2(p[1] * 1.16)]; });
    return [
      { d: dd(ditch), fill: "#8C9A86" },
      { d: dd(pts), fill: "stone" },
      { d: dd(inner), fill: "#CDBF9C", flat: true },
      { d: dd(inner), stroke: "#7C705A", sw: 2, flat: true }
    ];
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


  // a small paper chip/note (HTML): sheet div with the fibre texture + cut filter, text above it, unfiltered
  function note(parent, svgForFilter, text, cls, css) {
    var e = document.createElement("div"); e.className = cls || "c7-chip"; parent.appendChild(e);
    var sh = document.createElement("div"); sh.className = "c7-chip-sheet"; e.appendChild(sh);
    sh.style.backgroundColor = (css && css.bg) || "#EFE7D2"; sh.style.backgroundImage = "url(" + Kit.texture("fibre") + ")"; sh.style.filter = Kit.filter(svgForFilter, "cut");
    var tx = document.createElement("span"); tx.className = "c7-chip-text"; tx.textContent = text; e.appendChild(tx);
    tx.setAttribute("data-layout-allow-overlap", ""); e.setAttribute("data-layout-allow-overlap", ""); e.setAttribute("data-layout-allow-overflow", "");
    if (css) for (var k in css) if (k !== "bg") e.style[k] = css[k];
    return e;
  }
  window.C7 = { note: note, S: S, art: art, obj: obj, star: star, P: P, MANHATTAN: MANHATTAN, PARK: PARK, smoothClosed: smoothClosed, d: d, f2: f2 };
})();
