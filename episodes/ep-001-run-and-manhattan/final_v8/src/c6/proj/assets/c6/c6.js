/* c6 helpers: beaver pelts, a balance, paper flames, paper strips and tags, a paper fence. Built on window.Kit. */
(function () {
  "use strict";
  if (window.C6) return;
  var NS = "http://www.w3.org/2000/svg";
  var TABS = ["SEED", "ROUTE", "COMPANY", "SIEGE", "TREATY"];
  function S(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function D(tag, cls, parent, styles) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (styles) for (var k in styles) e.style[k] = styles[k];
    if (parent) parent.appendChild(e);
    return e;
  }
  function f2(n) { return Math.round(n * 100) / 100; }

  // a stretched beaver pelt (round hoop-stretched skin, top view), centred at 0,0, ~2*r wide
  function peltPieces(g, st, r, flat) {
    var a = [], n = 14, i;
    for (i = 0; i < n; i++) { var t = i / n * Math.PI * 2, k = 1 + 0.06 * Math.sin(i * 2.7) + (i % 4 === 0 ? 0.1 : 0); a.push([Math.cos(t) * r * 0.86 * k, Math.sin(t) * r * k]); }
    var d = a.map(function (p, j) { return (j ? "L" : "M") + f2(p[0]) + "," + f2(p[1]); }).join("") + "Z";
    var outer = S("path", { d: d, fill: Kit.paperFill(st.top, "#7A4E2D"), "stroke-linejoin": "round" }, g);
    S("ellipse", { cx: 0, cy: r * 0.04, rx: r * 0.56, ry: r * 0.7, fill: Kit.paperFill(st.top, "#9A6B3F"), filter: flat ? null : Kit.filter(st.top, "piece") }, g);
    S("path", { d: "M0," + f2(-r * 0.5) + " L0," + f2(r * 0.55), stroke: "#5E3A22", "stroke-width": Math.max(1, r * 0.07), "stroke-linecap": "round", opacity: 0.6 }, g);
    return outer;
  }
  function pelt(st, parent, x, y, r) {
    var g = S("g", { transform: "translate(" + x + "," + y + ")" }, parent);
    var inner = S("g", { filter: Kit.filter(st.top, "pinlift") }, g);
    peltPieces(inner, st, r, true);
    return g;
  }
  // waffle of n pelts in cols, one filtered group, cells are <g> you can fade
  function peltWaffle(st, parent, n, o) {
    var cols = o.cols || 12, size = o.size || 34, gap = o.gap || 10;
    var g = S("g", { transform: "translate(" + (o.x || 0) + "," + (o.y || 0) + ")" }, parent);
    var inner = S("g", { filter: Kit.filter(st.top, "pinlift") }, g), cells = [];
    for (var i = 0; i < n; i++) {
      var cx = (i % cols) * (size + gap) + size / 2, cy = Math.floor(i / cols) * (size + gap) + size / 2;
      var c = S("g", { transform: "translate(" + cx + "," + cy + ")" }, inner), c2 = S("g", null, c);
      peltPieces(c2, st, size / 2, true); cells.push(c2);
    }
    return { el: g, cells: cells, rows: function () { var rows = []; cells.forEach(function (c, i) { var r = Math.floor(i / cols); (rows[r] = rows[r] || []).push(c); }); return rows; } };
  }

  // a balance: pivot at x,y; beam half-length L; pans hang `hang` below the beam ends
  function balance(st, o) {
    var x = o.x, y = o.y, L = o.L || 220, hang = o.hang || 130, post = o.post || 300, pw = o.panW || 120;
    var wood = Kit.paperFill(st.top, "#9A6B3F"), dark = Kit.paperFill(st.top, "#4E3220"), gold = Kit.paperFill(st.top, "#E2AF51"), ochre = Kit.paperFill(st.top, "#C99A4B");
    var piece = Kit.filter(st.top, "piece");
    var g = S("g", { transform: "translate(" + x + "," + y + ")" }, o.parent || st.top);
    var body = S("g", null, g);
    var lifted = S("g", { filter: Kit.filter(st.top, "lift") }, body);
    S("path", { d: "M-80," + (post + 26) + " L80," + (post + 26) + " L60," + post + " L-60," + post + "Z", fill: dark, filter: piece }, lifted);
    S("path", { d: "M-9," + post + " L9," + post + " L7,-10 L-7,-10Z", fill: wood, filter: piece }, lifted);
    var beam = S("g", null, lifted);
    S("path", { d: "M" + (-L) + ",-6 L" + L + ",-6 L" + L + ",6 L" + (-L) + ",6Z", fill: ochre, filter: piece }, beam);
    S("circle", { cx: 0, cy: 0, r: 16, fill: gold, filter: piece }, lifted);
    function pan(side) {
      var pg = S("g", null, lifted);
      S("path", { d: "M0,0 L" + (-pw * 0.5) + "," + hang + " M0,0 L" + (pw * 0.5) + "," + hang, stroke: "#3D3B37", "stroke-width": 2, fill: "none" }, pg);
      S("path", { d: "M" + (-pw * 0.58) + "," + hang + " C" + (-pw * 0.45) + "," + (hang + 34) + " " + (pw * 0.45) + "," + (hang + 34) + " " + (pw * 0.58) + "," + hang + "Z", fill: gold, filter: piece }, pg);
      var items = S("g", { transform: "translate(0," + hang + ")" }, pg);
      return { g: pg, items: items, side: side };
    }
    var pl = pan(-1), pr = pan(1), state = { a: o.angle || 0 };
    function set() {
      var r = state.a * Math.PI / 180;
      beam.setAttribute("transform", "rotate(" + f2(state.a) + ")");
      pl.g.setAttribute("transform", "translate(" + f2(-L * Math.cos(r)) + "," + f2(-L * Math.sin(r)) + ")");
      pr.g.setAttribute("transform", "translate(" + f2(L * Math.cos(r)) + "," + f2(L * Math.sin(r)) + ")");
    }
    set();
    return { el: g, body: body, left: pl, right: pr, x: x, y: y, scale: 1,
      tilt: function (tl, t, a, dur, ease) { tl.to(state, { a: a, duration: dur || 0.9, ease: ease || "back.out(1.4)", onUpdate: set }, t); },
      place: function (tl, t, po) { Kit.place(tl, { body: body, x: x, y: y, scale: 1 }, t, po); } };
  }

  // a flat paper flame, base at 0,0, height h
  function flame(st, parent, x, y, h, seed) {
    var g = S("g", { transform: "translate(" + x + "," + y + ")" }, parent);
    var body = S("g", null, g);
    var lift = S("g", { filter: Kit.filter(st.top, "pinlift") }, body);
    var w = h * 0.42;
    S("path", { d: "M" + (-w) + ",0 C" + (-w * 1.1) + "," + (-h * 0.35) + " " + (-w * 0.3) + "," + (-h * 0.55) + " " + (-w * 0.25) + "," + (-h) + " C" + (w * 0.1) + "," + (-h * 0.62) + " " + (w * 0.5) + "," + (-h * 0.7) + " " + (w * 0.55) + "," + (-h * 0.86) + " C" + (w * 1.1) + "," + (-h * 0.45) + " " + (w * 1.05) + "," + (-h * 0.2) + " " + w + ",0Z", fill: Kit.paperFill(st.top, "#D9772E") }, lift);
    S("path", { d: "M" + (-w * 0.5) + ",0 C" + (-w * 0.6) + "," + (-h * 0.25) + " " + (-w * 0.1) + "," + (-h * 0.4) + " " + (-w * 0.05) + "," + (-h * 0.62) + " C" + (w * 0.25) + "," + (-h * 0.4) + " " + (w * 0.6) + "," + (-h * 0.25) + " " + (w * 0.5) + ",0Z", fill: Kit.paperFill(st.top, "#E2AF51"), filter: Kit.filter(st.top, "piece") }, lift);
    return { el: g, body: body, wob: lift, x: x, y: y, scale: 1, seed: seed };
  }

  // an HTML paper sheet with text: {x, y, w, h, color, text, cls, rot, size, textColor, align}
  function sheet(st, o) {
    var el = D("div", "c6-sheet", o.parent || st.layer, { position: "absolute", left: o.x + "px", top: o.y + "px" });
    if (o.w) el.style.width = o.w + "px";
    if (o.h) el.style.height = o.h + "px";
    var sh = D("div", "kit-sheet", el, { backgroundColor: o.color || "#EFE9D9", backgroundImage: "url(" + Kit.texture("fibre") + ")", filter: Kit.filter(st.svg, o.filter || "cut"), borderRadius: (o.radius == null ? 3 : o.radius) + "px" });
    if (o.clip) sh.style.clipPath = o.clip;
    var tx = D("div", "c6-sheet-text " + (o.serif ? "" : "kit-mono"), el, { position: "relative", padding: o.pad || "12px 20px 11px", color: o.textColor || "#242018", fontSize: (o.size || 22) + "px", fontWeight: o.serif ? 700 : 600, letterSpacing: o.serif ? "-0.01em" : "0.16em", lineHeight: 1.15, textAlign: o.align || "left", whiteSpace: o.wrap ? "normal" : "nowrap" });
    tx.style.fontFamily = o.serif ? '"Newsreader", serif' : '"IBM Plex Mono", monospace';
    if (o.html) tx.innerHTML = o.html; else tx.textContent = o.text || "";
    if (o.rot) gsap.set(el, { rotation: o.rot });
    return { el: el, sheet: sh, text: tx };
  }

  // marker row: five numbered paper discs on a dotted line
  function markers(st, o) {
    var g = S("g", { transform: "translate(" + o.x + "," + o.y + ")" }, st.top), n = 5, gap = o.gap || 96, items = [];
    S("path", { d: "M0,0 L" + ((n - 1) * gap) + ",0", stroke: o.lineColor || "#8C9BA5", "stroke-width": 3, "stroke-dasharray": "0.1 9", "stroke-linecap": "round", fill: "none" }, g);
    for (var i = 0; i < n; i++) {
      var m = S("g", { transform: "translate(" + (i * gap) + ",0)" }, g);
      var inner = S("g", { filter: Kit.filter(st.top, "pinlift") }, m);
      var disc = S("circle", { r: 24, fill: Kit.paperFill(st.top, o.fill || "#22313D"), stroke: o.ring || "#8C9BA5", "stroke-width": 2.5 }, inner);
      var t = S("text", { y: 9, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-weight": 700, "font-size": 24, fill: o.textColor || "#8C9BA5" }, inner);
      t.textContent = String(i + 1);
      items.push({ g: m, disc: disc, text: t });
    }
    return { el: g, items: items };
  }

  window.C6 = { TABS: TABS, S: S, D: D, f2: f2, pelt: pelt, peltPieces: peltPieces, peltWaffle: peltWaffle, balance: balance, flame: flame, sheet: sheet, markers: markers };
})();
