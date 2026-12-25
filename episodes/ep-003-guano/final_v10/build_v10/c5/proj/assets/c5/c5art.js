/* c5 one-off art, drawn in the same cut-paper style as shared/art.js (WG.draw pieces, paper fills, kit filters).
 * Only things the shared art does not have: gaslights, the lecture hall, the nitrate crystals, the lab apparatus,
 * the Oppau factory, the wheat chart. Deterministic. Global: window.C5. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", P = WG.P;
  function S(tag, a, parent) { var e = document.createElementNS(NS, tag); if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; }
  function f2(n) { return Math.round(n * 100) / 100; }

  // A cut-out object compatible with Kit.place / Kit.exit / Kit.wobble, holding WG.draw pieces.
  function art(parent, o, pieces) {
    var s = o.scale || 1, fx = o.flip ? -1 : 1;
    var outer = S("g", { transform: "translate(" + f2(o.x || 0) + "," + f2(o.y || 0) + ") scale(" + f2(s * fx) + "," + f2(s) + ")" }, parent);
    var body = S("g", null, outer), wob = S("g", null, body);
    var a = S("g", { filter: o.paper === false ? null : Kit.filter(parent, "lift") }, wob);
    var ob = { el: outer, body: body, wob: wob, art: a, x: o.x || 0, y: o.y || 0, scale: s, parts: {} };
    WG.draw(a, pieces, ob.parts);
    ob.place = function (tl, t, po) { Kit.place(tl, ob, t, po); return ob; };
    ob.out = function (tl, t, eo) { Kit.exit(tl, t, ob, Object.assign({ style: "lift" }, eo || {})); return ob; };
    ob.wobble = function (tl, t, dur, wo) { Kit.wobble(tl, ob, t, dur, wo); return ob; };
    return ob;
  }

  // Wall gaslight: brass bracket, frosted tulip globe, a real flame, warm halo. Origin = wall plate. ~200 tall at scale 1.
  function gaslight() {
    return [
      { circle: [78, -104, 92], fill: P.goldCore, solid: true, filter: "glow", opacity: 0.5, name: "halo" },
      { rect: [-16, -34, 32, 68, 6], fill: P.goldDeep },
      { circle: [0, 0, 7], fill: P.wood },
      { d: "M0,0 C46,2 70,-6 78,-40", stroke: P.goldDeep, sw: 10 },
      { d: "M0,0 C46,2 70,-6 78,-40", stroke: P.gold, sw: 4, flat: true },
      { rect: [64, -58, 28, 18, 3], fill: P.goldDeep },
      { d: "M78,-62 C66,-76 70,-96 78,-114 C86,-96 90,-76 78,-62Z", fill: P.goldBright, name: "flame" },
      { d: "M78,-66 C73,-76 75,-88 78,-98 C81,-88 83,-76 78,-66Z", fill: P.goldCore, flat: true, name: "core" },
      { d: "M56,-58 C34,-76 34,-130 52,-152 L104,-152 C122,-130 122,-76 100,-58Z", fill: P.ivory, opacity: 0.62 },
      { d: "M56,-58 C34,-76 34,-130 52,-152 L104,-152 C122,-130 122,-76 100,-58Z", stroke: P.goldDeep, sw: 3, flat: true },
      { rect: [48, -160, 60, 10, 3], fill: P.goldDeep }
    ];
  }

  // Nitrate crystal cluster (caliche): white-blue angular shards with a steel edge (not chalky guano).
  function crystal(seed) {
    var r = Kit.rng(seed || 3), pcs = [];
    for (var i = 0; i < 4; i++) {
      var x = (i - 1.5) * 14 + (r() - 0.5) * 6, h = 26 + r() * 26, w = 9 + r() * 5, lean = (r() - 0.5) * 16;
      pcs.push({ d: "M" + f2(x - w) + ",0 L" + f2(x - w * 0.6 + lean * 0.4) + "," + f2(-h * 0.8) + " L" + f2(x + lean) + "," + f2(-h) + " L" + f2(x + w * 0.7 + lean * 0.4) + "," + f2(-h * 0.75) + " L" + f2(x + w) + ",0Z",
        fill: i % 2 ? "#DDE6EA" : "#F2F6F7", stroke: "#7F97A6", sw: 2 });
    }
    return pcs;
  }

  // Draw-on helper for a stroked path element (stroke-dashoffset on a plain proxy).
  function drawOn(tl, path, t, dur, ease) {
    var L = path.getTotalLength(), px = { v: 0 };
    path.setAttribute("stroke-dasharray", f2(L) + " " + f2(L + 10)); path.setAttribute("stroke-dashoffset", f2(L));
    tl.fromTo(px, { v: 0 }, { v: 1, duration: dur, ease: ease || "power1.inOut", immediateRender: false,
      onUpdate: function () { path.setAttribute("stroke-dashoffset", f2(L * (1 - px.v))); } }, t);
    return L;
  }

  // Move an element along a polyline (absolute svg coords) with per-segment durations. Writes transform.
  function travel(tl, el, t, pts, durs, sc) {
    var px = { v: 0 }, total = durs.reduce(function (a, b) { return a + b; }, 0), acc = [0];
    durs.forEach(function (d, i) { acc.push(acc[i] + d); });
    function at(v) {
      var tt = v * total, i = 0; while (i < durs.length - 1 && tt > acc[i + 1]) i++;
      var k = Math.min(1, Math.max(0, (tt - acc[i]) / durs[i])); k = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      var s = sc ? sc[i] + (sc[i + 1] - sc[i]) * k : 1;
      return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k, s];
    }
    var p0 = at(0); el.setAttribute("transform", "translate(" + f2(p0[0]) + "," + f2(p0[1]) + ") scale(" + f2(p0[2]) + ")");
    tl.fromTo(px, { v: 0 }, { v: 1, duration: total, ease: "none", immediateRender: false, onUpdate: function () {
      var p = at(px.v); el.setAttribute("transform", "translate(" + f2(p[0]) + "," + f2(p[1]) + ") scale(" + f2(p[2]) + ")");
    } }, t);
  }

  window.C5 = { S: S, f2: f2, art: art, gaslight: gaslight, crystal: crystal, drawOn: drawOn, travel: travel };
})();
