// c2 helpers for ep-004 "The Cable", chapter "The fault": piece renderer in the kit's cut-paper style, transform
// proxies, and this chapter's own drawings (cable coils in a yard, sun, magnifier, operator, dial, Whitehouse's figure,
// induction coil, Thomson's mirror galvanometer, slate water). The cable itself is assets/c2/cutaway.js.
(function () {
  var NS = "http://www.w3.org/2000/svg";
  function S(tag, a, p) {
    var e = document.createElementNS(NS, tag);
    if (a) for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (p) p.appendChild(e);
    return e;
  }
  function f2(v) { return Math.round(v * 100) / 100; }
  var COL = (window.CABLE_ICONS && window.CABLE_ICONS.colors) || {};
  var P = Object.assign({ copper: "#C8743A", copperDark: "#8E4A22", copperLight: "#E39A5C", gum: "#A8742E", gumDark: "#6E4A20",
    gumSheen: "#D9A95A", hemp: "#5A3E26", armour: "#8B9196", armourDark: "#5E656B", cream: "#F4F0E6", ink: "#242018" }, COL);
  P.slate = "#2A3238"; P.slateDeep = "#1E2529"; P.hot = "#FFC873"; P.ivory = "#F4F0E6"; P.paper2 = "#E9DFC6";
  function hex(c) { return (window.Kit && Kit.C[c]) || P[c] || c; }

  // pieces: {d|circle|ellipse|rect|text, fill, solid, stroke, sw, dash, flat, opacity, transform, name}
  function draw(st, parent, pieces) {
    var parts = {};
    pieces.forEach(function (p) {
      var a = { transform: p.transform, opacity: p.opacity, filter: p.flat ? null : Kit.filter(st.svg, p.filter || "piece") };
      a.fill = p.fill ? (p.solid ? hex(p.fill) : Kit.paperFill(st.svg, hex(p.fill))) : "none";
      if (p.stroke) {
        a.stroke = hex(p.stroke); a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round";
        if (p.dash) a["stroke-dasharray"] = p.dash;
      }
      if (p.evenodd) a["fill-rule"] = "evenodd";
      var e;
      if (p.circle) { a.cx = p.circle[0]; a.cy = p.circle[1]; a.r = p.circle[2]; e = S("circle", a, parent); }
      else if (p.ellipse) { a.cx = p.ellipse[0]; a.cy = p.ellipse[1]; a.rx = p.ellipse[2]; a.ry = p.ellipse[3]; e = S("ellipse", a, parent); }
      else if (p.rect) { a.x = p.rect[0]; a.y = p.rect[1]; a.width = p.rect[2]; a.height = p.rect[3]; a.rx = p.rect[4] || 0; e = S("rect", a, parent); }
      else if (p.text != null) {
        a.x = p.x || 0; a.y = p.y || 0; a["text-anchor"] = p.anchor || "middle";
        a["font-family"] = p.mono ? "IBM Plex Mono, monospace" : "Newsreader, serif"; a["font-size"] = p.size || 30;
        a["font-weight"] = p.weight || (p.mono ? 600 : 700); if (p.tracking) a["letter-spacing"] = p.tracking;
        if (p.mono) a["class"] = "kit-mono";
        a.fill = hex(p.fill || "ink"); e = S("text", a, parent); e.textContent = p.text;
      }
      else { a.d = p.d; e = S("path", a, parent); }
      if (p.name) parts[p.name] = e;
    });
    return parts;
  }
  // transform proxy: { outer, g, p:{dx,dy,r,ds,o}, set() }; pivot at (x, y)
  function obj(parent, o) {
    o = o || {};
    var outer = S("g", null, parent), inner = S("g", null, outer);
    var api = { outer: outer, g: inner, x: o.x || 0, y: o.y || 0, s: o.s || 1, p: { dx: 0, dy: 0, r: 0, ds: 1, o: o.hidden ? 0 : 1 } };
    api.set = function () {
      var p = api.p, s = api.s * p.ds;
      outer.setAttribute("transform", "translate(" + f2(api.x + p.dx) + "," + f2(api.y + p.dy) + ") rotate(" + f2(p.r) + ") scale(" + f2(s) + ")");
      outer.setAttribute("opacity", f2(Math.max(0, Math.min(1, p.o))));
    };
    api.set();
    return api;
  }
  function tw(tl, o, t, from, to, dur, ease) {
    tl.fromTo(o.p, Object.assign({}, from), Object.assign({ duration: dur, ease: ease || "power2.out", onUpdate: o.set, immediateRender: false }, to), t);
  }
  function place(tl, o, t, po) {
    po = po || {};
    var dir = po.from || "bottom", dist = po.dist || 40, rot = po.rot != null ? po.rot : 3;
    var dx = dir === "left" ? -dist : dir === "right" ? dist : 0, dy = dir === "top" ? -dist : dir === "bottom" ? dist : 0;
    tw(tl, o, t, { dx: dx, dy: dy, r: rot }, { dx: 0, dy: 0, r: 0 }, po.dur || 0.55, "back.out(1.2)");
    tw(tl, o, t, { o: 0 }, { o: 1 }, 0.14, "none");
  }
  function pop(tl, o, t, dur) { tw(tl, o, t, { ds: 0.3, o: 0 }, { ds: 1, o: 1 }, dur || 0.3, "back.out(1.6)"); }
  // lift a proxy off (paper lift: up, small turn, fade)
  function lift(tl, o, t, dur) { tw(tl, o, t, { dy: 0, r: 0, o: 1 }, { dy: -26, r: 3, o: 0 }, dur || 0.5, "power2.in"); }
  function monoLabel(st, parent, x, y, text, o) {
    o = o || {};
    var t = S("text", { x: x, y: y, "text-anchor": o.anchor || "start", "font-family": "IBM Plex Mono, monospace", class: "kit-mono",
      "font-size": o.size || 24, "font-weight": o.weight || 600, "letter-spacing": o.tracking || "0.14em", fill: hex(o.fill || "ink"),
      stroke: o.halo ? hex(o.halo) : null, "stroke-width": o.halo ? 7 : null, "paint-order": "stroke", "stroke-linejoin": "round" }, parent);
    t.textContent = String(text).toUpperCase();
    return t;
  }

  // --------------------------------------------------------------- drawings (each centred at 0,0 unless noted)
  // a coil of finished cable lying on its side (top view ellipse rings), centre (0,0)
  function coil(w, h) {
    var out = [{ ellipse: [0, 10, w * 0.5, h * 0.5], fill: "#3A332C" }];
    for (var i = 0; i < 5; i++) {
      var k = 1 - i * 0.12;
      out.push({ ellipse: [0, 6 - i * 3, w * 0.5 * k, h * 0.5 * k], stroke: i % 2 ? "#6A635A" : "#4B443C", sw: 9, flat: true });
    }
    out.push({ ellipse: [0, -6, w * 0.22, h * 0.2], fill: "#D9CFB6", flat: true });
    out.push({ d: "M" + f2(w * 0.12) + "," + f2(-h * 0.36) + " Q" + f2(w * 0.3) + "," + f2(-h * 0.5) + " " + f2(w * 0.44) + "," + f2(-h * 0.2), stroke: "#8B9196", sw: 4, flat: true, opacity: 0.9 });
    return out;
  }
  function sun(r) {
    var out = [], n = 12;
    for (var i = 0; i < n; i++) {
      var a = i / n * Math.PI * 2, a1 = a - 0.13, a2 = a + 0.13;
      out.push({ d: "M" + f2(Math.cos(a1) * r * 1.12) + "," + f2(Math.sin(a1) * r * 1.12) + " L" + f2(Math.cos(a) * r * 1.6) + "," + f2(Math.sin(a) * r * 1.6) + " L" + f2(Math.cos(a2) * r * 1.12) + "," + f2(Math.sin(a2) * r * 1.12) + "Z", fill: "#E9A23B", flat: true });
    }
    out.unshift({ circle: [0, 0, r * 1.62], fill: "#F1C567", opacity: 0, flat: true });
    out.push({ circle: [0, 0, r], fill: "#E2AF51" });
    out.push({ circle: [0, 0, r * 0.72], fill: "#EDC066", flat: true });
    return out;
  }
  // magnifier: lens centre (0,0), handle to lower right
  function magnifierFrame(r) {
    return [
      { d: "M" + f2(r * 0.68) + "," + f2(r * 0.68) + " L" + f2(r * 1.55) + "," + f2(r * 1.55), stroke: "#5A3E26", sw: 26 },
      { d: "M" + f2(r * 0.7) + "," + f2(r * 0.7) + " L" + f2(r * 0.95) + "," + f2(r * 0.95), stroke: "#8B9196", sw: 30, flat: true },
      { circle: [0, 0, r + 9], stroke: "#5E656B", sw: 18 },
      { circle: [0, 0, r + 9], stroke: "#B4B9BC", sw: 4, flat: true, opacity: 0.7 }
    ];
  }
  // the zoomed gum inside the lens (clip to the lens yourself): copper below, gum above with a thin spot at x 0
  function lensContent(r) {
    var top = [], i, x;
    for (i = 0; i <= 40; i++) { x = -r * 1.2 + i * r * 2.4 / 40; var dip = Math.exp(-Math.pow(x / (r * 0.28), 2)); top.push([x, -r * 0.42 + dip * r * 0.44]); }
    var d = "M" + top.map(function (p) { return f2(p[0]) + "," + f2(p[1]); }).join(" L") + " L" + f2(r * 1.2) + "," + f2(r * 0.1) + " L" + f2(-r * 1.2) + "," + f2(r * 0.1) + " Z";
    return [
      { rect: [-r * 1.2, -r * 1.2, r * 2.4, r * 2.4], fill: "#EFE7D2", flat: true },
      { rect: [-r * 1.2, -r * 1.2, r * 2.4, r * 1.3], fill: "#5A3E26", flat: true },
      { d: d, fill: "#A8742E", flat: true },
      { d: "M" + top.map(function (p) { return f2(p[0]) + "," + f2(p[1] + 12); }).join(" L"), stroke: "#D9A95A", sw: 6, flat: true, opacity: 0.7 },
      { rect: [-r * 1.2, r * 0.1, r * 2.4, r * 1.2], fill: "#C8743A", flat: true },
      { d: "M" + f2(-r * 1.2) + "," + f2(r * 0.3) + " H" + f2(r * 1.2), stroke: "#E39A5C", sw: 8, flat: true, opacity: 0.8 }
    ];
  }
  // a seated operator in profile facing right, hunched toward a dial; seat base at (0,0)
  function operator() {
    return [
      { d: "M-60,0 H40 V-14 H-60Z", fill: "#6E4A20" },                         // bench
      { d: "M-54,0 V40 M30,0 V40", stroke: "#6E4A20", sw: 8 },
      { d: "M-46,-14 C-52,-60 -36,-112 6,-124 C30,-120 40,-96 34,-70 L14,-14Z", fill: "#3D4650" }, // coat, hunched
      { d: "M14,-14 L70,-12 L74,30 H60 L58,0 H14Z", fill: "#2E353C" },          // legs
      { d: "M8,-104 C34,-96 52,-82 66,-62", stroke: "#3D4650", sw: 20 },         // arm reaching
      { circle: [70, -60, 10], fill: "#E0C4A0" },                                 // hand
      { circle: [32, -146, 26], fill: "#E0C4A0" },                                // head, leaning in
      { d: "M8,-158 C14,-178 50,-180 58,-156 C46,-162 22,-164 8,-158Z", fill: "#3A332C", flat: true } // hair
    ];
  }
  // a round meter dial, centre (0,0), radius r; needle returned separately (pivot 0,0, pointing up at 0 deg)
  function dialFace(r, ticks) {
    var out = [{ circle: [0, 0, r + 14], fill: "#5A3E26" }, { circle: [0, 0, r], fill: "#F4F0E6", flat: true }];
    var n = ticks || 9;
    for (var i = 0; i < n; i++) {
      var a = (-70 + i * 140 / (n - 1)) * Math.PI / 180;
      var r1 = r * 0.78, r2 = r * (i % 2 ? 0.86 : 0.92);
      out.push({ d: "M" + f2(Math.sin(a) * r1) + "," + f2(-Math.cos(a) * r1) + " L" + f2(Math.sin(a) * r2) + "," + f2(-Math.cos(a) * r2), stroke: "#242018", sw: 3, flat: true });
    }
    out.push({ d: "M" + f2(Math.sin(-70 * Math.PI / 180) * r * 0.7) + "," + f2(-Math.cos(-70 * Math.PI / 180) * r * 0.7) + " A" + f2(r * 0.7) + "," + f2(r * 0.7) + " 0 0 1 " + f2(Math.sin(70 * Math.PI / 180) * r * 0.7) + "," + f2(-Math.cos(70 * Math.PI / 180) * r * 0.7), stroke: "#242018", sw: 2, flat: true, opacity: 0.5 });
    return out;
  }
  function needle(r, color) {
    return [{ d: "M-4,0 L0," + f2(-r * 0.82) + " L4,0Z", fill: color || "#C03F27", solid: true, flat: true }, { circle: [0, 0, 9], fill: "#242018", solid: true, flat: true }];
  }
  // a Victorian gentleman, standing, frontal, faceless (anonymous paper figure); feet at (0,0)
  function gentleman() {
    return [
      { d: "M-34,-20 L-30,0 H-8 L-6,-20Z M6,-20 L8,0 H30 L34,-20Z", fill: "#2B2622" },
      { d: "M-52,-150 C-56,-110 -60,-60 -50,-18 H50 C60,-60 56,-110 52,-150 C30,-166 -30,-166 -52,-150Z", fill: "#2F3940" },
      { d: "M-14,-160 L0,-112 L14,-160Z", fill: "#F4F0E6", flat: true },
      { d: "M-6,-150 L0,-120 L6,-150Z", fill: "#2B2622", flat: true },
      { d: "M-52,-148 C-70,-110 -72,-70 -64,-40 L-50,-42 C-54,-74 -50,-110 -40,-140Z M52,-148 C70,-110 72,-70 64,-40 L50,-42 C54,-74 50,-110 40,-140Z", fill: "#27313A" },
      { circle: [-57, -36, 10], fill: "#E0C4A0" }, { circle: [57, -36, 10], fill: "#E0C4A0" },
      { ellipse: [0, -192, 26, 31], fill: "#E0C4A0" },
      { d: "M-34,-214 H34 V-220 H-34Z M-24,-220 L-22,-268 H22 L24,-220Z", fill: "#1F1B18" }  // top hat
    ];
  }
  // a big induction coil on a wooden base: centre (0,0), about 380 x 200
  function inductionCoil() {
    var out = [
      { rect: [-200, 50, 400, 40, 6], fill: "#8A5A34" },
      { rect: [-190, 44, 380, 10, 3], fill: "#A9764A", flat: true },
      { d: "M-150,50 V20 H-120 V50Z M120,50 V20 H150 V50Z", fill: "#6E4A20" },
      { rect: [-170, -70, 340, 110, 18], fill: "#C8743A" }
    ];
    for (var x = -160; x <= 160; x += 12) out.push({ d: "M" + x + ",-66 L" + (x - 6) + ",36", stroke: "#8E4A22", sw: 3, flat: true, opacity: 0.7 });
    out.push({ d: "M-170,-40 H170", stroke: "#E39A5C", sw: 8, flat: true, opacity: 0.6 });
    out.push({ ellipse: [-170, -15, 16, 55], fill: "#2B2622" }, { ellipse: [170, -15, 16, 55], fill: "#2B2622" });
    out.push({ d: "M-110,-70 V-104 M110,-70 V-104", stroke: "#5E656B", sw: 7 });
    out.push({ circle: [-110, -110, 11], fill: "#8B9196" }, { circle: [110, -110, 11], fill: "#8B9196" });
    return out;
  }
  // the mirror on a thread: bracket at (0,0), mirror hangs at (0, L)
  function mirrorRig(L) {
    return [
      { d: "M-70,-12 H70 V8 H-70Z", fill: "#8A5A34" },
      { d: "M0,8 V" + (L - 26), stroke: "#F4F0E6", sw: 2, flat: true },
      { rect: [-10, L - 64, 20, 22, 3], fill: "#5E656B" },  // tiny magnet
      { ellipse: [0, L, 22, 26], fill: "#8B9196" },
      { ellipse: [0, L, 17, 21], fill: "#DCE6E6", flat: true },
      { d: "M-8," + (L - 10) + " Q-2," + (L - 18) + " 6," + (L - 14), stroke: "#FFFFFF", sw: 3, flat: true, opacity: 0.9 }
    ];
  }
  function lamp() {
    return [
      { rect: [-34, 30, 68, 16, 4], fill: "#5A3E26" },
      { d: "M-26,30 V-30 H26 V30Z", fill: "#3D4650" },
      { d: "M-26,-30 L-34,-46 H34 L26,-30Z", fill: "#2E353C" },
      { circle: [-26, 0, 14], fill: "#F1C567" }
    ];
  }
  // paper scale strip: centre (0,0), width w
  function scaleStrip(w) {
    var out = [{ rect: [-w / 2, -26, w, 52, 4], fill: "#F4F0E6" }];
    for (var i = 0; i <= 20; i++) { var x = -w / 2 + 20 + i * (w - 40) / 20; out.push({ d: "M" + f2(x) + ",-22 V" + (i % 5 ? -8 : 2), stroke: "#242018", sw: 2.5, flat: true }); }
    return out;
  }


  // --------------------------------------------------------------- camera (round 2)
  // Moves the scene's world (st.svg, st.layer, st.top) together; the chrome stays fixed. A focus point (fx, fy) in
  // world px is put at the frame centre at scale s. Calls must be made in time order (each starts where the last ended).
  function camera(st, tl, o) {
    o = o || {};
    var els = [st.svg, st.layer, st.top];
    els.forEach(function (e) { e.style.overflow = "visible"; e.style.transformOrigin = "960px 540px"; });
    var cur = { fx: o.fx != null ? o.fx : 960, fy: o.fy != null ? o.fy : 540, s: o.s || 1 };
    var st8 = Object.assign({}, cur);
    function apply() {
      var tx = -st8.s * (st8.fx - 960), ty = -st8.s * (st8.fy - 540);
      var tr = "translate(" + f2(tx) + "px," + f2(ty) + "px) scale(" + Math.round(st8.s * 10000) / 10000 + ")";
      for (var i = 0; i < els.length; i++) els[i].style.transform = tr;
    }
    apply();
    var api = {
      state: st8,
      to: function (t, fx, fy, s, dur, ease) {
        var from = Object.assign({}, cur), to = { fx: fx, fy: fy, s: s };
        tl.fromTo(st8, from, Object.assign({ duration: dur, ease: ease || "power3.inOut", onUpdate: apply, immediateRender: false }, to), t);
        cur = to; return api;
      },
      // follow a moving point: fn(k) -> [fx, fy] for k 0..1, at scale s (eases the scale from the current one)
      follow: function (t, dur, fn, s, ease) {
        var p = { k: 0 }, s0 = cur.s;
        tl.fromTo(p, { k: 0 }, { k: 1, duration: dur, ease: ease || "none", immediateRender: false, onUpdate: function () {
          var q = fn(p.k); st8.fx = q[0]; st8.fy = q[1]; st8.s = s0 + (s - s0) * Math.min(1, p.k * 3); apply(); } }, t);
        var e = fn(1); cur = { fx: e[0], fy: e[1], s: s }; return api;
      },
      screen: function (x, y) { return [960 + cur.s * (x - cur.fx), 540 + cur.s * (y - cur.fy)]; }
    };
    return api;
  }

  window.C2 = { camera: camera, S: S, f2: f2, P: P, hex: hex, draw: draw, obj: obj, tw: tw, place: place, pop: pop, lift: lift, monoLabel: monoLabel,
    coil: coil, sun: sun, magnifierFrame: magnifierFrame, lensContent: lensContent, operator: operator, dialFace: dialFace,
    needle: needle, gentleman: gentleman, inductionCoil: inductionCoil, mirrorRig: mirrorRig, lamp: lamp, scaleStrip: scaleStrip,
    reasons: function () { return (window.CABLE_ICONS && window.CABLE_ICONS.reasons) || null; } };
})();
