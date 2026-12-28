/* ep-006 "The Dot": what this film has that the Cable did not. window.GPS, load after v4/space.js and v6/sizes.js.
 * Everything is a pure function of time, like the rest of the library.
 *   W(p, "words", n) / WE(...)     start / end of the n-th time these words are said in paragraph p (window.EPW, seconds of the part)
 *   open(id, opts)                 V4.scene on this scene's own span (window.EPH), with its paper wipe
 *   sky(parent, kind, {dy})        torn sheets of sky: day, dawn, dusk, night, storm, space
 *   dot(parent)                    THE DOT: .at(x, y, {r: radius of the pale circle, s, o, co, t})
 *   clock(parent, R, o) .set(minutes, seconds)   watch(parent, R)   hourglass(parent, h) .paint(u)
 *   sat(parent, w) .at(x, y, {s, r, o, eye, lx, ly})   the GPS satellite; its eye opens with eye 0..1 and looks towards lx, ly
 *   fleet(back, front, o) .paint(t, cx, cy, R, lon, lat, share) -> [[x, y, depth], ...]   thirty satellites on six paths, 4.17 Earth radii out
 *   sputnik(parent, r)   street(parent)   car(parent, x, y, colour)   phone(parent, h)   mini(parent, h)
 *   ruler(parent, w) .paint(x, y, heading0, L, curl, u)   dim(parent, o) .paint(x0, y0, x1, y1, u)   pulse(parent, o) .paint(t, x, y, R, a)
 *   cross(parent, r) .at(x, y, {u})   bubble(parent, w, h, side)   rain(parent, o) .paint(t, a)   bolt(parent, pts)   hyper(a, b, d, n) */
