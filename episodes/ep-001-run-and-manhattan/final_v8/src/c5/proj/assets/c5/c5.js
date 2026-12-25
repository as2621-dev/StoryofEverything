// Chapter c5 helpers: custom paper cutouts, dot grids, typed quotes. Deterministic; built at load.
window.C5 = (function () {
  var NS = "http://www.w3.org/2000/svg";
  var INK = "#EFE9D9", INK2 = "#8C9BA5", GOLD = "#E2AF51", CORAL = "#DF716B";
  function S(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  // v2 chrome: date top-left, reason bar (3 = THE ISLAND), logo bottom-right
  function stage(root, disclaimer, date) {
    return Kit.stage(root, { theme: "navy", active: 3, date: date || "1621", disclaimer: disclaimer });
  }
  // the template every scene shares: T(x) = chapter time -> scene time
  // round 5: v4 chapter time -> v5 chapter time (piecewise-linear over build_r5/c5/timemap.json)
  var TM = [[0.0, 0.0], [0.31, 1.12], [0.65, 1.32], [2.35, 3.7], [3.03, 4.18], [3.13, 4.32], [3.79, 5.14], [3.91, 5.46], [4.21, 5.8], [4.69, 6.26], [5.41, 6.88], [5.67, 7.18], [6.17, 7.54], [6.87, 8.32], [6.95, 8.9], [7.43, 9.38], [7.57, 9.54], [7.73, 9.7], [7.97, 9.96], [8.65, 11.26], [9.33, 11.62], [10.25, 12.6], [10.93, 12.98], [11.23, 14.32], [12.11, 14.68], [12.39, 15.0], [12.73, 15.68], [14.09, 17.22], [14.77, 17.94], [15.09, 18.24], [15.39, 18.44], [15.97, 18.82], [16.41, 19.28], [16.85, 19.52], [17.41, 19.84], [17.65, 20.14], [19.49, 22.38], [20.41, 22.8], [21.01, 23.2], [21.47, 23.88], [22.35, 24.78], [22.73, 25.18], [23.51, 26.54], [24.19, 26.9], [24.89, 27.3], [25.23, 28.18], [27.69, 31.86], [27.77, 32.28], [27.95, 32.48], [28.67, 32.76], [29.31, 33.36], [29.93, 33.64], [30.21, 33.84], [30.33, 33.96], [31.27, 34.14], [31.59, 34.76], [31.99, 35.68], [32.77, 36.5], [33.11, 36.76], [33.25, 36.88], [33.57, 37.2], [33.89, 37.48], [34.17, 37.74], [34.67, 38.16], [35.51, 39.08], [35.93, 39.3], [36.27, 39.66], [38.19, 42.7], [38.51, 43.36], [38.69, 43.58], [39.35, 44.2], [39.73, 44.62], [40.21, 45.0], [40.75, 45.54], [40.97, 45.76], [41.35, 46.12], [41.51, 46.3], [42.51, 47.54], [43.15, 48.2], [43.79, 48.82], [43.99, 49.0], [45.07, 50.02], [45.39, 50.68], [45.87, 51.12], [46.31, 51.7], [46.47, 51.86], [46.91, 52.48], [47.69, 53.74], [48.55, 54.82], [48.77, 55.14], [49.05, 55.7], [49.83, 56.64], [50.47, 57.3], [50.67, 57.48], [51.31, 58.06], [52.15, 59.22], [53.53, 61.42], [54.23, 61.96], [54.69, 62.26], [55.21, 62.42], [55.43, 62.62], [56.15, 63.5], [57.35, 64.36], [58.13, 65.14], [58.35, 65.38], [58.73, 65.74], [59.13, 66.12], [59.51, 66.44], [59.69, 66.62], [62.22, 68.54], [62.57, 69.08], [63.07, 69.54], [63.69, 69.94], [63.97, 70.16], [64.49, 70.52], [65.01, 70.78], [65.55, 71.2], [65.91, 71.54], [66.31, 71.74], [67.09, 72.32], [67.41, 72.54], [67.55, 72.66], [67.79, 72.9], [67.95, 73.04], [68.25, 73.26], [70.01, 74.32], [70.71, 74.86], [71.41, 74.98], [71.63, 75.18], [71.85, 75.44], [72.29, 76.14], [72.83, 76.66], [73.07, 76.92], [73.31, 77.2], [73.39, 77.3], [75.34, 79.5], [75.69, 80.04], [76.03, 80.3], [76.43, 80.64], [76.57, 80.74], [76.89, 81.0], [77.57, 81.78], [78.27, 82.32], [78.39, 82.42], [78.67, 82.6], [80.35, 84.12], [80.99, 84.66], [81.41, 85.06], [82.35, 85.74], [82.53, 85.86], [83.67, 86.82], [83.85, 87.14], [84.33, 87.48], [84.41, 87.6], [84.57, 87.76], [84.81, 87.9], [86.23, 89.14], [86.55, 89.44], [86.91, 89.68], [87.47, 90.36], [87.83, 90.68], [89.55, 92.06], [90.41, 92.82], [90.77, 93.14], [91.31, 93.48], [91.63, 93.74], [92.03, 94.08], [92.59, 94.58], [92.91, 94.8], [93.23, 95.02], [93.77, 95.42], [94.07, 95.72], [94.25, 95.88], [95.31, 96.68], [95.95, 97.24], [96.15, 97.38], [96.93, 97.92], [97.39, 98.36], [97.75, 98.62], [98.11, 98.92], [98.51, 99.3], [98.75, 99.52], [99.25, 99.88], [99.67, 100.12], [99.97, 100.38], [100.25, 101.24], [102.15, 102.58], [102.79, 103.14], [103.29, 103.38], [103.95, 103.6], [104.47, 104.0], [104.95, 104.42], [105.29, 104.68], [105.59, 104.8], [105.85, 105.02], [106.09, 105.2], [106.35, 105.42], [106.55, 105.58], [106.73, 105.72], [106.91, 105.9], [107.13, 106.06], [107.33, 106.24], [107.65, 107.24], [108.75, 107.8], [109.17, 108.08], [109.75, 108.78], [110.77, 110.08], [111.37, 110.36], [111.71, 110.6], [112.17, 110.94], [113.11, 111.82], [115.67, 114.67]];
  function M(x) {
    var i = 1; while (i < TM.length - 1 && x > TM[i][0]) i++;
    var a = TM[i - 1][0], A = TM[i - 1][1], b = TM[i][0], B = TM[i][1];
    return b > a ? A + (B - A) * (x - a) / (b - a) : B;
  }
  // the template every scene shares: T(x) = v4 chapter time -> v5 scene time (O = the scene's v4 start; S5 = its v5 start, if set by hand)
  function scene(id, O, S5) { var O5 = S5 != null ? S5 : M(O); return { root: document.querySelector('[data-composition-id="' + id + '"]'), tl: gsap.timeline({ paused: true }),
    T: function (x) { return M(x) - O5; }, T5: function (x) { return x - O5; }, O5: O5 }; }
  // A custom paper cutout compatible with Kit.place / Kit.wobble: outer(translate,scale) > body > wob > art
  function cut(parent, x, y, scale, build) {
    var outer = S("g", { transform: "translate(" + x + "," + y + ") scale(" + scale + ")" }, parent);
    var body = S("g", null, outer), wob = S("g", null, body);
    var art = S("g", { filter: Kit.filter(parent, "lift") }, wob);
    var o = { el: outer, body: body, wob: wob, art: art, x: x, y: y, scale: scale,
      setPose: function (px, py, ang, flip) { o.x = px; o.y = py; outer.setAttribute("transform", "translate(" + px.toFixed(2) + "," + py.toFixed(2) + ") rotate(" + (ang || 0).toFixed(2) + ") scale(" + (scale * (flip || 1)).toFixed(3) + "," + scale + ")"); } };
    build(function (tag, a, p) {
      if (a.paper) { a.fill = Kit.paperFill(parent, a.paper); delete a.paper; if (a.filter === undefined) a.filter = Kit.filter(parent, "piece"); }
      return S(tag, a, p || art);
    }, art);
    return o;
  }
  // Jan Pieterszoon Coen: a dark bust with a white ruff on a cream cameo plaque (neutral silhouette)
  function coen(parent, x, y, scale) {
    return cut(parent, x, y, scale, function (P, art) {
      P("ellipse", { cx: 0, cy: 0, rx: 175, ry: 222, paper: "#E7DEC8", filter: Kit.filter(parent, "cut") });
      P("ellipse", { cx: 0, cy: 0, rx: 160, ry: 207, fill: "none", stroke: "#B08A45", "stroke-width": 3 });
      var id = "coen-clip-" + Math.round(x) + "-" + Math.round(y);
      var cp = S("clipPath", { id: id }, art); S("ellipse", { cx: 0, cy: 0, rx: 157, ry: 204 }, cp);
      var g = S("g", { "clip-path": "url(#" + id + ")" }, art);
      // shoulders and doublet
      P("path", { d: "M-160,240 C-156,150 -110,118 -50,108 L50,108 C110,118 156,150 160,240 Z", paper: "#242018" }, g);
      // the millstone ruff: two pleated rings
      P("ellipse", { cx: 0, cy: 80, rx: 116, ry: 30, paper: "#F4EFE4" }, g);
      P("ellipse", { cx: 0, cy: 72, rx: 100, ry: 22, paper: "#EDE6D3" }, g);
      var sc = S("g", { fill: "none", stroke: "#B9AE96", "stroke-width": 2, "stroke-linecap": "round" }, g);
      for (var i = 0; i < 26; i++) { var a0 = i / 26 * Math.PI * 2, c = Math.cos(a0), s = Math.sin(a0);
        S("line", { x1: (c * 40).toFixed(1), y1: (74 + s * 9).toFixed(1), x2: (c * 108).toFixed(1), y2: (80 + s * 27).toFixed(1) }, sc); }
      // head: hair, ears, short pointed beard (one silhouette shape)
      P("path", { d: "M0,-128 C40,-128 62,-100 62,-60 C62,-48 70,-46 70,-34 C70,-22 64,-14 58,-12 C54,8 44,24 30,36 C22,48 12,62 0,74 C-12,62 -22,48 -30,36 C-44,24 -54,8 -58,-12 C-64,-14 -70,-22 -70,-34 C-70,-46 -62,-48 -62,-60 C-62,-100 -40,-128 0,-128 Z", paper: "#242018" }, g);
    });
  }
  // A grazing cow (side view facing right), flat paper colours
  function cow(parent, x, y, scale) {
    return cut(parent, x, y, scale, function (P) {
      P("path", { d: "M-70,-10 L-58,52 L-46,52 L-44,8 Z M42,6 L46,52 L58,52 L60,-6 Z", paper: "#5B3A24" });
      P("path", { d: "M-80,-30 C-82,-58 -56,-66 -20,-64 L40,-64 C70,-62 82,-48 80,-20 C78,8 60,16 30,16 L-50,16 C-72,14 -80,-6 -80,-30 Z", paper: "#C9B48E" });
      P("path", { d: "M-40,-62 C-30,-40 -6,-38 4,-62 Z M30,-20 C40,-6 58,-4 64,-24 C56,-36 40,-36 30,-20 Z", paper: "#6A4528" });
      P("path", { d: "M70,-52 C86,-66 112,-60 118,-40 C124,-20 116,-4 104,-2 C92,0 78,-12 72,-26 Z", paper: "#C9B48E" });
      P("path", { d: "M84,-60 C80,-74 86,-80 94,-78 M100,-60 C104,-74 112,-76 116,-70", fill: "none", stroke: "#E7DEC8", "stroke-width": 4, "stroke-linecap": "round" });
      P("path", { d: "M-80,-30 C-96,-20 -98,0 -92,14", fill: "none", stroke: "#6A4528", "stroke-width": 4, "stroke-linecap": "round" });
      P("path", { d: "M-34,10 L-32,52 L-22,52 L-20,12 Z M14,12 L16,52 L26,52 L26,10 Z", paper: "#6A4528" });
    });
  }
  // Dots: one <path> per run of same-colour cells in a row (cheap even for thousands of dots)
  function dots(parent, n, o) {
    var cols = o.cols, pitch = o.pitch, r = o.r, g = S("g", { transform: "translate(" + o.x + "," + o.y + ")" }, parent);
    var inner = S("g", { filter: o.filter === false ? null : Kit.filter(parent, "pinlift") }, g);
    var segs = [], cur = null;
    for (var i = 0; i < n; i++) {
      var row = Math.floor(i / cols), col = i % cols, c = o.colorOf ? o.colorOf(i) : (o.color || INK);
      if (!cur || cur.row !== row || cur.color !== c) { cur = { row: row, color: c, d: "", first: i }; segs.push(cur); }
      var cx = col * pitch + r, cy = row * pitch + r;
      cur.d += "M" + (cx - r).toFixed(1) + "," + cy.toFixed(1) + "a" + r + "," + r + " 0 1,0 " + 2 * r + ",0a" + r + "," + r + " 0 1,0 " + -2 * r + ",0";
    }
    segs.forEach(function (s) { s.el = S("path", { d: s.d, fill: s.color }, inner); });
    return { el: g, segs: segs, width: cols * pitch - (pitch - 2 * r), height: Math.ceil(n / cols) * pitch - (pitch - 2 * r) };
  }
  // A tiny standing figure path (for crowds that move as one group)
  function figure(parent, x, y, h, fill) {
    var s = h / 180;
    return S("path", { transform: "translate(" + x + "," + y + ") scale(" + s.toFixed(3) + ")", fill: fill,
      d: "M0,-90 a16,16 0 1,0 0.01,0 Z M-24,-52 C-30,-50 -34,-42 -34,-32 L-32,16 C-32,22 -28,24 -24,22 L-20,90 L-4,90 L0,30 L4,90 L20,90 L24,22 C28,24 32,22 32,16 L34,-32 C34,-42 30,-50 24,-52 C14,-56 -14,-56 -24,-52 Z" }, parent);
  }
  // Typed text: visible part + invisible rest keeps the layout still while typing
  function typed(el, text) {
    el.innerHTML = "";
    var vis = document.createElement("span"), hid = document.createElement("span");
    hid.style.opacity = "0"; el.appendChild(vis); el.appendChild(hid);
    var p = { n: 0 };
    function w() { var k = Math.round(p.n); vis.textContent = text.slice(0, k); hid.textContent = text.slice(k); }
    w();
    return { el: el, type: function (tl, t0, t1) { tl.fromTo(p, { n: 0 }, { n: text.length, duration: t1 - t0, ease: "none", onUpdate: w, immediateRender: false }, t0); } };
  }
  function inPoly(pt, poly) {
    var x = pt[0], y = pt[1], inside = false;
    for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      var xi = poly[i][0], yi = poly[i][1], xj = poly[j][0], yj = poly[j][1];
      if (((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) inside = !inside;
    }
    return inside;
  }
  return { S: S, M: M, stage: stage, scene: scene, cut: cut, coen: coen, cow: cow, dots: dots, figure: figure, typed: typed, inPoly: inPoly,
    INK: INK, INK2: INK2, GOLD: GOLD, CORAL: CORAL };
})();
