// c1 helpers (deterministic; all motion is tweens on the scene timeline)
(function () {
  function xf(el, p) { el.setAttribute("transform", "translate(" + p.x.toFixed(2) + "," + p.y.toFixed(2) + ") rotate(" + (p.r || 0).toFixed(2) + ") scale(" + p.s.toFixed(4) + ")"); }
  // camera-style move of a kit cutout's outer transform; chains in time order
  function move(tl, o, t, dur, to, ease) {
    var from = o.__st || { x: o.x, y: o.y, s: o.scale, r: o.rotate || 0 };
    var tgt = Object.assign({}, from, to), p = Object.assign({}, from);
    o.__st = tgt;
    tl.fromTo(p, from, Object.assign({}, tgt, { duration: dur, ease: ease || "power3.inOut", immediateRender: false, onUpdate: function () { xf(o.el, p); } }), t);
  }
  // typewriter: reveals text one character at a time (stepped, like keys)
  function type(tl, el, text, t, dur) {
    el.textContent = "";
    var p = { n: 0 };
    tl.fromTo(p, { n: 0 }, { n: text.length, duration: dur, ease: "none", immediateRender: false, onUpdate: function () { el.textContent = text.slice(0, Math.floor(p.n + 0.0001)); } }, t);
  }
  function S(tag, attrs, parent) {
    var e = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function D(cls, parent, css) {
    var e = document.createElement("div"); if (cls) e.className = cls;
    if (css) Object.assign(e.style, css);
    if (parent) parent.appendChild(e);
    return e;
  }
  // a hand-made paper sheet in the HTML layer (texture + cut edge), text goes above it unfiltered
  function sheet(st, parent, color) {
    return D("kit-sheet", parent, { backgroundColor: color, backgroundImage: "url(" + Kit.texture("fibre") + ")", filter: Kit.filter(st.svg, "cut") });
  }
  // draw a stroke on (stroke-dashoffset), for hand-ruled lines
  function drawLine(tl, el, t, dur, ease) {
    var L = el.getTotalLength();
    el.setAttribute("stroke-dasharray", L + " " + L);
    tl.fromTo(el, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: dur, ease: ease || "power2.inOut" }, t);
  }
  window.C1 = { xf: xf, move: move, type: type, S: S, D: D, sheet: sheet, drawLine: drawLine };
})();
// round-2 additions
(function () {
  // an SVG group camera: world point (cx,cy) lands at screen (960,540) at zoom s; chains in time order
  function cam(g, init) {
    var st = Object.assign({ s: 1, cx: 960, cy: 540 }, init || {}), p = Object.assign({}, st);
    function w() { g.setAttribute("transform", "translate(960,540) scale(" + p.s.toFixed(4) + ") translate(" + (-p.cx).toFixed(2) + "," + (-p.cy).toFixed(2) + ")"); }
    w();
    return { to: function (tl, t, dur, to, ease) {
      var from = Object.assign({}, st), tgt = Object.assign({}, st, to); st = tgt;
      tl.fromTo(p, from, Object.assign({}, tgt, { duration: dur, ease: ease || "power3.inOut", immediateRender: false, onUpdate: w }), t);
    } };
  }
  // a small paper name plate in the HTML layer, centred on x
  function plate(st, x, y, text, color, w) {
    w = w || 300;
    var el = C1.D(null, st.layer, { position: "absolute", left: (x - w / 2) + "px", top: y + "px", width: w + "px", height: "44px" });
    var sh = C1.sheet(st, el, "#EFE6D2"); Object.assign(sh.style, { position: "absolute", inset: "0", borderRadius: "4px" });
    var tx = C1.D("kit-mono", el, { position: "absolute", inset: "0", display: "flex", alignItems: "center", justifyContent: "center",
      fontFamily: "IBM Plex Mono, monospace", fontWeight: 600, fontSize: "20px", letterSpacing: "0.16em", color: color });
    tx.textContent = text;
    return el;
  }
  Object.assign(window.C1, { cam: cam, plate: plate });
})();
// round-3 retime: round-2 global seconds -> round-3 global seconds (word anchors from the two packets)
(function () {
  var A = [[25.98,34.43],[27.3,35.8],[27.7,36.2],[28.2,36.7],[28.8,37.5],[29.2,37.8],[29.4,38.1],[30.0,38.7],[30.5,39.3],[31.2,39.8],
    [31.5,40.2],[31.8,40.4],[33.62,42.10],[34.0,42.3],[34.52,42.9],[35.4,43.8],[36.0,44.4],[36.8,45.2],[37.0,45.4],[37.6,46.0],
    [38.1,46.6],[38.5,46.9],[38.9,47.2],[40.52,48.92],[41.0,49.3],[41.7,50.1],[42.5,50.8],[43.0,51.4],[43.3,51.7],[45.0,53.18],
    [50.22,56.51],[52.22,58.51],[52.6,58.8],[53.4,59.8],[54.2,60.6],[54.7,61.2],[55.0,61.6],[55.9,62.2],[56.7,63.0],[57.4,63.4],
    [57.6,63.6],[58.2,64.1],[58.5,64.4],[58.9,65.2],[59.1,65.5],[59.3,65.7],[59.7,66.1],[60.1,66.5],[60.3,66.6],[60.8,67.1],
    [61.48,67.80],[61.9,68.2],[62.5,68.9],[63.2,69.6],[63.6,70.1],[64.2,70.8],[64.5,71.1],[65.4,71.9],[66.0,72.7],[66.4,73.1],
    [67.2,73.8],[68.1,74.3],[68.8,75.0],[69.5,75.8],[70.78,77.10],[71.7,78.5],[72.8,79.7],[74.1,80.8],[75.8,82.3],[76.4,82.8],
    [78.0,84.4],[79.3,85.6],[79.9,86.16],[80.1,86.7],[80.4,86.9],[81.5,88.2],[82.3,89.1],[83.1,90.0],[84.1,91.1],[85.4,92.2],[87.8167,94.6167]];
  function R(g) {
    if (g <= A[0][0]) return g + (A[0][1] - A[0][0]);
    for (var i = 1; i < A.length; i++) if (g <= A[i][0]) {
      var a = A[i - 1], b = A[i]; return a[1] + (g - a[0]) * (b[1] - a[1]) / (b[0] - a[0]);
    }
    var z = A[A.length - 1]; return g + (z[1] - z[0]);
  }
  window.C1.R = R;
})();
