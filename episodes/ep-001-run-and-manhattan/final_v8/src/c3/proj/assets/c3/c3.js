/* Chapter c3 (round 2) helpers: flat paper pieces, a few hand-drawn icons (crossed swords, crown, trading hut,
   council mat), a self-drawing stroke, a stamp-down, a ship label and an island bounding box. */
(function () {
  if (window.C3) return;
  var NS = "http://www.w3.org/2000/svg", K = window.Kit, C = K.C;
  function S(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function col(c) { return C[c] || c; }
  // flat paper pieces: {d|circle|ellipse, fill, stroke, sw, flat, transform, opacity, solid}
  function pieces(st, parent, list) {
    list.forEach(function (p) {
      var a = { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : K.filter(st.svg, "piece") };
      a.fill = p.fill ? (p.solid ? col(p.fill) : K.paperFill(st.svg, col(p.fill))) : "none";
      if (p.stroke) { a.stroke = col(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round"; }
      if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; S("circle", a, parent); }
      else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; S("ellipse", a, parent); }
      else { a.d = p.d; S("path", a, parent); }
    });
  }
  // an object shaped like a kit cutout (Kit.place / Kit.exit work on it)
  function obj(st, parent, list, o) {
    o = o || {};
    var x = o.x || 0, y = o.y || 0, sc = o.size ? o.size / 200 : (o.scale || 1);
    var outer = S("g", { class: "c3-cutout", transform: "translate(" + x + "," + y + ") scale(" + sc + ")" }, parent || st.top);
    var body = S("g", null, outer), wob = S("g", null, body), art = S("g", { filter: o.paper === false ? null : K.filter(st.svg, "lift") }, wob);
    pieces(st, art, list);
    var r = { el: outer, body: body, wob: wob, art: art, x: x, y: y, scale: sc,
      place: function (tl, t, po) { K.place(tl, r, t, po); return r; },
      setPose: function (px, py) { r.x = px; r.y = py; outer.setAttribute("transform", "translate(" + px.toFixed(2) + "," + py.toFixed(2) + ") scale(" + sc + ")"); } };
    return r;
  }
  var ART = {};
  ART.swords = function () {
    function sword(rot) {
      var tr = "rotate(" + rot + ")";
      return [
        { d: "M-7,-96 L0,-112 L7,-96 L7,36 L-7,36Z", fill: "silver", transform: tr },
        { d: "M0,-104 L0,32", stroke: "silverDark", sw: 2, flat: true, transform: tr },
        { d: "M-34,36 L34,36 C38,36 40,40 40,43 C40,46 38,50 34,50 L-34,50 C-38,50 -40,46 -40,43 C-40,40 -38,36 -34,36Z", fill: "ochre", transform: tr },
        { d: "M-6,50 L6,50 L6,84 L-6,84Z", fill: "darkBrown", transform: tr },
        { circle: [0, 92, 10], fill: "gold", transform: tr }
      ];
    }
    return sword(-38).concat(sword(38));
  };
  ART.crown = function () {
    return [
      { d: "M-80,40 L-90,-40 L-45,0 L0,-62 L45,0 L90,-40 L80,40Z", fill: "gold" },
      { d: "M-82,40 L82,40 L82,62 L-82,62Z", fill: "ochre" },
      { circle: [-90, -46, 10], fill: "gold" }, { circle: [0, -70, 11], fill: "gold" }, { circle: [90, -46, 10], fill: "gold" },
      { circle: [-40, 51, 7], fill: "mace", flat: true }, { circle: [0, 51, 7], fill: "blue", flat: true }, { circle: [40, 51, 7], fill: "mace", flat: true }
    ];
  };
  ART.hut = function () { // a small trading post: plank walls, thatched roof, a door
    return [
      { d: "M-70,-60 L70,-60 L70,40 L-70,40Z", fill: "#9A7148" },
      { d: "M-50,-60 L-50,40 M-25,-60 L-25,40 M25,-60 L25,40 M50,-60 L50,40", stroke: "#6E4E30", sw: 2, flat: true },
      { d: "M-18,0 L18,0 L18,40 L-18,40Z", fill: "#4A3322" },
      { d: "M-96,-56 L0,-126 L96,-56Z", fill: "#C7A36B" },
      { d: "M-70,-72 L70,-72 M-46,-92 L46,-92 M-22,-110 L22,-110", stroke: "#8E7040", sw: 2.5, flat: true }
    ];
  };
  ART.treaty = function () { // a signed sheet with a red wax seal and ribbons
    return [
      { d: "M-70,-90 L66,-94 L72,80 L-66,86Z", fill: "parchment" },
      { d: "M-46,-60 L44,-62 M-46,-38 L46,-40 M-46,-16 L40,-18 M-46,6 L30,4", stroke: "#8A7A5A", sw: 3, flat: true },
      { d: "M14,58 L0,104 L16,94 L24,110Z M34,58 L50,102 L34,94 L26,108Z", fill: "#9E2A22" },
      { circle: [24, 48, 30], fill: "mace" }, { circle: [24, 48, 21], stroke: "#7A1E1A", sw: 3, flat: true }
    ];
  };
  ART.coin = function () { return [{ circle: [0, 0, 60], fill: "ochre" }, { circle: [0, -4, 58], fill: "gold" }, { circle: [0, -4, 40], stroke: "#9C7A3A", sw: 5, flat: true }]; };
  // a self-drawing stroke (screen space); returns the path
  function drawStroke(parent, d, o, tl, t, dur) {
    var p = S("path", { d: d, fill: "none", stroke: o.color || C.red, "stroke-width": o.width || 5, "stroke-linecap": "round", "stroke-linejoin": "round" }, parent);
    var L = p.getTotalLength();
    p.setAttribute("stroke-dasharray", L + " " + (L + 10));
    tl.fromTo(p, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.4, ease: "power2.inOut" }, t);
    return p;
  }
  // stamp an object down: big and light to settled
  function stampDown(tl, o, t) {
    tl.fromTo(o.body, { scale: 1.35, opacity: 0, svgOrigin: "0 0" }, { scale: 1, opacity: 1, svgOrigin: "0 0", duration: 0.24, ease: "power3.in" }, t);
  }
  // a mono label inside a vehicle's body (counter-scaled)
  function shipLabel(v, text, dy) {
    var t = S("text", { "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-size": (18 / v.scale).toFixed(1), "font-weight": 600, "letter-spacing": "0.16em", fill: C.ink, stroke: C.paper, "stroke-width": (5 / v.scale).toFixed(1), "paint-order": "stroke" }, v.body);
    t.setAttribute("y", ((dy || 44) / v.scale).toFixed(1));
    t.textContent = text;
    return t;
  }
  function bbox(island) {
    var b = [1e9, 1e9, -1e9, -1e9];
    island.pts.forEach(function (p) { b = [Math.min(b[0], p[0]), Math.min(b[1], p[1]), Math.max(b[2], p[0]), Math.max(b[3], p[1])]; });
    return { x0: b[0], y0: b[1], x1: b[2], y1: b[3], cx: (b[0] + b[2]) / 2, cy: (b[1] + b[3]) / 2 };
  }
  window.C3 = { S: S, pieces: pieces, obj: obj, ART: ART, drawStroke: drawStroke, stampDown: stampDown, shipLabel: shipLabel, bbox: bbox };
})();
