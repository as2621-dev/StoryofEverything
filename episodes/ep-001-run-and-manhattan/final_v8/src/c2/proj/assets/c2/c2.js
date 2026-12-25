// Chapter c2 helpers: small SVG builders on top of the kit (paper fills and filters come from Kit).
(function () {
  var NS = "http://www.w3.org/2000/svg";
  function S(tag, a, p) {
    var e = document.createElementNS(NS, tag);
    for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (p) p.appendChild(e);
    return e;
  }
  var TABS = ["SEED", "ROUTE", "COMPANY", "SIEGE", "TREATY"];
  function paper(st, hex) { return Kit.paperFill(st.top, hex); }
  function filt(st, name) { return Kit.filter(st.top, name); }
  // A numbered step marker: paper disc that "lights" red at tOn.
  function stepMarker(st, tl, n, cx, cy, tIn, tOn) {
    var g = S("g", { filter: filt(st, "pinlift") }, st.top);
    S("circle", { cx: cx, cy: cy, r: 30, fill: paper(st, Kit.C.ivory) }, g);
    var lit = S("circle", { cx: cx, cy: cy, r: 30, fill: paper(st, Kit.C.red), opacity: 0 }, g);
    S("circle", { cx: cx, cy: cy, r: 30, fill: "none", stroke: Kit.C.ink, "stroke-width": 2.5 }, g);
    var num = S("text", { x: cx, y: cy + 13, "text-anchor": "middle", "font-family": "Newsreader", "font-weight": 700, "font-size": 38, fill: Kit.C.ink }, g);
    num.textContent = String(n);
    tl.fromTo(g, { opacity: 0, scale: 0.5, svgOrigin: cx + " " + cy }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.6)", svgOrigin: cx + " " + cy }, tIn);
    tl.fromTo(lit, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out" }, tOn);
    tl.fromTo(num, { fill: Kit.C.ink }, { fill: Kit.C.ivory, duration: 0.25, ease: "power2.out", immediateRender: false }, tOn);
    return g;
  }
  // stroke draw-on for an SVG path/line/circle
  function drawOn(tl, el, t, dur, ease) {
    var L = el.getTotalLength ? el.getTotalLength() : 1000;
    el.setAttribute("stroke-dasharray", L + " " + (L + 2));
    tl.fromTo(el, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.5, ease: ease || "power2.inOut" }, t);
    return L;
  }

  // ---- round 5: re-time v4 scenes to the one-take voice. MAP = [[v4_chapter_s, v5_chapter_s], ...] at every word.
  var MAP = [[0.0, 0.0], [0.43, 1.39], [1.05, 1.85], [1.35, 2.71], [2.37, 3.25], [2.49, 3.41], [2.59, 3.59], [2.87, 3.97], [3.15, 4.19], [3.41, 4.51], [3.71, 4.87], [4.27, 5.67], [4.81, 6.03], [5.15, 6.83], [6.03, 7.41], [6.31, 7.83], [6.89, 8.43], [7.51, 9.11], [7.77, 9.57], [8.21, 10.53], [9.27, 11.11], [9.77, 11.49], [10.09, 11.83], [10.29, 12.13], [10.57, 12.51], [11.05, 13.05], [11.93, 13.55], [12.29, 13.93], [12.59, 14.15], [12.89, 14.41], [13.49, 14.93], [14.15, 15.65], [14.93, 16.23], [15.15, 16.45], [15.47, 16.87], [15.53, 16.97], [15.83, 17.19], [16.19, 18.03], [17.35, 18.61], [17.53, 18.73], [17.67, 18.95], [17.93, 19.13], [18.13, 19.29], [18.43, 19.67], [19.15, 20.19], [19.47, 20.59], [19.97, 20.93], [20.15, 21.03], [20.45, 21.27], [21.27, 21.83], [21.37, 21.91], [21.63, 22.31], [22.09, 22.87], [22.63, 23.45], [23.35, 24.03], [23.75, 24.31], [24.31, 24.63], [24.89, 25.13], [25.57, 25.67], [25.81, 25.91], [26.59, 26.33], [27.17, 27.01], [27.89, 27.59], [28.69, 28.49], [29.47, 28.85], [29.93, 29.33], [30.13, 29.51], [30.21, 29.57], [30.51, 29.91], [31.07, 30.17], [31.33, 30.41], [31.53, 30.69], [31.83, 31.03], [32.79, 31.47], [33.35, 32.21], [33.81, 32.83], [34.23, 33.05], [34.79, 33.33], [35.21, 33.67], [35.57, 33.85], [35.87, 34.09], [36.43, 34.55], [36.79, 34.97], [36.99, 35.13], [39.21, 38.37], [39.93, 38.99], [40.31, 39.37], [41.03, 39.83], [42.23, 41.09], [43.01, 41.71], [43.59, 42.33], [43.95, 42.53], [44.19, 42.85], [44.41, 43.07], [44.91, 43.49], [45.23, 43.83], [45.43, 44.03], [45.61, 44.23], [45.83, 44.45], [46.31, 45.07], [46.67, 45.39], [47.13, 45.85], [47.57, 46.39], [48.19, 47.23], [48.83, 47.85], [49.15, 48.05], [49.49, 48.31], [50.03, 48.93], [50.91, 49.71], [51.77, 50.59], [52.23, 51.13], [52.67, 52.06], [53.53, 52.37], [53.95, 52.87], [54.51, 53.51], [54.87, 53.91], [55.11, 54.17], [55.21, 54.25], [55.37, 54.43], [56.01, 55.42], [56.65, 55.73], [57.03, 56.15], [57.61, 56.55], [58.05, 56.85], [58.33, 57.15], [58.99, 57.63], [59.53, 58.29], [59.77, 58.55], [60.15, 58.91], [60.59, 59.35], [60.89, 59.63], [61.13, 59.91], [62.13, 60.27], [62.45, 60.79], [62.79, 61.75], [63.59, 62.41], [64.37, 62.81], [64.73, 63.07], [64.95, 63.23], [65.23, 63.45], [65.51, 63.67], [65.73, 63.89], [65.93, 64.07], [66.15, 64.25], [66.25, 64.37], [66.67, 64.75], [67.19, 65.09], [67.55, 65.41], [67.83, 65.69], [68.07, 65.99], [68.37, 66.79], [69.81, 67.73], [70.45, 68.25], [71.21, 68.81], [72.55, 70.27], [73.23, 70.83], [74.17, 71.57], [74.67, 71.97], [75.09, 72.19], [75.43, 72.45], [75.81, 72.87], [76.09, 73.09], [78.7, 76.07]];
  function interp(t, i, j) {
    var n = MAP.length;
    if (t <= MAP[0][i]) return MAP[0][j] + (t - MAP[0][i]);
    for (var k = 1; k < n; k++) if (t <= MAP[k][i]) {
      var a = MAP[k - 1], b = MAP[k];
      return a[j] + (t - a[i]) * (b[j] - a[j]) / (b[i] - a[i]);
    }
    return MAP[n - 1][j] + (t - MAP[n - 1][i]);
  }
  function v5(t4) { return interp(t4, 0, 1); }
  function v4(t5) { return interp(t5, 1, 0); }
  // Wrap a scene timeline built in v4 time (local = chapter - s4) into a v5-time timeline: piecewise-linear playhead.
  // `pre(outer)` may add tweens written directly in v5 local time.
  function warp(tl, s4, d4, pre) {
    var s5 = v5(s4), e5 = v5(s4 + d4), d5 = e5 - s5, D = tl.duration();
    var outer = gsap.timeline({ paused: true });
    if (pre) pre(outer, s5);
    var pts = [s5];
    MAP.forEach(function (r) { if (r[1] > s5 + 1e-6 && r[1] < e5 - 1e-6) pts.push(r[1]); });
    pts.push(e5);
    var px = { v: 0 };
    var put = function () { tl.seek(Math.max(0, Math.min(D, px.v)), false); };
    for (var k = 0; k + 1 < pts.length; k++) {
      var a = v4(pts[k]) - s4, b = v4(pts[k + 1]) - s4;
      outer.fromTo(px, { v: a }, { v: b, duration: pts[k + 1] - pts[k], ease: "none", immediateRender: k === 0, onUpdate: put, onStart: put }, pts[k] - s5);
    }
    outer.to({}, { duration: 0.001 }, d5 - 0.001);
    tl.seek(0.001, false); tl.seek(0, false);
    return outer;
  }
  window.C2 = { S: S, TABS: TABS, paper: paper, filt: filt, stepMarker: stepMarker, drawOn: drawOn, v4: v4, v5: v5, warp: warp };
})();