(function () {
  "use strict";
  var C = V4.C, E = V4.E, S = V4.S, f2 = V4.f2, seg = V4.seg, mix = V4.mix, clamp = V4.clamp, land = V4.land, xf = V4.xf, op = V4.op, rr = V4.rr, D2 = Math.PI / 180;
  var BLUE = "#2E7CC8", GOLD = "#F4C95D";
  var paper = function (el, c) { return Kit.paperFill(V4.stageOf(el).svg, c); }, lift = function (el) { return Kit.filter(V4.stageOf(el).svg, "lift"); };

  // ------------------------------------------------------------------ words and scenes
  function tok(s) { return s.toLowerCase().replace(/’/g, "'").replace(/-/g, " ").replace(/,/g, "").match(/[a-z0-9']+/g) || []; }
  function find(p, s, n, end) {
    var L = (window.EPW || {})[p], q = tok(s), k = 0; if (!L) throw new Error("GPS.W: paragraph " + p + " is not in this part");
    for (var i = 0; i + q.length <= L.length; i++) if (q.every(function (w, j) { return L[i + j][0] === w; }) && ++k === (n || 1)) return end ? L[i + q.length - 1][2] : L[i][1];
    throw new Error("GPS.W: paragraph " + p + " does not say '" + s + "' " + (n || 1) + " time(s)");
  }
  function open(id, o) { var h = window.EPH[id], sc = V4.scene(id, h[1] - h[0], Object.assign({ t0: h[0], date: "" }, o || {})); sc.A = h[0]; sc.B = h[1]; if (h[2]) V4.wipe(sc, h[2]); return sc; }

  // ------------------------------------------------------------------ the sky
  var SKY = {
    day: ["#F6E7C3", [["#EFEAD3", 760, 0.4], ["#DCE6D9", 600, 1.7], ["#C3DADB", 430, 3.0], ["#A9CAD4", 240, 4.2], ["#95BCCB", 40, 0.9]]],
    dawn: ["#F4D9A6", [["#F2E2C2", 740, 0.6], ["#E6E3CF", 590, 2.2], ["#CBDAD6", 420, 3.3], ["#AFCAD2", 230, 4.4], ["#96B8C6", 40, 1.2]]],
    dusk: ["#EBB27C", [["#D99A7C", 740, 0.7], ["#A97B86", 580, 2.1], ["#6F6C8B", 410, 3.2], ["#43587A", 230, 0.2], ["#2B4262", 60, 1.6]]],
    night: ["#2F4C68", [["#25405B", 790, 0.7], ["#1C334C", 610, 2.1], ["#152940", 410, 3.3], ["#102033", 190, 4.4]]],
    storm: ["#AEBBBE", [["#9BAAB0", 740, 0.4], ["#87979F", 570, 1.7], ["#73848F", 390, 3.0], ["#61727E", 200, 4.2]]],
    space: ["#16293E", [["#112134", 820, 0.7], ["#0D1A2A", 540, 2.1], ["#0A1522", 250, 3.3]]]
  };
  function sky(parent, kind, o) {
    o = o || {}; var q = SKY[kind], g = S("g", null, parent), x0 = o.x0 == null ? -500 : o.x0, x1 = o.x1 == null ? 2420 : o.x1, top = o.top == null ? -1600 : o.top;
    S("rect", { x: x0, y: top, width: x1 - x0, height: 1700 - top, fill: paper(parent, q[0]) }, g);
    SPACE.sheets(V4.stageOf(parent), g, q[1].map(function (r) { return [r[0], r[1] + (o.dy || 0), r[2]]; }), { x0: x0, x1: x1, top: top }); return g;
  }
  // a star with eight points and a soft light; at(x, y, {s, o, t})
  function star(parent, r, col) {
    var g = S("g", null, parent), gl = V4.glow(g, "warm", r * 3.4), a = S("path", { fill: col || GOLD }, g), b = S("path", { fill: "#FFF7DF" }, g), d = function (R, k) { var s = ""; for (var i = 0; i < 8; i++) { var q = i * 45 * D2, m = (i + 0.5) * 45 * D2, L = i % 2 ? R * 0.42 : R; s += (i ? " L" : "M") + f2(L * Math.sin(q)) + "," + f2(-L * Math.cos(q)) + " L" + f2(R * k * Math.sin(m)) + "," + f2(-R * k * Math.cos(m)); } return s + " Z"; };
    a.setAttribute("d", d(r, 0.17)); b.setAttribute("d", d(r * 0.5, 0.2)); gl.at(0, 0, 0.8, 1);
    return { g: g, at: function (x, y, q) { q = q || {}; xf(g, x, y, { s: (q.s == null ? 1 : q.s) * (1 + 0.05 * Math.sin((q.t || 0) * 2.3)), o: q.o }); gl.at(0, 0, 0.7 + 0.2 * Math.sin((q.t || 0) * 1.9), 1); return this; } };
  }

  // cut v3: how bright a star is just now, 0..1, uneven like the real ones; k: another star, another rhythm
  function flick(t, k) { k = k || 0; return 0.5 + 0.5 * Math.sin(t * (6.4 + 0.9 * Math.sin(k * 7.1)) + 1.7 * Math.sin(t * (2.6 + 0.5 * Math.sin(k * 3.3)) + k * 2.1) + k * 1.7); }
  function spark(R, q) { return "M0," + f2(-R) + " L" + f2(q) + "," + f2(-q) + " L" + f2(R) + ",0 L" + f2(q) + "," + f2(q) + " L0," + f2(R) + " L" + f2(-q) + "," + f2(q) + " L" + f2(-R) + ",0 L" + f2(-q) + "," + f2(-q) + " Z"; }
  // the star above, twinkling: long thin rays flare up and sink, its light swells, small sparkles come and go round it. at(x, y, {s, o, t, a: 0..1 how strongly, f: 0..1 at least this bright now})
  function twinkle(parent, r) {
    var g = S("g", null, parent), gl = V4.glow(g, "warm", r * 5), r1 = S("path", { fill: "#FFE9AE" }, g), r2 = S("path", { fill: "#FFF3CF", transform: "rotate(45)" }, g), b = star(g, r), sp = [], h = function (n) { var v = Math.sin(n * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };
    for (var i = 0; i < 8; i++) sp.push(S("path", { fill: "#FFF6DC" }, g));
    return { g: g, at: function (x, y, q) {
      q = q || {}; var t = q.t || 0, a = q.a == null ? 1 : q.a, f = Math.max(flick(t, 0), q.f || 0), e = Math.max(flick(t, 1), 0.9 * (q.f || 0)); xf(g, x, y, { s: q.s, o: q.o }); gl.at(0, 0, 0.55 + 0.45 * a * f, 0.72 + 0.4 * a * f); b.at(0, 0, { s: 1 + 0.2 * a * (f - 0.4), t: t });
      r1.setAttribute("d", spark(r * (1.05 + 1.5 * a * f), r * 0.055)); op(r1, 0.35 + 0.65 * f); r2.setAttribute("d", spark(r * (0.5 + 1.0 * a * e), r * 0.05)); op(r2, 0.25 + 0.6 * e);
      sp.forEach(function (p, i) { var P = 1.25 + 0.17 * (i % 4), c = (t + i * 0.61) / P, n = Math.floor(c), u = (c - n) / 0.55, k = u < 1 ? Math.sin(Math.PI * u) : 0, an = 6.283 * h(n * 3 + i * 17), R = r * (1.25 + 1.5 * h(n * 5 + i * 29)), z = r * (0.16 + 0.16 * h(n + i * 41)) * k; op(p, a * k); p.setAttribute("d", spark(Math.max(0.1, z), z * 0.18)); p.setAttribute("transform", "translate(" + f2(R * Math.cos(an)) + "," + f2(R * Math.sin(an)) + ")"); });
      return this; } };
  }
  // n small stars that twinkle one by one; skip(x, y): true where words stand
  function twinkles(parent, seed, n, b, skip) { var r = Kit.rng(seed), L = [], i, x, y; for (i = 0; i < n; i++) { var k = 7 + 10 * r(); do { x = b[0] + (b[2] - b[0]) * r(); y = b[1] + (b[3] - b[1]) * r(); } while (skip && skip(x, y)); L.push([S("path", { d: spark(k, k * 0.17), fill: i % 3 ? "#EAF2F2" : "#FBE7B2" }, parent), x, y, i * 1.37 + 5 * r()]); } return function (t, a) { L.forEach(function (q) { var f = flick(t, q[3]); xf(q[0], q[1], q[2], { s: 0.35 + 0.95 * f, o: (a == null ? 1 : a) * (0.25 + 0.75 * f) }); }); }; }
  // the light of a star on the water: short gold strokes under it, wider towards us. paint(t, x, a)
  function glint(parent, y0, y1, w, n) { var p = []; for (var i = 0; i < n; i++) p.push(S("path", { fill: "none", stroke: "#F7D98A", "stroke-width": f2(3.5 + 4 * i / n), "stroke-linecap": "round" }, parent)); return { paint: function (t, x, a) { p.forEach(function (e, i) { var u = i / (n - 1), f = flick(t * 0.9, i * 2.3), W = w * (0.18 + 0.82 * u) * (0.25 + 0.75 * f), X = x + w * 0.16 * (0.3 + u) * Math.sin(t * 1.7 + i * 2.1), Y = mix(y0, y1, Math.pow(u, 1.25)); e.setAttribute("d", "M" + f2(X - W / 2) + "," + f2(Y) + " Q" + f2(X) + "," + f2(Y + 5) + " " + f2(X + W / 2) + "," + f2(Y)); op(e, a * (0.25 + 0.6 * f) * (1 - 0.45 * u)); }); } }; }
  // the chapter's own icon, top right, stays lit: raised, a little larger, in a gold light that breathes. Open the scene with {active: i}; from: on the chapter card, when Kit.setReason lights it
  function lit(sc, i, from) {
    var it = sc.st.reasons.items[i], h = document.createElement("div"); h.style.cssText = "position:absolute;left:" + (i * 82 - 31) + "px;top:-37px;width:132px;height:132px;background:radial-gradient(closest-side, rgba(255,216,112,1), rgba(255,206,92,0.8) 60%, rgba(255,205,90,0) 100%);"; sc.st.reasons.el.insertBefore(h, sc.st.reasons.el.firstChild);
    sc.on(function (t) { var b = 0.5 + 0.5 * Math.sin((t - sc.A) * 3.2 - 1.2), a = from == null ? 1 : seg(t, from + 0.05, from + 0.4); h.style.opacity = f2(a * (0.6 + 0.4 * b)); h.style.transform = "scale(" + f2(0.92 + 0.12 * b) + ")"; if (from == null) it.el.style.transform = "translate(0px,-7px) scale(" + f2(1.1 + 0.05 * b) + ")"; }, -1, sc.B + 1);
  }

  // a second icon lit beside the chapter's own, from t0 to t1; without its name, because the two names would lie over each other
  function lit2(sc, i, t0, t1) {
    var it = sc.st.reasons.items[i], mute = it.sheet.style.backgroundColor, h = document.createElement("div"); h.style.cssText = "position:absolute;left:" + (i * 82 - 31) + "px;top:-37px;width:132px;height:132px;background:radial-gradient(closest-side, rgba(255,216,112,1), rgba(255,206,92,0.8) 60%, rgba(255,205,90,0) 100%);"; sc.st.reasons.el.insertBefore(h, sc.st.reasons.el.firstChild);
    sc.on(function (t) { var b = 0.5 + 0.5 * Math.sin((t - sc.A) * 3.2 - 1.2), a = seg(t, t0, t0 + 0.35) * (1 - seg(t, t1 - 0.35, t1)); h.style.opacity = f2(a * (0.6 + 0.4 * b)); h.style.transform = "scale(" + f2(0.92 + 0.12 * b) + ")"; it.el.style.transform = "translate(0px," + f2(-7 * a) + "px) scale(" + f2(1 + a * (0.1 + 0.05 * b)) + ")"; it.rim.style.opacity = f2(a); it.sheet.style.backgroundColor = "color-mix(in srgb, " + C.ivory + " " + Math.round(100 * a) + "%, " + mute + ")"; it.icon.style.filter = "grayscale(" + f2(1 - a) + ") opacity(" + f2(0.42 + 0.58 * a) + ")"; }, -1, sc.B + 1);
  }

  // ------------------------------------------------------------------ the dot
  function dot(parent, o) {
    o = o || {}; var g = S("g", null, parent), pale = S("circle", { fill: BLUE, "fill-opacity": o.fill == null ? 0.2 : o.fill, stroke: BLUE, "stroke-opacity": 0.85, "stroke-width": o.sw || 5 }, g), wave = S("circle", { fill: "none", stroke: BLUE, "stroke-width": 5 }, g), core = S("g", { filter: lift(parent) }, g);
    S("circle", { r: 27, fill: "#FFFFFF" }, core); S("circle", { r: 19, fill: o.color || BLUE }, core);
    return { g: g, pale: pale, core: core, at: function (x, y, q) {
      q = q || {}; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")"); op(g, q.o == null ? 1 : q.o); var s = q.s == null ? 1 : q.s, r = q.r || 0;
      core.setAttribute("transform", "scale(" + (Math.round(s * 1000) / 1000) + ")"); op(core, s > 0.01 ? (q.do == null ? 1 : q.do) : 0); pale.setAttribute("r", f2(Math.max(0.1, r))); op(pale, r > 1 ? (q.co == null ? 1 : q.co) : 0);
      if (q.t != null) { var u = (q.t * 0.55) % 1; wave.setAttribute("r", f2(s * (27 + 46 * E.out2(u)))); op(wave, 0.55 * (1 - u) * (s > 0.5 ? 1 : 0)); } else op(wave, 0);
      return this; } };
  }

  // ------------------------------------------------------------------ clocks
  var ROM = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"];
  function clock(parent, R, o) {
    o = Object.assign({ rim: "#C39A4C", rim2: "#8D6A2C", face: "#F9F3E3", ink: "#2A2620", hand: "#26221C", num: "roman", w: 1.12 }, o || {});
    var g = S("g", null, parent), i, d5 = "", d1 = "";
    S("circle", { r: f2(R * o.w), fill: paper(parent, o.rim2), filter: lift(parent) }, g); S("circle", { r: f2(R * (1 + (o.w - 1) * 0.7)), fill: paper(parent, o.rim) }, g); S("circle", { r: f2(R), fill: paper(parent, o.face), stroke: o.rim2, "stroke-width": f2(R * 0.022) }, g);
    for (i = 0; i < 60; i++) { var a = i * 6 * D2, r0 = R * (i % 5 ? 0.92 : 0.88), r1 = R * 0.965, s = "M" + f2(r0 * Math.sin(a)) + "," + f2(-r0 * Math.cos(a)) + " L" + f2(r1 * Math.sin(a)) + "," + f2(-r1 * Math.cos(a)); if (i % 5) d1 += s; else d5 += s; }
    S("path", { d: d1, stroke: o.ink, "stroke-width": f2(R * 0.012), fill: "none", opacity: 0.75 }, g); S("path", { d: d5, stroke: o.ink, "stroke-width": f2(R * 0.03), fill: "none" }, g);
    if (o.num !== "ticks") for (i = 0; i < 12; i++) { var q = i * 30 * D2, rn = R * (o.num === "roman" ? 0.72 : 0.73), e = V4.txt(g, o.num === "roman" ? ROM[i] : String(i || 12), { size: R * (o.num === "roman" ? 0.19 : 0.235), fill: o.ink, w: 700 }); if (o.num === "roman") e.g.setAttribute("transform", "translate(" + f2(rn * Math.sin(q)) + "," + f2(-rn * Math.cos(q)) + ") rotate(" + i * 30 + ") translate(0," + f2(R * 0.062) + ")"); else e.at(rn * Math.sin(q), -rn * Math.cos(q) + R * 0.082); }
    var hh = S("path", { d: "M" + f2(-R * 0.045) + "," + f2(R * 0.13) + " L" + f2(-R * 0.055) + "," + f2(-R * 0.3) + " L0," + f2(-R * 0.54) + " L" + f2(R * 0.055) + "," + f2(-R * 0.3) + " L" + f2(R * 0.045) + "," + f2(R * 0.13) + " Z", fill: o.hand }, g), mh = S("path", { d: "M" + f2(-R * 0.03) + "," + f2(R * 0.16) + " L" + f2(-R * 0.036) + "," + f2(-R * 0.5) + " L0," + f2(-R * 0.84) + " L" + f2(R * 0.036) + "," + f2(-R * 0.5) + " L" + f2(R * 0.03) + "," + f2(R * 0.16) + " Z", fill: o.hand2 || o.hand }, g);
    var sh = o.sec ? S("path", { d: "M0," + f2(R * 0.2) + " V" + f2(-R * 0.86), stroke: C.red, "stroke-width": f2(R * 0.022), "stroke-linecap": "round", fill: "none" }, g) : null; S("circle", { r: f2(R * 0.055), fill: o.sec ? C.red : o.hand }, g);
    return { g: g, R: R, hh: hh, mh: mh, at: function (x, y, q) { xf(g, x, y, q); return this; }, set: function (m, s) { hh.setAttribute("transform", "rotate(" + f2(((m / 720) % 1) * 360) + ")"); mh.setAttribute("transform", "rotate(" + f2(((m / 60) % 1) * 360) + ")"); if (sh) sh.setAttribute("transform", "rotate(" + f2(((s || 0) * 6) % 360) + ")"); return this; } };
  }
  // Harrison's watch: a silver case with a ring on top, white face, blue hands
  function watch(parent, R) {
    var g = S("g", null, parent); V4.draw(g, [{ d: "M" + -R * 0.1 + "," + -R * 1.1 + " h" + R * 0.2 + " v" + -R * 0.2 + " h" + -R * 0.2 + " Z", fill: "#9AA1A6" }]);
    S("circle", { cy: f2(-R * 1.46), r: f2(R * 0.17), fill: "none", stroke: "#8B9196", "stroke-width": f2(R * 0.062) }, g); S("circle", { cy: f2(-R * 1.46), r: f2(R * 0.17), fill: "none", stroke: "#C9CED1", "stroke-width": f2(R * 0.026) }, g);
    var c = clock(g, R, { rim: "#D5D9DB", rim2: "#878E93", face: "#FBF8EF", hand: "#24426E", w: 1.17, sec: false }), i, d = "";
    for (i = 0; i < 24; i++) { var a = (i * 15 + 7.5) * D2, r = R * 0.5; d += "M" + f2(r * Math.sin(a) - 0.01) + "," + f2(-r * Math.cos(a)) + "h0.02"; }
    var orn = S("path", { d: d, stroke: "#4B4438", "stroke-width": f2(R * 0.028), "stroke-linecap": "round", fill: "none", opacity: 0.5 }, c.g); c.g.insertBefore(orn, c.hh);
    return { g: g, R: R, set: function (m, s) { c.set(m, s); return this; }, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  function hourglass(parent, h) {
    var g = S("g", null, parent), w = h * 0.52, st = V4.stageOf(parent), id = "hg-" + st.ctx.id + "-" + (hourglass.n = (hourglass.n || 0) + 1), X = w * 0.36, Y = h * 0.4, D = "M" + -X + "," + -Y + " H" + X + " C" + X + "," + -Y * 0.4 + " " + w * 0.05 + "," + -Y * 0.22 + " " + w * 0.035 + ",0 C" + w * 0.05 + "," + Y * 0.22 + " " + X + "," + Y * 0.4 + " " + X + "," + Y + " H" + -X + " C" + -X + "," + Y * 0.4 + " " + -w * 0.05 + "," + Y * 0.22 + " " + -w * 0.035 + ",0 C" + -w * 0.05 + "," + -Y * 0.22 + " " + -X + "," + -Y * 0.4 + " " + -X + "," + -Y + " Z";
    V4.draw(g, [{ d: "M" + -w * 0.43 + "," + -Y + " h" + w * 0.07 + " V" + Y + " h" + -w * 0.07 + " Z M" + w * 0.36 + "," + -Y + " h" + w * 0.07 + " V" + Y + " h" + -w * 0.07 + " Z", fill: "#8A5A35" }]);
    S("path", { d: D, fill: "#DDEBEA", opacity: 0.95 }, g); S("path", { d: D }, S("clipPath", { id: id }, st.ctx.defs)); var s = S("g", { "clip-path": "url(#" + id + ")" }, g), a = S("rect", { x: -w, width: 2 * w, fill: "#DDB064" }, s), b = S("path", { fill: "#DDB064" }, s), j = S("rect", { x: -w * 0.012, width: w * 0.024, y: 0, height: Y, fill: "#DDB064" }, s); S("path", { d: D, fill: "none", stroke: "#93A9A8", "stroke-width": h * 0.012 }, g);
    V4.draw(g, [{ d: "M" + -w / 2 + "," + -h / 2 + " H" + w / 2 + " V" + -Y + " H" + -w / 2 + " Z", fill: "#A9713F" }, { d: "M" + -w / 2 + "," + Y + " H" + w / 2 + " V" + h / 2 + " H" + -w / 2 + " Z", fill: "#A9713F" }]);
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; }, paint: function (u) { u = clamp(u, 0, 1); var t = mix(-Y * 0.72, -Y * 0.08, u); a.setAttribute("y", f2(t)); a.setAttribute("height", f2(Math.max(0, -t))); var p = Y * (1 - 0.52 * u); b.setAttribute("d", "M" + -w + "," + Y * 1.1 + " V" + f2(p + Y * 0.1) + " Q0," + f2(p - Y * 0.12) + " " + w + "," + f2(p + Y * 0.1) + " V" + Y * 1.1 + " Z"); op(j, u > 0 && u < 1 ? 1 : 0); return this; } };
  }

  // ------------------------------------------------------------------ satellites
  function eye(parent, w) { // an eye cut from paper; set(open 0..1, look x, look y)
    var g = S("g", null, parent), st = V4.stageOf(parent), id = "ey-" + st.ctx.id + "-" + (eye.n = (eye.n || 0) + 1), h = w * 0.58, D = "M" + -w / 2 + ",0 Q0," + -h + " " + w / 2 + ",0 Q0," + h + " " + -w / 2 + ",0 Z";
    S("path", { d: D }, S("clipPath", { id: id }, st.ctx.defs)); var o = S("g", null, g); S("path", { d: D, fill: "#FFFDF5" }, o); var i = S("g", { "clip-path": "url(#" + id + ")" }, o), ir = S("g", null, i); S("circle", { r: w * 0.2, fill: "#2F5F86" }, ir); S("circle", { r: w * 0.1, fill: "#14202B" }, ir); S("circle", { cx: w * 0.06, cy: -w * 0.07, r: w * 0.04, fill: "#FFFFFF" }, ir); S("path", { d: D, fill: "none", stroke: "#2A2620", "stroke-width": w * 0.05 }, o);
    var c = S("path", { d: "M" + -w / 2 + ",0 Q0," + w * 0.2 + " " + w / 2 + ",0", fill: "none", stroke: "#2A2620", "stroke-width": w * 0.055, "stroke-linecap": "round" }, g);
    return { g: g, set: function (u, x, y) { op(o, u > 0.06 ? 1 : 0); o.setAttribute("transform", "scale(1," + f2(Math.max(0.05, u)) + ")"); op(c, u <= 0.06 ? 1 : 0); ir.setAttribute("transform", "translate(" + f2((x || 0) * w * 0.17) + "," + f2((y || 0) * w * 0.12) + ")"); } };
  }
  function sat(parent, w, o) {
    o = o || {}; var g = S("g", null, parent), h = w * 445 / 1088, gl = o.glow ? V4.glow(g, "teal", w * 0.5) : null, p = V4.pic(g, "gps-sat", { w: w, ax: 0.501, ay: 0.45 }), pl = o.eye ? S("rect", { x: -w * 0.09, y: -w * 0.075, width: w * 0.18, height: w * 0.15, rx: w * 0.02, fill: "#D9B25C" }, g) : null, e = o.eye ? eye(g, w * 0.17) : null; if (gl) gl.at(0, 0, 0.5, 1);
    return { g: g, w: w, h: h, gl: gl, at: function (x, y, q) { q = q || {}; xf(g, x, y, q); if (e) { var u = q.eye == null ? 0 : q.eye; op(e.g, q.eo == null ? 1 : q.eo); op(pl, q.eo == null ? 1 : q.eo); var r = -(q.r || 0) * D2, lx = q.lx || 0, ly = q.ly || 0; e.set(u, lx * Math.cos(r) - ly * Math.sin(r), lx * Math.sin(r) + ly * Math.cos(r)); } return this; } };
  }
  // thirty satellites, six paths, tilted 55 degrees, twice round in a day. back / front: groups behind and in front of the globe
  function fleet(back, front, o) {
    o = o || {}; var N = o.n || 30, K = 26560 / 6371, L = [], i; for (i = 0; i < N; i++) { var pl = i % 6, k = Math.floor(i / 6); L.push({ O: pl * 60 * D2, u: (k * 72 + pl * 24) * D2, a: o.pic === false ? null : V4.pic(back, "gps-sat", { w: o.w || 74 }), b: o.pic === false ? null : V4.pic(front, "gps-sat", { w: o.w || 74 }) }); }
    var ringsB = [], ringsF = []; if (o.rings) for (i = 0; i < 6; i++) { ringsB.push(S("path", { fill: "none", stroke: "#F4EFE2", "stroke-width": 2.2, "stroke-dasharray": "2 11", "stroke-linecap": "round", opacity: 0.32 }, back)); ringsF.push(S("path", { fill: "none", stroke: "#F4EFE2", "stroke-width": 2.6, "stroke-dasharray": "2 11", "stroke-linecap": "round", opacity: 0.6 }, front)); back.insertBefore(ringsB[i], back.firstChild); front.insertBefore(ringsF[i], front.firstChild); }
    var CI = Math.cos(55 * D2), SI = Math.sin(55 * D2), pos = function (O, u) { return [Math.cos(u) * Math.cos(O) - Math.sin(u) * CI * Math.sin(O), Math.cos(u) * Math.sin(O) + Math.sin(u) * CI * Math.cos(O), Math.sin(u) * SI]; };
    var view = function (v, lon, lat) { var a = lon * D2, b = lat * D2, x = -v[0] * Math.sin(a) + v[1] * Math.cos(a), f = v[0] * Math.cos(a) + v[1] * Math.sin(a); return [x, Math.cos(b) * v[2] - Math.sin(b) * f, Math.sin(b) * v[2] + Math.cos(b) * f]; };
    return { K: K, view: view, paint: function (t, cx, cy, R, lon, lat, share, q) {
      q = q || {}; var out = [], n = share == null ? N : share, tw = o.speed == null ? 0.06 : o.speed;
      ringsB.forEach(function (b, i) { var df = "", db = "", pf = false, pb = false, on = q.ring ? q.ring(i) : 1; for (var j = 0; j <= 72 * on; j++) { var p = view(pos(i * 60 * D2, j * 5 * D2), lon, lat), s = f2(cx + p[0] * R * K) + "," + f2(cy - p[1] * R * K); if (p[2] >= 0) { df += (pf ? " L" : " M") + s; pf = true; pb = false; } else { db += (pb ? " L" : " M") + s; pb = true; pf = false; } } b.setAttribute("d", db || "M-99,-99"); ringsF[i].setAttribute("d", df || "M-99,-99"); });
      L.forEach(function (s, i) { var g = i < n ? clamp(n - i, 0, 1) : 0, p = view(pos(s.O, s.u + t * tw), lon, lat), x = cx + p[0] * R * K, y = cy - p[1] * R * K, k = (0.86 + 0.14 * p[2]) * (q.s || 1) * (0.4 + 0.6 * E.back(g)); out.push([x, y, p[2], g]); if (!s.a) return; var r = clamp((x - cx) / (R * K), -1, 1) * 24; s.a.at(x, y, { s: k, r: r, o: p[2] < 0 ? g * (q.bo == null ? 0.75 : q.bo) : 0 }); s.b.at(x, y, { s: k, r: r, o: p[2] >= 0 ? g : 0 }); });
      return out; } };
  }
  function sputnik(parent, r) {
    var g = S("g", null, parent), an = S("g", null, g), b = S("g", null, g); [[-0.62, -2.9, 5.6], [-0.3, -3.3, 4.6], [0.34, -3.3, 4.6], [0.66, -2.9, 5.6]].forEach(function (q, i) { S("path", { d: "M" + f2(q[0] * r) + "," + f2(0.35 * r) + " L" + f2(q[0] * r * 1.1 + (i < 2 ? -1 : 1) * r * (i % 3 ? 0.9 : 2.1)) + "," + f2(r * 4.4), stroke: "#9AA5AC", "stroke-width": f2(r * 0.09), "stroke-linecap": "round" }, an); });
    V4.pic(b, "sputnik-ball", { w: 2.06 * r, ax: 0.5, ay: 0.5, shadow: true }); // cut v3: the polished ball of art/gen10.py; before, it was drawn here
    return { g: g, an: an, open: function (u) { an.setAttribute("transform", "scale(" + f2(Math.max(0.02, u)) + ")"); return this; }, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  // ------------------------------------------------------------------ a street from above, one unit = one foot. Flat colours: it is zoomed far, V4.grain goes over it
  function car(parent, x, y, col, o) { // sixteen feet long, its back at x, its middle at y, driving to the right
    o = o || {}; var g = S("g", { transform: "translate(" + x + "," + y + ")" + (o.flip ? " translate(16,0) scale(-1,1)" : "") }, parent);
    S("path", { d: rr(0.4, -2.6, 16, 6.2, 1.8), fill: "#1B2A33", opacity: 0.28 }, g); S("path", { d: rr(0, -3.1, 16, 6.2, 1.9), fill: col }, g); S("path", { d: "M4.6,-2.5 H9.8 L11.6,-2.7 Q12.4,0 11.6,2.7 L9.8,2.5 H4.6 L3.2,2.7 Q2.5,0 3.2,-2.7 Z", fill: "#2B3A45" }, g); S("path", { d: rr(4.7, -2.3, 5, 4.6, 0.7), fill: col }, g); S("path", { d: rr(5.1, -1.9, 4.2, 3.8, 0.6), fill: "#FFFFFF", opacity: 0.13 }, g);
    S("path", { d: "M15.2,-2.6 h0.7 v1.1 h-0.7 Z M15.2,1.5 h0.7 v1.1 h-0.7 Z", fill: "#FBE9B0" }, g); S("path", { d: "M0.1,-2.5 h0.5 v1.1 h-0.5 Z M0.1,1.4 h0.5 v1.1 h-0.5 Z", fill: "#C03F27" }, g); return g;
  }
  function street(parent, o) {
    o = o || {}; var HS = [], g = S("g", null, parent), R = Kit.rng(o.seed || "ep6-street"), rect = function (x, y, w, h, c, p, q) { return S("path", { d: q ? rr(x, y, w, h, q) : "M" + f2(x) + "," + f2(y) + " h" + f2(w) + " v" + f2(h) + " h" + f2(-w) + " Z", fill: c }, p || g); };
    rect(-700, -600, 1400, 1200, "#CFC7AE");                                             // yards and squares
    var rc = 0, XS = [-450, -150, 150, 450], YS = [-300, 0, 300], ROOF = ["#B9694B", "#C58A5E", "#8F9FA6", "#D9C8A0", "#A65B45", "#7F8E94", "#CDA877", "#9A7B63"];
    // blocks: a lawn, a pavement around it, houses along both long sides
    for (var i = 0; i < 5; i++) for (var j = 0; j < 4; j++) {
      var x0 = -750 + i * 300 + 18, y0 = -600 + j * 300 + 18, w = 264, h = 264; rect(x0, y0, w, h, "#E3D9C0"); rect(x0 + 10, y0 + 10, w - 20, h - 20, "#B7C190");
      var park = i === 1 && j === 1; if (park) { for (var k = 0; k < 26; k++) { var a = x0 + 24 + R() * (w - 48), b = y0 + 24 + R() * (h - 48), r = 7 + 6 * R(); S("circle", { cx: f2(a + 1.6), cy: f2(b + 2), r: f2(r), fill: "#1B2A33", opacity: 0.2 }, g); S("circle", { cx: f2(a), cy: f2(b), r: f2(r), fill: k % 3 ? "#7E9A62" : "#93AC72" }, g); } S("path", { d: "M" + (x0 + 10) + "," + (y0 + 60) + " Q" + (x0 + 130) + "," + (y0 + 150) + " " + (x0 + w - 10) + "," + (y0 + 90), stroke: "#E3D9C0", "stroke-width": 9, fill: "none" }, g); continue; }
      [[y0 + 13, 1], [y0 + h - 13 - 56, -1]].forEach(function (row) { var x = x0 + 13; while (x < x0 + w - 24) { var ww = Math.min(24 + 16 * R(), x0 + w - 13 - x), dd = 48 + 9 * R(), y = row[1] > 0 ? row[0] : row[0] + 56 - dd, c = ROOF[(rc = (rc + 1 + Math.floor(R() * 3)) % ROOF.length)]; if (x0 + w - 13 - x - ww < 20) ww = x0 + w - 13 - x; rect(x + 1.6, y + 2.2, ww, dd, "rgba(27,42,51,0.26)"); rect(x, y, ww, dd, c); HS.push([x, y, ww, dd]); S("path", { d: "M" + f2(x + 1.2) + "," + f2(y + 1.2) + " h" + f2(ww - 2.4) + " v" + f2(dd - 2.4) + " h" + f2(-ww + 2.4) + " Z", fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.28, "stroke-width": 0.9 }, g); var z = R(); if (z < 0.35) { S("circle", { cx: f2(x + ww * 0.62), cy: f2(y + dd * 0.4), r: 4.2, fill: "#7A5A41" }, g); S("circle", { cx: f2(x + ww * 0.62), cy: f2(y + dd * 0.4), r: 2.8, fill: "#9A7656" }, g); } else if (z < 0.75) rect(x + ww * 0.25, y + dd * 0.3, ww * 0.3, dd * 0.2, "#DCE6E6"); rect(x + ww * 0.68, y + dd * 0.72, 3.4, 5.2, "#5E4A3C"); x += ww; } });
      for (var m = 0; m < 5; m++) { var tx = x0 + 34 + m * 48 + 10 * R(), ty = y0 + h / 2 + 22 * (R() - 0.5), tr = 7 + 4 * R(); S("circle", { cx: f2(tx + 1.4), cy: f2(ty + 1.8), r: f2(tr), fill: "#1B2A33", opacity: 0.18 }, g); S("circle", { cx: f2(tx), cy: f2(ty), r: f2(tr), fill: m % 2 ? "#7E9A62" : "#93AC72" }, g); }
    }
    // roads
    XS.forEach(function (x) { rect(x - 18, -600, 36, 1200, "#A9A89E"); S("path", { d: "M" + x + ",-600 V600", stroke: "#F4EFE2", "stroke-width": 0.8, "stroke-dasharray": "8 10", fill: "none" }, g); });
    YS.forEach(function (y) { rect(-700, y - 18, 1400, 36, "#A9A89E"); S("path", { d: "M-700," + y + " H700", stroke: "#F4EFE2", "stroke-width": 0.8, "stroke-dasharray": "8 10", fill: "none" }, g); });
    XS.forEach(function (x) { YS.forEach(function (y) { rect(x - 18, y - 18, 36, 36, "#A9A89E"); [[-27, 0, 1], [18.5, 0, 1], [0, -27, 0], [0, 18.5, 0]].forEach(function (q) { var d = ""; for (var k = -15; k < 15; k += 5.5) d += q[2] ? "M" + (x + q[0]) + "," + (y + k + 1) + " h8.5 v3 h-8.5 Z " : "M" + (x + k + 1) + "," + (y + q[1]) + " v8.5 h3 v-8.5 Z "; S("path", { d: d, fill: "#F4EFE2", opacity: 0.9 }, g); }); }); });
    // trees on the pavement of the middle street, and parked cars
    [-118, -84, -46, 52, 92, 124].forEach(function (x, i) { [[-23, 6.6], [23, 7.2]].forEach(function (q, j) { if ((i + j) % 2 && Math.abs(x) < 60) return; S("circle", { cx: x + j * 13 + 1.2, cy: q[0] + 1.6, r: q[1], fill: "#1B2A33", opacity: 0.22 }, g); S("circle", { cx: x + j * 13, cy: q[0], r: q[1], fill: (i + j) % 2 ? "#7E9A62" : "#8EA96E" }, g); S("circle", { cx: x + j * 13 - 1.6, cy: q[0] - 1.8, r: q[1] * 0.55, fill: "#A5BC84" }, g); }); });
    [[-128, -14, "#5E7F93"], [-104, -14, "#E8E1CF"], [92, -14, "#8C9A78"], [114, -14, "#B8503A"], [-92, 14, "#D9B25C"], [-48, 14, "#5C6B73"], [66, 14, "#E8E1CF"], [100, 14, "#4F7E8C"]].forEach(function (q, i) { car(g, q[0], q[1], q[2], { flip: q[1] < 0 }); });
    return { houses: HS, g: g, at: function (cx, cy, fx, fy, k) { g.setAttribute("transform", "translate(" + f2(cx) + "," + f2(cy) + ") scale(" + (Math.round(k * 1e4) / 1e4) + ") translate(" + f2(-fx) + "," + f2(-fy) + ")"); return this; } };
  }

  // ------------------------------------------------------------------ phones
  // the hand with the phone; .screen: a group whose origin is the middle of the glass, half size .hw x .hh, cut to the glass
  function phone(parent, h) {
    var z = window.V4_SIZES["girl-phone"], k = h / z[2], w = z[1] * k, st = V4.stageOf(parent), id = "ph-" + st.ctx.id + "-" + (phone.n = (phone.n || 0) + 1), g = S("g", null, parent), cx = 552, cy = 740.8, hw = 317 * k, hh = 698 * k;
    S("path", { d: rr(-hw, -hh, 2 * hw, 2 * hh, 68 * k) }, S("clipPath", { id: id }, st.ctx.defs)); var c = S("g", { "clip-path": "url(#" + id + ")" }, g), scr; S("rect", { x: -hw, y: -hh, width: 2 * hw, height: 2 * hh, fill: "#F4EFE2" }, c); scr = S("g", null, c);
    S("image", { href: "assets/" + z[0], x: f2(-cx * k), y: f2(-cy * k), width: f2(w), height: f2(h), preserveAspectRatio: "none" }, g);
    return { g: g, screen: scr, clip: c, hw: hw, hh: hh, k: k, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a small phone drawn in paper, for far shots; .screen as above
  function mini(parent, h) {
    var w = h * 0.5, g = S("g", null, parent), st = V4.stageOf(parent), id = "mp-" + st.ctx.id + "-" + (mini.n = (mini.n || 0) + 1), hw = w * 0.44, hh = h * 0.455; S("path", { d: rr(-w / 2, -h / 2, w, h, w * 0.13), fill: "#1B2732", stroke: "#B9C7CE", "stroke-width": w * 0.03, filter: lift(parent) }, g); S("path", { d: rr(-hw, -hh, 2 * hw, 2 * hh, w * 0.08) }, S("clipPath", { id: id }, st.ctx.defs)); var c = S("g", { "clip-path": "url(#" + id + ")" }, g); S("rect", { x: -hw, y: -hh, width: 2 * hw, height: 2 * hh, fill: "#E9DFC6" }, c);
    S("path", { d: "M" + -hw + "," + -hh * 0.36 + " H" + hw + " M" + -hw + "," + hh * 0.42 + " H" + hw + " M" + -hw * 0.38 + "," + -hh + " V" + hh + " M" + hw * 0.55 + "," + -hh + " V" + hh, stroke: "#FFFDF4", "stroke-width": w * 0.1, fill: "none" }, c); S("path", { d: "M" + -hw + "," + hh * 0.75 + " L" + hw + "," + hh * 0.05, stroke: "#A9C4CE", "stroke-width": w * 0.09, fill: "none" }, c); var s = S("g", null, c);
    return { g: g, screen: s, w: w, h: h, hw: hw, hh: hh, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  // ------------------------------------------------------------------ measures and marks
  // a paper ruler that can lie down round a globe. It starts at x, y, runs in direction `a` (degrees, -90 = up), is L long and bends by `k` (1 / radius, clockwise); u: how much of it is out
  function ruler(parent, w) {
    w = w || 30; var g = S("g", null, parent), e = S("path", { fill: "none", stroke: "#C9A35A", "stroke-width": w + 5, filter: lift(parent) }, g), b = S("path", { fill: "none", stroke: "#F3DFA9", "stroke-width": w }, g), tk = S("path", { fill: "none", stroke: "#4A3B22", "stroke-width": 2.6 }, g);
    return { g: g, paint: function (x, y, a, L, k, u) {
      op(g, u > 0.01 ? 1 : 0); if (u <= 0.01) return [x, y]; var n = Math.max(12, Math.round(L / 9)), px = x, py = y, d = "M" + f2(x) + "," + f2(y), t = "", ds = L * u / n, h = a * D2, every = L / 25;
      for (var i = 1; i <= n; i++) { var m = h + k * ds * (i - 0.5); px += ds * Math.cos(m); py += ds * Math.sin(m); d += " L" + f2(px) + "," + f2(py); }
      for (var s = every; s < L * u - 1; s += every) { var th = h + k * s, X, Y; if (Math.abs(k) < 1e-6) { X = x + s * Math.cos(h); Y = y + s * Math.sin(h); } else { X = x + (Math.sin(th) - Math.sin(h)) / k; Y = y - (Math.cos(th) - Math.cos(h)) / k; } var big = Math.round(s / every) % 5 === 0, q = big ? 0.42 : 0.18; t += "M" + f2(X - Math.sin(th) * -w * 0.48) + "," + f2(Y + Math.cos(th) * -w * 0.48) + " L" + f2(X - Math.sin(th) * -w * (0.48 - q - 0.12)) + "," + f2(Y + Math.cos(th) * -w * (0.48 - q - 0.12)); }
      e.setAttribute("d", d); b.setAttribute("d", d); tk.setAttribute("d", t || "M-99,-99"); return [px, py]; } };
  }
  // a measure with a tick at each end
  function dim(parent, o) { o = o || {}; var w = o.w || 7, p = S("path", { fill: "none", stroke: o.color || C.red, "stroke-width": w, "stroke-linecap": "round", "stroke-dasharray": o.dash || null }, parent), T = o.tick == null ? 18 : o.tick; return { p: p, paint: function (x0, y0, x1, y1, u, a) { u = u == null ? 1 : u; op(p, u <= 0.001 ? 0 : a == null ? 1 : a); if (u <= 0.001) return; var L = Math.hypot(x1 - x0, y1 - y0) || 1, nx = -(y1 - y0) / L * T, ny = (x1 - x0) / L * T, X = mix(x0, x1, u), Y = mix(y0, y1, u); p.setAttribute("d", "M" + f2(x0 - nx) + "," + f2(y0 - ny) + " L" + f2(x0 + nx) + "," + f2(y0 + ny) + " M" + f2(x0) + "," + f2(y0) + " L" + f2(X) + "," + f2(Y) + (u > 0.98 ? " M" + f2(X - nx) + "," + f2(Y - ny) + " L" + f2(X + nx) + "," + f2(Y + ny) : "")); } }; }
  // rings that leave a point again and again: radio seen from above, or sound
  function pulse(parent, o) { o = o || {}; var n = o.n || 6, cs = []; for (var i = 0; i < n; i++) cs.push(S("circle", { fill: "none", stroke: o.color || C.teal, "stroke-width": o.w || 6 }, parent)); return { paint: function (t, x, y, R, a, from) { var gap = o.gap || 1 / n; cs.forEach(function (c, i) { var u = ((t * (o.speed || 0.35) + i * gap) % 1 + 1) % 1, on = from == null || t - from > u / (o.speed || 0.35); op(c, on && u > 0.01 ? (a == null ? 1 : a) * Math.min(1, u * 9) * (1 - u) * 0.95 : 0); c.setAttribute("cx", f2(x)); c.setAttribute("cy", f2(y)); c.setAttribute("r", f2(8 + (R - 8) * u)); }); } }; }
  function cross(parent, r) { var g = S("g", null, parent), sh = S("path", { fill: "none", stroke: "#1B2A33", "stroke-opacity": 0.25, "stroke-width": r * 0.42, "stroke-linecap": "round", transform: "translate(3,5)" }, g), p = S("path", { fill: "none", stroke: C.red, "stroke-width": r * 0.4, "stroke-linecap": "round" }, g); return { g: g, at: function (x, y, q) { q = q || {}; var u = q.u == null ? 1 : q.u, a = clamp(u * 2, 0, 1), b = clamp(u * 2 - 1, 0, 1), d = (a > 0 ? "M" + -r + "," + -r + " L" + f2(-r + 2 * r * a) + "," + f2(-r + 2 * r * a) : "") + (b > 0 ? " M" + r + "," + -r + " L" + f2(r - 2 * r * b) + "," + f2(-r + 2 * r * b) : ""); [sh, p].forEach(function (e) { e.setAttribute("d", d || "M0,0"); }); xf(g, x, y, { s: q.s, o: u <= 0 ? 0 : q.o == null ? 1 : q.o }); return this; } }; }
  function bubble(parent, w, h, side) { var g = S("g", null, parent), s = side || 0; S("path", { d: rr(-w / 2, -h, w, h, Math.min(w, h) * 0.24) + " M" + (s * w * 0.18 - 16) + ",-3 L" + (s * w * 0.3) + ",34 L" + (s * w * 0.18 + 18) + ",-3 Z", fill: paper(parent, "#FFFBF0"), filter: lift(parent) }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
  function rain(parent, o) { o = o || {}; var r = Kit.rng(o.seed || "ep6-rain"), L = [], i, p = S("path", { fill: "none", stroke: o.color || "#DCE6EA", "stroke-width": o.w || 3, "stroke-linecap": "round" }, parent); for (i = 0; i < (o.n || 130); i++) L.push([r() * 2200 - 100, r() * 1300, 0.75 + 0.5 * r()]); return { p: p, paint: function (t, a, q) { op(p, a); if (a <= 0.004) return; q = q || {}; var vx = q.vx == null ? -260 : q.vx, vy = q.vy == null ? 1500 : q.vy, l = q.l == null ? 0.034 : q.l, x0 = q.x0 || 0, x1 = q.x1 || 1920, d = ""; L.forEach(function (s) { var y = ((s[1] + t * vy * s[2]) % 1300 + 1300) % 1300 - 110, x = ((s[0] + t * vx * s[2] - 0) % 2200 + 2200) % 2200 - 140; if (x < x0 || x > x1) return; d += "M" + f2(x) + "," + f2(y) + "l" + f2(vx * l * s[2] + 0.01) + "," + f2(vy * l * s[2]); }); p.setAttribute("d", d || "M-99,-99"); } }; }
  function bolt(parent, pts) { var g = S("g", null, parent), d = V4.toD(pts); S("path", { d: d, fill: "none", stroke: "#FFF3C4", "stroke-width": 26, "stroke-linejoin": "round", "stroke-linecap": "round", opacity: 0.35 }, g); S("path", { d: d, fill: "none", stroke: "#F9D66B", "stroke-width": 13, "stroke-linejoin": "bevel", "stroke-linecap": "round" }, g); S("path", { d: d, fill: "none", stroke: "#FFFBEA", "stroke-width": 5, "stroke-linejoin": "bevel", "stroke-linecap": "round" }, g); return g; }
  // the line on which the distance to a minus the distance to b is always d
  function hyper(a, b, d, n, R) { var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, A = d / 2, c = L / 2, B = Math.sqrt(Math.max(1, c * c - A * A)), o = [], m = n || 60, T = Math.asinh((R || 2400) / B); for (var i = -m; i <= m; i++) { var s = T * i / m, X = A * Math.cosh(s), Y = B * Math.sinh(s); o.push([mx + ux * X - uy * Y, my + uy * X + ux * Y]); } return o; }

  // ------------------------------------------------------------------ windows, tools and small things for the chapters
  // a window in a paper frame: .in holds the picture, its origin is the middle of the window
  function frame(parent, w, h, o) {
    o = o || {}; var g = S("g", null, parent), st = V4.stageOf(parent), id = "fr-" + st.ctx.id + "-" + (frame.n = (frame.n || 0) + 1), b = o.b == null ? 12 : o.b;
    S("rect", { x: -w / 2 - b, y: -h / 2 - b, width: w + 2 * b, height: h + 2 * b, rx: 8, fill: paper(parent, "#FBF6EA"), filter: lift(parent) }, g); S("rect", { x: -w / 2, y: -h / 2, width: w, height: h, rx: 3 }, S("clipPath", { id: id }, st.ctx.defs));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g), n = S("g", null, c); return { g: g, in: n, w: w, h: h, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // one side of a split screen: the frame from x0 to x1, a paper edge on its inner side. .in uses the coordinates of the whole frame; at(dx) slides it
  function half(parent, x0, x1, side) {
    var g = S("g", null, parent), st = V4.stageOf(parent), id = "hf-" + st.ctx.id + "-" + (half.n = (half.n || 0) + 1); S("rect", { x: x0, y: -20, width: x1 - x0, height: 1120 }, S("clipPath", { id: id }, st.ctx.defs));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g), n = S("g", null, c), e = side === "none" ? null : S("rect", { x: (side === "right" ? x1 : x0) - 8, y: -20, width: 16, height: 1120, fill: paper(parent, "#F4EFE2"), filter: lift(parent) }, g);
    return { g: g, in: n, edge: e, at: function (dx, dy, o) { g.setAttribute("transform", "translate(" + f2(dx || 0) + "," + f2(dy || 0) + ")"); if (o != null) op(g, o); return this; } };
  }
  function sun(parent, r) {
    var g = S("g", null, parent), gl = V4.glow(g, "warm", r * 2.6), ry = S("g", null, g), d = ""; for (var i = 0; i < 14; i++) { var a = i * 360 / 14 * D2, b = 6 * D2; d += "M" + f2(r * 1.16 * Math.sin(a - b)) + "," + f2(-r * 1.16 * Math.cos(a - b)) + " L" + f2(r * (i % 2 ? 1.42 : 1.58) * Math.sin(a)) + "," + f2(-r * (i % 2 ? 1.42 : 1.58) * Math.cos(a)) + " L" + f2(r * 1.16 * Math.sin(a + b)) + "," + f2(-r * 1.16 * Math.cos(a + b)) + " Z "; }
    S("path", { d: d, fill: paper(parent, "#E9A93F") }, ry); S("circle", { r: r, fill: paper(parent, "#F4C95D"), filter: lift(parent) }, g); S("circle", { r: r * 0.78, fill: paper(parent, "#F9D978") }, g); gl.at(0, 0, 0.7, 1);
    return { g: g, at: function (x, y, q) { q = q || {}; xf(g, x, y, q); ry.setAttribute("transform", "rotate(" + f2((q.t || 0) * 5) + ")"); return this; } };
  }
  function compass(parent, R) {
    var g = S("g", null, parent), i, pt = function (a, r) { return f2(r * Math.sin(a * D2)) + "," + f2(-r * Math.cos(a * D2)); }; S("circle", { r: R * 1.14, fill: paper(parent, "#8D6A2C"), filter: lift(parent) }, g); S("circle", { r: R * 1.08, fill: paper(parent, "#C39A4C") }, g); S("circle", { r: R, fill: paper(parent, "#F9F3E3") }, g);
    var c = S("g", null, g), d = ""; for (i = 0; i < 32; i++) d += "M" + pt(i * 11.25, R * 0.97) + " L" + pt(i * 11.25, R * (i % 4 ? 0.9 : 0.85)); S("path", { d: d, stroke: "#4A3B22", "stroke-width": R * 0.014, fill: "none" }, c);
    for (i = 7; i >= 0; i--) { var a = (i * 90 + (i > 3 ? 45 : 0)), L = i > 3 ? 0.5 : 0.68, h = i > 3 ? 22 : 30; S("path", { d: "M0,0 L" + pt(a + h, R * 0.17) + " L" + pt(a, R * L) + " Z", fill: i ? "#2A4964" : C.red }, c); S("path", { d: "M0,0 L" + pt(a - h, R * 0.17) + " L" + pt(a, R * L) + " Z", fill: i ? "#7E95A5" : "#E08A72" }, c); }
    ["N", "E", "S", "W"].forEach(function (s, k) { var e = V4.txt(c, s, { size: R * 0.2, fill: k ? "#2A2620" : C.red }); e.g.setAttribute("transform", "rotate(" + k * 90 + ") translate(0," + f2(-R * 0.71) + ")"); }); S("circle", { r: R * 0.05, fill: "#8D6A2C" }, g);
    return { g: g, R: R, at: function (x, y, q) { xf(g, x, y, q); return this; }, set: function (a) { c.setAttribute("transform", "rotate(" + f2(a) + ")"); return this; } };
  }
  // the log line: a reel with rope and a wooden chip at its end. set(u): how much rope has run out
  function logline(parent, k) {
    var g = S("g", null, parent), q = S("g", { transform: "scale(" + (k || 1) + ")" }, g), rope = S("path", { fill: "none", stroke: "#8A6B3F", "stroke-width": 9, "stroke-linecap": "round" }, q), rope2 = S("path", { fill: "none", stroke: "#D8BE8C", "stroke-width": 5, "stroke-linecap": "round" }, q), chip = S("g", null, q), reel = S("g", null, q), d = "", i;
    V4.draw(reel, [{ d: "M-9,-178 h18 v356 h-18 Z", fill: "#7A5231" }, { d: V4.rr(-92, -112, 184, 224, 26), fill: "#D8BE8C" }]); for (i = -4; i <= 4; i++) d += "M-92," + (i * 24 - 6) + " C-40," + (i * 24 + 12) + " 40," + (i * 24 + 12) + " 92," + (i * 24 - 6) + " "; S("path", { d: d, stroke: "#A98A55", "stroke-width": 4.5, fill: "none" }, reel); V4.draw(reel, [{ d: V4.rr(-116, -138, 232, 30, 12), fill: "#9A6A3F" }, { d: V4.rr(-116, 108, 232, 30, 12), fill: "#9A6A3F" }]);
    V4.draw(chip, [{ d: "M0,-66 L62,46 Q0,74 -62,46 Z", fill: "#B98350" }, { d: "M-52,46 Q0,68 52,46 L48,34 Q0,54 -48,34 Z", fill: "#6E7D85", flat: true }]);
    return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; }, set: function (u, t) { var x = mix(130, 330, u), y = mix(130, 190, u) + 5 * Math.sin((t || 0) * 2), D = "M88,60 C" + f2(mix(110, 210, u)) + "," + f2(mix(80, 40, u)) + " " + f2(x - 40) + "," + f2(y - 150) + " " + f2(x) + "," + f2(y - 60); rope.setAttribute("d", D); rope2.setAttribute("d", D); chip.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(6 * Math.sin((t || 0) * 1.7)) + ")"); reel.setAttribute("transform", "rotate(" + f2(2 * Math.sin((t || 0) * 9) * (u > 0 && u < 1 ? 1 : 0)) + ")"); return this; } };
  }
  // a paper arrow that points to the right from 0, 0, L long
  function arrow(parent, L, o) { o = o || {}; var g = S("g", null, parent), w = o.w || 20, h = w * 1.55; S("path", { d: "M0," + -w / 2 + " H" + (L - h * 1.25) + " V" + -h + " L" + L + ",0 L" + (L - h * 1.25) + "," + h + " V" + w / 2 + " H0 Z", fill: paper(parent, o.color || C.red), filter: lift(parent) }, g); return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } }; }
  // a ship's deck from the side: planks from y down, the rail behind the crew
  function deck(parent, y, o) {
    o = o || {}; var g = S("g", null, parent), x0 = o.x0 == null ? -300 : o.x0, x1 = o.x1 == null ? 2220 : o.x1, d = "", e = "", k = "", x, z, H = o.rail || 210, c = o.c || ["#8A5F3C", "#6E4A2E", "#A9764A"], r = Kit.rng(o.seed || "deck"); S("rect", { x: x0, y: y, width: x1 - x0, height: 1300 - y, fill: paper(parent, c[0]), filter: lift(parent) }, g);
    for (x = y + 34; x < 1200; x += 40) { e += "M" + x0 + "," + x + " H" + x1 + " "; for (z = x0 + 200 * r(); z < x1; z += 260 + 200 * r()) k += "M" + f2(z) + "," + x + " v40 "; } S("path", { d: e + k, stroke: c[1], "stroke-width": 4, fill: "none" }, g);
    var rl = S("g", { filter: lift(parent) }, g); for (x = x0 + 30; x < x1 - 20; x += 96) d += V4.rr(x, y - H + 16, 22, H - 14, 5) + " "; S("path", { d: d, fill: paper(parent, c[2]) }, rl); S("path", { d: V4.rr(x0, y - H - 14, x1 - x0, 32, 7), fill: paper(parent, c[2]) }, rl); S("path", { d: V4.rr(x0, y - H + 8, x1 - x0, 10, 4), fill: c[1], opacity: 0.5 }, rl); return { g: g, rail: rl };
  }

  // ------------------------------------------------------------------ chapter two: Harrison's first sea clock, a tall clock, a ship's cabin
  // the sea clock w wide, its foot at 0, 0. paint(t): the two balances swing against each other, the hands go on evenly
  function h1(parent, w, o) {
    o = o || {}; var k = w / 1518, g = S("g", null, parent), q = S("g", { transform: "translate(" + f2(-w / 2) + "," + f2(-910 * k) + ")" }, g), im = function (p, n, x, y) { var z = window.V4_SIZES[n]; return S("image", { href: "assets/" + z[0], x: f2(x * k), y: f2(y * k), width: f2(z[1] * k), height: f2(z[2] * k), preserveAspectRatio: "none" }, p); };
    var L = S("g", null, q), R = S("g", null, q); im(q, "h1-base", 0, 0); im(L, "h1-balL", -177, -55); im(R, "h1-balR", -185, -55); q.appendChild(L); q.appendChild(R);
    var hs = [[660, 383, 63], [858, 383, 63], [760, 521, 64]].map(function (d) { var c = clock(q, d[2] * k, { num: "ticks", w: 1.02, rim: "#C9A24E", rim2: "#8D6A2C" }); c.at(d[0] * k, d[1] * k); return c; });
    return { g: g, w: w, h: 910 * k, top: function (sd) { return [(sd < 0 ? 177 : 1343) * k - w / 2, (59 - 910) * k]; }, at: function (x, y, a) { xf(g, x, y, a); return this; }, paint: function (t, m) { var a = 17 * Math.sin(t * Math.PI); L.setAttribute("transform", "translate(" + f2(177 * k) + "," + f2(59 * k) + ") rotate(" + f2(a) + ")"); R.setAttribute("transform", "translate(" + f2(1343 * k) + "," + f2(59 * k) + ") rotate(" + f2(-a) + ")"); m = m || 0; hs[0].set(m * 2, t); hs[1].set(m + 95, t); hs[2].set(m, t); return this; } };
  }
  // a tall clock h high, its foot at 0, 0; swing(degrees) moves the pendulum behind the open door
  function tall(parent, h) {
    var k = h / 1011, g = S("g", null, parent), st = V4.stageOf(parent), id = "tc-" + st.ctx.id + "-" + (tall.n = (tall.n || 0) + 1); V4.pic(g, "tall-clock", { h: h, ax: 145 / 288, ay: 1 }).at(0, 0); S("rect", { x: f2(-60 * k), y: f2((346 - 1011) * k), width: f2(120 * k), height: f2(380 * k) }, S("clipPath", { id: id }, st.ctx.defs));
    var c = clock(g, 73 * k, { w: 1.02, rim: "#D9C28E" }), w = S("g", { "clip-path": "url(#" + id + ")" }, g), p = S("g", null, w); c.at(0, (165 - 1011) * k); V4.draw(p, [{ d: "M" + -4 * k + ",0 H" + 4 * k + " V" + 270 * k + " H" + -4 * k + " Z", fill: "#C9A24E", flat: true }, { circle: [0, 286 * k, 34 * k], fill: "#D9B25C", flat: true }, { circle: [0, 286 * k, 22 * k], fill: "#EACB7E", flat: true }]);
    return { g: g, k: k, clock: c, at: function (x, y, a) { xf(g, x, y, a); return this; }, swing: function (a) { p.setAttribute("transform", "translate(0," + f2((352 - 1011) * k) + ") rotate(" + f2(a) + ")"); return this; } };
  }
  // the inside of a wooden ship: a wall of planks, beams, a window with the sea, a floor. roll(a, t): the room turns, the sea outside stays level
  function cabin(parent, o) {
    o = o || {}; var g = S("g", null, parent), c = o.c || ["#50687A", "#445B6C", "#6B4C33", "#54391F", "#7B573A"], d = "", x, fy = o.floor || 880; S("rect", { x: -500, y: -500, width: 2920, height: 1500, fill: paper(parent, c[0]) }, g); for (x = -480; x < 2420; x += 104) d += "M" + x + ",-500 V" + fy + " "; S("path", { d: d, stroke: c[1], "stroke-width": 5, fill: "none" }, g);
    var fr = frame(g, o.ww || 460, o.wh || 300, { b: 0 }); fr.at(o.wx || 960, o.wy || 330); var sk = S("g", null, fr.in), W2 = 900; S("rect", { x: -W2, y: -700, width: 2 * W2, height: 1400, fill: paper(parent, o.sky || "#C9DCDD") }, sk); var se = V4.sea(sk, { x0: -W2, x1: W2, y: 34, rows: 4, wl: 110, amp: 7, step: 34, to: 900 }), bar = S("g", { transform: "translate(" + (o.wx || 960) + "," + (o.wy || 330) + ")" }, g), ww = (o.ww || 460) / 2, wh = (o.wh || 300) / 2;
    S("path", { d: "M" + -ww + "," + -wh + " H" + ww + " V" + wh + " H" + -ww + " Z M0," + -wh + " V" + wh + " M" + -ww + ",0 H" + ww, stroke: paper(parent, c[2]), "stroke-width": 20, fill: "none", filter: lift(parent) }, bar);
    S("rect", { x: -500, y: -500, width: 2920, height: 560, fill: paper(parent, c[3]) }, g).setAttribute("height", 500 + (o.beam == null ? 52 : o.beam)); (o.posts || [40, 1880]).forEach(function (px) { S("rect", { x: px - 34, y: -500, width: 68, height: 500 + fy, fill: paper(parent, c[2]), filter: lift(parent) }, g); });
    S("rect", { x: -500, y: fy, width: 2920, height: 900, fill: paper(parent, c[4]), filter: lift(parent) }, g); var e = ""; for (x = fy + 46; x < 1700; x += 52) e += "M-500," + x + " H2420 "; S("path", { d: e, stroke: c[3], "stroke-width": 5, fill: "none" }, g); var on = S("g", null, g);
    return { g: g, on: on, floor: fy, roll: function (a, t) { g.setAttribute("transform", "rotate(" + f2(a) + " 960 760)"); sk.setAttribute("transform", "rotate(" + f2(-a) + ")"); se.paint(t || 0); return this; } };
  }

  // the sea and one island close by, from its own coast points; o: { center, scale, k }. P([lon, lat]) -> [x, y] with the centre at 0, 0
  var BARBADOS = [[-59.613, 13.335], [-59.583, 13.318], [-59.566, 13.266], [-59.518, 13.213], [-59.466, 13.178], [-59.431, 13.162], [-59.447, 13.108], [-59.482, 13.078], [-59.53, 13.046], [-59.548, 13.062], [-59.612, 13.074], [-59.62, 13.098], [-59.638, 13.14], [-59.643, 13.187], [-59.645, 13.25], [-59.648, 13.31]];
  function round(p) { // a closed soft line through the points
    var n = p.length, d = "M" + f2(p[0][0]) + "," + f2(p[0][1]); for (var i = 0; i < n; i++) { var a = p[(i + n - 1) % n], b = p[i], c = p[(i + 1) % n], e = p[(i + 2) % n]; d += " C" + f2(b[0] + (c[0] - a[0]) / 7) + "," + f2(b[1] + (c[1] - a[1]) / 7) + " " + f2(c[0] - (e[0] - b[0]) / 7) + "," + f2(c[1] - (e[1] - b[1]) / 7) + " " + f2(c[0]) + "," + f2(c[1]); } return d + " Z";
  }
  function isle(parent, pts, o) {
    var st = V4.stageOf(parent), k = o.k || 22, proj = d3.geoMercator().center(o.center).scale(o.scale).translate([0, 0]), d = round(pts.map(function (q) { return proj(q); })); S("rect", { x: -2400, y: -1500, width: 4800, height: 3000, fill: paper(parent, "#8FAFBB") }, parent);
    for (var i = 3; i > 0; i--) S("path", { d: d, fill: "none", stroke: "#FFFFFF", "stroke-opacity": 0.13, "stroke-width": i * k, "stroke-linejoin": "round" }, parent); S("path", { d: d, fill: "#1B2A33", opacity: 0.25, transform: "translate(" + f2(k * 0.25) + "," + f2(k * 0.4) + ")" }, parent); S("path", { d: d, fill: paper(parent, "#E3D8B6"), stroke: "#FFFDF4", "stroke-width": 5, "stroke-linejoin": "round" }, parent);
    return { P: function (ll) { return proj(ll); } };
  }

  // ------------------------------------------------------------------ chapters three and four: a steamship, a radio mast, a round screen, a receiver, the tone line
  // a steamship w long, bow to the right, the water line at y 0
  function steamer(parent, w, o) {
    o = o || {}; var k = w / 1000, g = S("g", null, parent), q = S("g", { transform: "scale(" + k + ")" }, g), c = o.c || ["#33424E", "#9A3B2F", "#EFE6D2", "#23292E", "#C8442F"], lit = o.lit ? "#F6CF6A" : "#3E5566", win = "", i;
    S("path", { d: "M-260,-108 V-430 M270,-116 V-430 M270,-250 L392,-330 M270,-250 L150,-330 M-260,-250 L-150,-320 M-260,-250 L-380,-320", stroke: "#6B4C33", "stroke-width": 10, "stroke-linecap": "round", fill: "none" }, q);
    S("path", { d: "M-260,-430 Q5,-396 270,-430 M-260,-430 L-470,-122 M270,-430 L486,-138 M5,-413 V-250 M-260,-424 L-120,-190 M270,-424 L130,-190", stroke: "#46525B", "stroke-width": 3.4, fill: "none", opacity: 0.8 }, q);
    V4.draw(q, [{ d: "M-46,-240 H14 L6,-392 H-42 Z", fill: c[3] }, { d: "M-43.6,-330 H9 L7.6,-358 H-42.8 Z", fill: c[4], flat: true }, { d: "M-72,-252 H112 V-186 H-72 Z", fill: c[2] }, { d: "M-126,-192 H138 V-104 H-126 Z", fill: c[2] }, { d: "M-436,-172 H-326 V-112 H-436 Z", fill: c[2] }, { d: "M-134,-196 H146 V-186 H-134 Z M-80,-258 H120 V-248 H-80 Z M-444,-178 H-318 V-168 H-444 Z", fill: "#B9A887", flat: true },
      { d: "M-496,-128 C-490,-60 -470,-10 -446,30 H438 C458,-20 484,-84 500,-148 L386,-134 V-110 H-352 V-128 Z", fill: c[0] }, { d: "M-466,-10 C-460,6 -454,18 -446,30 H438 C446,14 453,-2 460,-18 Z", fill: c[1], flat: true }]);
    for (i = 0; i < 7; i++) win += V4.rr(-108 + i * 34, -164, 17, 20, 4) + " "; for (i = 0; i < 5; i++) win += V4.rr(-54 + i * 32, -230, 20, 22, 4) + " "; for (i = 0; i < 3; i++) win += V4.rr(-420 + i * 32, -154, 16, 18, 4) + " "; S("path", { d: win, fill: lit }, q); S("path", { d: "M-486,-92 H-352 M-352,-86 H470", stroke: "#F1E9D6", "stroke-width": 5, opacity: 0.7, fill: "none" }, q);
    return { g: g, k: k, top: [270 * k, -430 * k], bridge: [40 * k, -260 * k], at: function (x, y, a) { xf(g, x, y, a); return this; } };
  }
  // a radio mast h high, its foot at 0, 0: painted red and white, two stays
  function mastR(parent, h, o) {
    o = o || {}; var g = S("g", null, parent), n = o.plain ? 5 : 9, b = h * (o.plain ? 0.15 : 0.075), tp = h * (o.plain ? 0.03 : 0.012), i, d = "", e = "", X = function (u) { return mix(b, tp, u); }; if (o.stays !== false) S("path", { d: "M0," + f2(-h * 0.92) + " L" + f2(-h * 0.36) + ",0 M0," + f2(-h * 0.92) + " L" + f2(h * 0.36) + ",0 M0," + f2(-h * 0.55) + " L" + f2(-h * 0.24) + ",0 M0," + f2(-h * 0.55) + " L" + f2(h * 0.24) + ",0", stroke: "#4A5760", "stroke-width": Math.max(1.4, h * 0.004), fill: "none", opacity: 0.75 }, g);
    for (i = 0; i < n; i++) { var u = i / n, v = (i + 1) / n, s = "M" + f2(-X(u)) + "," + f2(-u * h) + " L" + f2(-X(v)) + "," + f2(-v * h) + " M" + f2(X(u)) + "," + f2(-u * h) + " L" + f2(X(v)) + "," + f2(-v * h) + " M" + f2(-X(u)) + "," + f2(-u * h) + " L" + f2(X(v)) + "," + f2(-v * h) + " M" + f2(X(u)) + "," + f2(-u * h) + " L" + f2(-X(v)) + "," + f2(-v * h) + " M" + f2(-X(v)) + "," + f2(-v * h) + " H" + f2(X(v)) + " "; if (i % 2 && !o.plain) e += s; else d += s; }
    var w = o.plain ? h * 0.05 : Math.max(3, h * 0.0125), m = S("g", { filter: lift(parent) }, g); S("path", { d: d, stroke: o.c || "#B23A2B", "stroke-width": f2(w), "stroke-linecap": "round", fill: "none" }, m); S("path", { d: e, stroke: "#F1E9D6", "stroke-width": f2(w), "stroke-linecap": "round", fill: "none" }, m); S("path", { d: "M0," + -h + " V" + f2(-h * 1.09), stroke: "#4A5760", "stroke-width": f2(w), "stroke-linecap": "round" }, g); S("circle", { cx: 0, cy: f2(-h * 1.1), r: f2(Math.max(4, h * (o.plain ? 0.075 : 0.018))), fill: o.plain ? "#0E8C88" : "#F6CF6A" }, g);
    return { g: g, h: h, top: -h * 1.1, at: function (x, y, a) { xf(g, x, y, a); return this; } };
  }
  // the round screen of a LORAN set. paint([[place -1..1, height 0..1], ...])
  function scope(parent, R) {
    var g = S("g", null, parent), st = V4.stageOf(parent), id = "sc-" + st.ctx.id + "-" + (scope.n = (scope.n || 0) + 1); S("circle", { r: R * 1.16, fill: paper(parent, "#46545E"), filter: lift(parent) }, g); S("circle", { r: R, fill: "#17302E" }, g); S("circle", { r: R }, S("clipPath", { id: id }, st.ctx.defs));
    var c = S("g", { "clip-path": "url(#" + id + ")" }, g), d = "", i; for (i = -3; i <= 3; i++) d += "M" + f2(i * R / 3.4) + "," + -R + " V" + R + " M" + -R + "," + f2(i * R / 3.4) + " H" + R + " "; S("path", { d: d, stroke: "#3F6B62", "stroke-width": 2, fill: "none", opacity: 0.6 }, c); var gl = S("path", { fill: "none", stroke: "#8FE3C8", "stroke-width": R * 0.09, "stroke-linejoin": "round", opacity: 0.22 }, c), ln = S("path", { fill: "none", stroke: "#B8F5DF", "stroke-width": R * 0.034, "stroke-linejoin": "round" }, c), on = S("g", null, g);
    return { g: g, on: on, R: R, at: function (x, y, a) { xf(g, x, y, a); return this; }, paint: function (bl) { var e = "M" + -R + "," + f2(R * 0.32); for (var x = -1; x <= 1.0001; x += 0.0125) { var y = 0; bl.forEach(function (b) { y += b[1] * Math.exp(-Math.pow((x - b[0]) / 0.045, 2)); }); e += " L" + f2(x * R) + "," + f2(R * 0.32 - y * R * 0.95); } ln.setAttribute("d", e); gl.setAttribute("d", e); return this; } };
  }
  // a radio receiver w wide, its foot at 0, 0; dial(degrees)
  function receiver(parent, w) {
    var h = w * 0.58, g = S("g", null, parent), d = "", i, n; V4.draw(g, [{ d: rr(-w / 2, -h, w, h, w * 0.03), fill: "#6C7A83" }, { d: rr(-w * 0.465, -h * 0.94, w * 0.93, h * 0.88, w * 0.02), fill: "#87959D", flat: true }, { circle: [-w * 0.24, -h * 0.56, w * 0.15], fill: "#F1E9D6" }, { circle: [w * 0.25, -h * 0.52, w * 0.165], fill: "#2E3B45" }]);
    for (i = -6; i <= 6; i++) d += "M" + f2(-w * 0.24 + Math.sin(i * 0.2) * w * 0.13) + "," + f2(-h * 0.56 - Math.cos(i * 0.2) * w * 0.13) + " L" + f2(-w * 0.24 + Math.sin(i * 0.2) * w * 0.105) + "," + f2(-h * 0.56 - Math.cos(i * 0.2) * w * 0.105) + " "; S("path", { d: d, stroke: "#2A2620", "stroke-width": w * 0.006 }, g); d = ""; for (i = -4; i <= 4; i++) { n = Math.sqrt(Math.max(0, 1 - Math.pow(i / 4.6, 2))) * w * 0.145; d += "M" + f2(w * 0.25 - n) + "," + f2(-h * 0.52 + i * w * 0.031) + " H" + f2(w * 0.25 + n) + " "; } S("path", { d: d, stroke: "#6C7A83", "stroke-width": w * 0.011 }, g);
    [-0.34, -0.24, -0.14].forEach(function (x) { S("circle", { cx: x * w, cy: -h * 0.16, r: w * 0.026, fill: "#2E3B45" }, g); }); var nd = S("path", { d: "M0,0 V" + f2(-w * 0.125), stroke: C.red, "stroke-width": w * 0.011, "stroke-linecap": "round" }, g), api = { g: g, w: w, h: h, at: function (x, y, a) { xf(g, x, y, a); return api; }, dial: function (a) { nd.setAttribute("transform", "translate(" + f2(-w * 0.24) + "," + f2(-h * 0.56) + ") rotate(" + f2(a) + ")"); return api; } }; api.dial(-20); return api;
  }
  // the pitch of a beep that comes nearer, passes and flies away, on a strip of paper. k: how sudden the drop is
  function tone(parent, w, h, o) {
    o = o || {}; var g = S("g", null, parent), y = function (u, k) { return -h * 0.3 * Math.tanh((0.5 - u) * k); }; S("path", { d: rr(-w / 2, -h / 2, w, h, 12), fill: paper(parent, "#FBF6EA"), filter: lift(parent) }, g); S("path", { d: "M" + f2(-w / 2 + 26) + ",0 H" + f2(w / 2 - 26), stroke: "#2A2620", "stroke-width": 3, "stroke-dasharray": "2 12", "stroke-linecap": "round", opacity: 0.5 }, g); var ls = (o.lines || [C.red]).map(function (c) { return S("path", { fill: "none", stroke: c, "stroke-width": 11, "stroke-linecap": "round", "stroke-linejoin": "round" }, g); }), pn = S("circle", { r: 15, fill: C.red, stroke: "#FFFDF4", "stroke-width": 5 }, g);
    return { g: g, y: y, x: function (u) { return -w / 2 + 40 + (w - 80) * u; }, at: function (x, yy, a) { xf(g, x, yy, a); return this; }, paint: function (i, u, k, pen) { var d = ""; for (var q = 0; q <= u + 0.0001; q += 0.0125) d += (d ? " L" : "M") + f2(-w / 2 + 40 + (w - 80) * q) + "," + f2(y(q, k)); ls[i].setAttribute("d", u > 0 ? d : "M-9999,0"); op(ls[i], u > 0.012 ? 1 : 0); if (pen != null) { op(pn, pen); pn.setAttribute("cx", f2(-w / 2 + 40 + (w - 80) * u)); pn.setAttribute("cy", f2(y(u, k))); } return this; } };
  }
  // LORAN at the end of the war: about seventy stations along the coasts (places rounded)
  var LORAN = [[-75, 38.4], [-71.9, 41.1], [-65.5, 43.4], [-61.2, 45.2], [-75.7, 36], [-79.9, 32.7], [-81.3, 30], [-80.2, 25.7], [-88, 30.2], [-95, 29], [-53, 46.7], [-55.6, 52.2], [-59.5, 55], [-45, 60], [-48.5, 61.2], [-38, 65.6], [-22.6, 64], [-14.5, 64.5], [-6.8, 61.6], [-7, 58], [-1.2, 60.4], [5, 61.9], [-3, 58.6], [-8.6, 41.2], [-9.5, 32], [-0.7, 35.7], [9.9, 37.3], [21.9, 32.8], [-16.5, 13.6], [-25, 37.7], [-65, 32.3],
    [-122.8, 38.2], [-124.2, 43.4], [-124.6, 48.2], [-131, 54.6], [-133, 56.8], [-152.5, 57.5], [-164.5, 54.6], [-174.2, 52.2], [179, 51.4], [173, 52.9], [-170.2, 57.2], [-172.8, 60.4], [-166, 62], [-155.8, 19.6], [-159.6, 21.9], [-160.2, 23], [-171.7, -2.8], [-172.2, -4.5], [173, 1.4], [171.2, 7.1], [167.7, 8.7], [162.3, 11.4], [145.7, 15.1], [144.8, 13.4], [141.3, 24.8], [134.5, 7.4], [128.3, 2.2], [125.8, 7], [120.6, 14], [122, 18.5], [127.8, 26.4], [130, 31.4], [138.9, 34.7], [141.5, 40.4], [146, -6], [150.8, -10.4], [130.8, -12.3], [122.2, -18], [113.7, -22.6], [91.8, 22.3], [80.3, 13.1]];

  // one path round a globe: o: { K (radius in Earth radii), inc, O (degrees), color, w, dash }. paint(cx, cy, R, lon, lat, u): the first u of it; at(degrees) -> [x, y, in front]
  function orbit(back, front, o) {
    o = o || {}; var K = o.K || 1.13, I = (o.inc == null ? 65 : o.inc) * D2, Om = (o.O || 0) * D2, a = { fill: "none", stroke: o.color || GOLD, "stroke-width": o.w || 7, "stroke-linecap": "round", "stroke-dasharray": o.dash || null }, pb = S("path", Object.assign({}, a, { opacity: 0.4 }), back), pf = S("path", a, front), V = [0, 0, 1, 0, 0];
    var at = function (th) { var u = th * D2, v = [Math.cos(u) * Math.cos(Om) - Math.sin(u) * Math.cos(I) * Math.sin(Om), Math.cos(u) * Math.sin(Om) + Math.sin(u) * Math.cos(I) * Math.cos(Om), Math.sin(u) * Math.sin(I)], l = V[3] * D2, b = V[4] * D2, x = -v[0] * Math.sin(l) + v[1] * Math.cos(l), f = v[0] * Math.cos(l) + v[1] * Math.sin(l), y = Math.cos(b) * v[2] - Math.sin(b) * f, z = Math.sin(b) * v[2] + Math.cos(b) * f; return [V[0] + x * V[2] * K, V[1] - y * V[2] * K, z >= 0 || Math.hypot(x, y) * K > 1.0]; };
    return { at: at, pb: pb, pf: pf, paint: function (cx, cy, R, lon, lat, u, from) { V = [cx, cy, R, lon, lat]; var F = "", G = "", lf = false, lb = false, n = Math.round(120 * (u == null ? 1 : u)), i, q, f0 = from || 0; for (i = 0; i <= n; i++) { q = at(f0 + i * 3); if (q[2]) { F += (lf ? " L" : " M") + f2(q[0]) + "," + f2(q[1]); lf = true; lb = false; } else { G += (lb ? " L" : " M") + f2(q[0]) + "," + f2(q[1]); lb = true; lf = false; } } pf.setAttribute("d", F || "M-9999,0"); pb.setAttribute("d", G || "M-9999,0"); return this; } };
  }
  // waves from something that moves: each ring stays round the place where it left. pos(time) -> [x, y]
  function squeeze(parent, o) {
    o = o || {}; var n = o.n || 16, ev = o.every || 0.32, c = o.c || 290, cs = []; for (var i = 0; i < n; i++) cs.push(S("circle", { fill: "none", stroke: o.color || C.tealLight, "stroke-width": o.w || 5 }, parent)); var far = n * ev * c;
    return { paint: function (t, pos, a, t0) { var k0 = Math.floor(t / ev); cs.forEach(function (q, i) { var te = (k0 - i) * ev, r = c * (t - te); if (t0 != null && te < t0) return op(q, 0); var p = pos(te); q.setAttribute("cx", f2(p[0])); q.setAttribute("cy", f2(p[1])); q.setAttribute("r", f2(Math.max(1, r))); op(q, (a == null ? 1 : a) * Math.min(1, r / 40) * Math.pow(1 - Math.min(1, r / far), 1.2)); }); } };
  }
  // a Transit satellite w wide: a drum and four long blades
  function transit(parent, w) {
    var g = S("g", null, parent), i, b = S("g", null, g); for (i = 0; i < 4; i++) { var q = S("g", { transform: "rotate(" + (28 + (i % 2) * 124 + (i > 1 ? 180 : 0)) + ")" }, b); V4.draw(q, [{ d: rr(w * 0.13, -w * 0.045, w * 0.4, w * 0.09, w * 0.012), fill: "#3F6B94" }]); S("path", { d: "M" + f2(w * 0.23) + "," + f2(-w * 0.045) + " v" + f2(w * 0.09) + " M" + f2(w * 0.33) + "," + f2(-w * 0.045) + " v" + f2(w * 0.09) + " M" + f2(w * 0.43) + "," + f2(-w * 0.045) + " v" + f2(w * 0.09) + " M" + f2(w * 0.13) + ",0 H" + f2(w * 0.53), stroke: "#9CC0DE", "stroke-width": w * 0.008 }, q); }
    V4.draw(g, [{ d: rr(-w * 0.13, -w * 0.11, w * 0.26, w * 0.22, w * 0.03), fill: "#D8B45C" }, { d: rr(-w * 0.1, -w * 0.075, w * 0.2, w * 0.05, w * 0.01), fill: "#B58E3C", flat: true }, { d: rr(-w * 0.1, w * 0.02, w * 0.2, w * 0.05, w * 0.01), fill: "#EBD08C", flat: true }]);
    return { g: g, at: function (x, y, a) { xf(g, x, y, a); return this; } };
  }
  // a picture as one flat dark shape
  function shade(parent, name, col, o) { var st = V4.stageOf(parent), n = parseInt(col.slice(1), 16), m = [0, 0, 0, 0, +f2((n >> 16) / 255), 0, 0, 0, 0, +f2((n >> 8 & 255) / 255), 0, 0, 0, 0, +f2((n & 255) / 255), 0, 0, 0, 1, 0]; return V4.pic(S("g", { filter: FX.tint(st, "sh-" + col.slice(1) + "-" + st.ctx.id, m) }, parent), name, o); }

  // ------------------------------------------------------------------ the five chapters: icons (kit pieces, box -56..56)
  var ICON = {
    star: function () { return [{ circle: [0, 0, 52], fill: "#1D3145" }, { d: "M0,-44 L8,-10 L40,-6 L12,8 L22,36 L0,18 L-22,36 L-12,8 L-40,-6 L-8,-10 Z", fill: "#F4C95D" }, { d: "M0,-44 L0,18 L-22,36 L-12,8 L-40,-6 L-8,-10 Z", fill: "#FFE3A0", flat: true, opacity: 0.55 }, { circle: [-33, 24, 2.6], fill: "#F4EFE2", solid: true, flat: true }, { circle: [34, -26, 2.6], fill: "#F4EFE2", solid: true, flat: true }, { circle: [32, 26, 2], fill: "#F4EFE2", solid: true, flat: true }]; },
    clock: function () { return [{ d: "M-7,-44 h14 v-9 h-14 Z", fill: "#8B9196" }, { circle: [0, 6, 47], fill: "#B98B3E" }, { circle: [0, 6, 38], fill: "#FBF6E8", flat: true }, { d: "M0,-27 V-20 M0,32 V39 M33,6 H26 M-33,6 H-26", stroke: "#2A2620", sw: 4, flat: true }, { d: "M0,6 L-13,-9", stroke: "#24426E", sw: 7, flat: true }, { d: "M0,6 L9,-20", stroke: "#24426E", sw: 5, flat: true }, { circle: [0, 6, 4.5], fill: "#24426E", solid: true, flat: true }]; },
    radio: function () { return [{ d: "M-20,52 L-3,-16 H3 L20,52", stroke: "#3E4D57", sw: 6, flat: true }, { d: "M-14,28 H14 M-9,8 H9 M-14,28 L9,8 M14,28 L-9,8 M-20,52 L14,28 M20,52 L-14,28", stroke: "#3E4D57", sw: 3.4, flat: true }, { circle: [0, -22, 8], fill: "#C03F27" }, { d: "M16,-36 A20,20 0 0 1 16,-8 M-16,-36 A20,20 0 0 0 -16,-8 M29,-47 A36,36 0 0 1 29,3 M-29,-47 A36,36 0 0 0 -29,3", stroke: "#2E8C80", sw: 6.5, flat: true }]; },
    satellite: V4.icons.satellite,
    dot: function () { return [{ circle: [0, 0, 52], fill: "#BFD9EC" }, { circle: [0, 0, 51], stroke: "#2E7CC8", sw: 4, flat: true }, { circle: [0, 0, 27], fill: "#FFFFFF" }, { circle: [0, 0, 19], fill: "#2E7CC8", flat: true }]; }
  };
  V4.icons = ICON; V4.reasons = [{ icon: ICON.star, label: "The star" }, { icon: ICON.clock, label: "The clock" }, { icon: ICON.radio, label: "The radio" }, { icon: ICON.satellite, label: "The satellite" }, { icon: ICON.dot, label: "The dot" }];

  // ------------------------------------------------------------------ chapter six
  // the Moon as we see it, north up: its dark plains where they are. .P = the place of the lander of March 2025 (18.6 N, 61.8 E), in radii
  function moon(parent, R) {
    var g = S("g", null, parent), gl = V4.glow(g, "white", R * 1.9), r = Kit.rng("ep6-moon"), id = "mo-" + V4.stageOf(parent).ctx.id + "-" + (moon.n = (moon.n || 0) + 1), c;
    var blob = function (x, y, a, b, n) { var q = [], m = n || 9; for (var i = 0; i < m; i++) { var w = i / m * 2 * Math.PI, k = 0.86 + 0.3 * r(); q.push([(x + a * k * Math.cos(w)) * R, (y + b * k * Math.sin(w)) * R]); } return round(q); };
    S("circle", { r: R }, S("clipPath", { id: id }, V4.stageOf(parent).ctx.defs)); S("circle", { r: R, fill: paper(parent, "#DEDACB"), filter: lift(parent) }, g); c = S("g", { "clip-path": "url(#" + id + ")" }, g);
    [[-0.26, -0.54, 0.31, 0.27], [0.26, -0.46, 0.19, 0.18], [0.49, -0.15, 0.23, 0.2], [0.77, 0.12, 0.11, 0.2], [0.55, 0.27, 0.09, 0.1], [-0.71, -0.24, 0.2, 0.44], [-0.6, 0.4, 0.1, 0.12], [-0.27, 0.35, 0.2, 0.15], [0.02, -0.85, 0.4, 0.045]].forEach(function (q, i) { S("path", { d: blob(q[0], q[1], q[2], q[3]), fill: paper(parent, i % 2 ? "#B3B5AE" : "#A9ACA7") }, c); });
    S("ellipse", { cx: 0.822 * R, cy: -0.292 * R, rx: 0.088 * R, ry: 0.13 * R, fill: paper(parent, "#A2A6A2") }, c);
    var d = ""; for (var i = 0; i < 11; i++) { var a = i * 33 * D2, l = (0.24 + 0.4 * r()) * R; d += "M" + f2(-0.14 * R + 0.06 * R * Math.cos(a)) + "," + f2(0.68 * R + 0.06 * R * Math.sin(a)) + " l" + f2(l * Math.cos(a)) + "," + f2(l * Math.sin(a)) + " "; } S("path", { d: d, stroke: "#F1EEE2", "stroke-width": f2(R * 0.014), "stroke-opacity": 0.6, "stroke-linecap": "round", fill: "none" }, c);
    [[-0.14, 0.68, 0.05], [-0.33, -0.17, 0.048], [-0.61, -0.14, 0.026], [0.1, 0.5, 0.034], [0.3, 0.66, 0.04], [0.02, 0.16, 0.036], [-0.42, 0.74, 0.03], [0.46, 0.55, 0.045], [0.12, -0.02, 0.022], [0.62, -0.56, 0.03], [-0.02, 0.86, 0.035], [0.22, 0.32, 0.03]].forEach(function (q) { S("circle", { cx: q[0] * R, cy: q[1] * R, r: f2(q[2] * R), fill: "#C9C6B8" }, c); S("circle", { cx: (q[0] + q[2] * 0.2) * R, cy: (q[1] + q[2] * 0.2) * R, r: f2(q[2] * R * 0.72), fill: "#EAE7DA" }, c); });
    S("path", { d: "M0," + -R + " A" + R + "," + R + " 0 0 0 0," + R + " A" + f2(R * 0.78) + "," + R + " 0 0 1 0," + -R + " Z", fill: "#1B2A33", opacity: 0.2 }, c); gl.at(0, 0, 0.5, 1);
    return { g: g, R: R, P: [0.836, -0.318], at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a station on the ground: a mast with a white dome that listens. foot at (0, 0)
  function base(parent, h) {
    var g = S("g", { filter: lift(parent) }, parent); S("path", { d: "M0," + -h * 0.46 + " L" + -h * 0.2 + ",0 M0," + -h * 0.46 + " L" + h * 0.2 + ",0 M0," + -h * 0.82 + " V0", stroke: "#6E7D86", "stroke-width": h * 0.042, "stroke-linecap": "round", fill: "none" }, g);
    S("path", { d: rr(-h * 0.085, -h * 0.62, h * 0.17, h * 0.2, h * 0.02), fill: paper(parent, "#E8E1CF") }, g); S("path", { d: rr(-h * 0.055, -h * 0.585, h * 0.11, h * 0.05, h * 0.01), fill: "#2E7CC8" }, g); S("path", { d: rr(-h * 0.17, -h * 0.86, h * 0.34, h * 0.05, h * 0.015), fill: "#8C9AA2" }, g);
    S("path", { d: "M" + -h * 0.145 + "," + -h * 0.855 + " A" + h * 0.145 + "," + h * 0.145 + " 0 0 1 " + h * 0.145 + "," + -h * 0.855 + " Z", fill: paper(parent, "#FBF6EA") }, g); return { g: g, h: h, top: -h * 0.93, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // one of the new, low satellites: small and flat
  function leo(parent, w, o) {
    var g = S("g", null, parent), gl = o && o.glow ? V4.glow(g, "teal", w * 0.8) : null, b = S("g", { filter: lift(parent) }, g); if (gl) gl.at(0, 0, 0.6, 1); S("path", { d: "M" + -w / 2 + ",0 H" + w / 2, stroke: "#B9C7CE", "stroke-width": w * 0.03 }, b);
    [-1, 1].forEach(function (k) { var x = k > 0 ? w * 0.2 : -w * 0.5; S("path", { d: rr(x, -w * 0.1, w * 0.3, w * 0.2, w * 0.012), fill: "#1F8A86" }, b); S("path", { d: "M" + (x + w * 0.1) + "," + -w * 0.1 + " v" + w * 0.2 + " M" + (x + w * 0.2) + "," + -w * 0.1 + " v" + w * 0.2, stroke: "#BFE6DF", "stroke-width": w * 0.012 }, b); });
    S("path", { d: rr(-w * 0.15, -w * 0.13, w * 0.3, w * 0.26, w * 0.03), fill: "#F4EFE2" }, b); S("path", { d: rr(-w * 0.1, -w * 0.08, w * 0.2, w * 0.09, w * 0.015), fill: "#C8442F" }, b); S("path", { d: "M" + -w * 0.07 + "," + w * 0.13 + " h" + w * 0.14 + " l" + w * 0.035 + "," + w * 0.07 + " h" + -w * 0.21 + " Z", fill: "#8C9AA2" }, b);
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }
  // a passenger plane from above, its nose up; L long
  function plane(parent, L, col) {
    var g = S("g", { filter: lift(parent) }, parent), k = L / 100, z = function (d) { return d.replace(/-?\d+(\.\d+)?/g, function (n) { return f2(n * k); }); };
    S("path", { d: z("M0,-14 L48,16 L48,23 L0,10 L-48,23 L-48,16 Z M0,34 L19,45 L19,50 L0,45 L-19,50 L-19,45 Z"), fill: paper(parent, "#D5DADB") }, g); S("path", { d: z("M-22,-2 v9 h5 v-9 Z M17,-2 v9 h5 v-9 Z"), fill: "#8C9AA2" }, g); S("path", { d: z("M0,-50 C4,-48 6,-41 6,-34 L6,30 C6,40 3,47 0,50 C-3,47 -6,40 -6,30 L-6,-34 C-6,-41 -4,-48 0,-50 Z"), fill: paper(parent, "#FBF8EE") }, g); S("path", { d: z("M-4,-41 L4,-41 L3,-37 L-3,-37 Z"), fill: "#2B3A45" }, g); S("path", { d: z("M-1.4,32 h2.8 v17 h-2.8 Z"), fill: col || C.red }, g);
    return { g: g, at: function (x, y, q) { xf(g, x, y, q); return this; } };
  }

  window.GPS = { W: function (p, s, n) { return find(p, s, n, false); }, WE: function (p, s, n) { return find(p, s, n, true); }, open: open, sky: sky, star: star, flick: flick, spark: spark, twinkle: twinkle, twinkles: twinkles, glint: glint, lit: lit, lit2: lit2, dot: dot, clock: clock, watch: watch, hourglass: hourglass, eye: eye, sat: sat, fleet: fleet, sputnik: sputnik, street: street, car: car, phone: phone, mini: mini, ruler: ruler, dim: dim, pulse: pulse, cross: cross, bubble: bubble, rain: rain, bolt: bolt, hyper: hyper, frame: frame, half: half, sun: sun, compass: compass, logline: logline, arrow: arrow, deck: deck, h1: h1, tall: tall, cabin: cabin, isle: isle, BARBADOS: BARBADOS, steamer: steamer, mastR: mastR, scope: scope, receiver: receiver, tone: tone, LORAN: LORAN, orbit: orbit, squeeze: squeeze, transit: transit, shade: shade, moon: moon, base: base, leo: leo, plane: plane, BLUE: BLUE, GOLD: GOLD, paper: paper, lift: lift };
})();
