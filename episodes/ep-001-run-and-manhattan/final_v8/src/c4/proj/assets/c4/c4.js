/* c4 (round 3) "Two ships" + "The siege": chapter-local cutouts, ships with waving flags, the garrison and day cards. */
(function () {
  var NS = "http://www.w3.org/2000/svg";
  function S(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function col(c) { return Kit.C[c] || c; }

  // own cutout with the kit's structure (outer > body > wob > lifted art), so Kit.place / Kit.exit work on it
  function cut(st, pieces, o) {
    o = o || {};
    var parent = o.parent || st.top, sc = o.scale != null ? o.scale : (o.size ? o.size / 200 : 1);
    var outer = S("g", { transform: "translate(" + (o.x || 0) + "," + (o.y || 0) + ") rotate(" + (o.rotate || 0) + ") scale(" + sc * (o.flip || 1) + "," + sc + ")" }, parent);
    var body = S("g", null, outer), wob = S("g", null, body);
    var a = S("g", { filter: o.paper === false ? null : Kit.filter(st.svg, "lift") }, wob);
    var parts = {};
    (function draw(par, list) {
      list.forEach(function (p) {
        if (p.group) { var gg = S("g", { transform: p.transform }, par); if (p.name) parts[p.name] = gg; draw(gg, p.group); return; }
        var at = { fill: p.fill ? (p.solid ? col(p.fill) : Kit.paperFill(st.svg, col(p.fill))) : "none", opacity: p.opacity, transform: p.transform,
          filter: p.flat ? null : Kit.filter(st.svg, "piece") };
        if (p.stroke) { at.stroke = col(p.stroke); at["stroke-width"] = p.sw || 3; at["stroke-linecap"] = "round"; at["stroke-linejoin"] = "round"; if (p.dash) at["stroke-dasharray"] = p.dash; }
        var e;
        if (p.circle) { at.cx = p.circle[0]; at.cy = p.circle[1]; at.r = p.circle[2]; e = S("circle", at, par); }
        else if (p.ellipse) { at.cx = p.ellipse[0]; at.cy = p.ellipse[1]; at.rx = p.ellipse[2]; at.ry = p.ellipse[3]; e = S("ellipse", at, par); }
        else if (p.text != null) {
          at.x = p.x || 0; at.y = p.y || 0; at["text-anchor"] = p.anchor || "middle"; at["font-family"] = p.font || "Newsreader";
          at["font-size"] = p.size || 30; at["font-weight"] = p.weight || 600; at["letter-spacing"] = p.tracking; at.fill = col(p.fill || "ink");
          if (p.italic) at["font-style"] = "italic";
          e = S("text", at, par); e.textContent = p.text;
        } else { at.d = p.d; e = S("path", at, par); }
        if (p.name) parts[p.name] = e;
      });
    })(a, pieces);
    var obj = { el: outer, body: body, wob: wob, parts: parts, x: o.x || 0, y: o.y || 0, scale: sc };
    return obj;
  }

  // ---- pieces (≈200 units tall, centred on 0,0)
  var P = {};
  // a folded letter: parchment sheet, folded flap, wax seal (orange for the VOC)
  P.letter = function () {
    var L = [];
    for (var i = 0; i < 6; i++) { var y = -40 + i * 16, w = i === 5 ? 70 : 150 - (i % 3) * 14; L.push("M" + (-w / 2 - 6) + "," + y + " l" + w + ",0"); }
    return [
      { d: "M-112,-74 L110,-80 L114,76 L-110,80Z", fill: "parchment" },
      { d: L.join(" "), stroke: "ink", sw: 2.4, flat: true, opacity: 0.5, dash: "11 4 26 5 16 4" },
      { d: "M-112,-74 L110,-80 L2,6Z", fill: "#E1D3AE" },
      { d: "M-112,-74 L2,6 L110,-80", stroke: "#B9A77F", sw: 1.6, flat: true },
      { d: "M-24,4 L-36,46 L-22,36 L-14,50Z M28,4 L40,46 L26,36 L18,50Z", fill: "#B95E1F" }
    ];
  };
  // a plain agreement sheet with ruled lines and a red seal (no text)
  P.sheet = function () {
    var L = []; for (var i = 0; i < 7; i++) { var y = -62 + i * 18, w = i === 6 ? 80 : 150 - (i % 3) * 16; L.push("M" + (-w / 2) + "," + y + " l" + w + ",0"); }
    return [
      { d: "M-100,-90 L98,-94 L102,92 L-98,96Z", fill: "parchment" },
      { d: L.join(" "), stroke: "ink", sw: 2.4, flat: true, opacity: 0.45, dash: "11 4 26 5 16 4" },
      { d: "M44,62 L36,96 L48,88 L54,100Z M66,62 L74,96 L62,88 L56,100Z", fill: "#9E2A22" },
      { circle: [55, 62, 20], fill: "mace" },
      { circle: [55, 62, 12], stroke: "#8A2420", sw: 2.5, flat: true }
    ];
  };
  // Dutch boat as a dark paper silhouette (night)
  P.boatSil = function () {
    return [
      { d: "M-100,-4 L100,-4 C88,16 60,22 0,22 C-60,22 -88,16 -100,-4Z", fill: "#0E161D", stroke: "#566B7A", sw: 2.5 },
      { d: "M-60,-4 L-66,-30 M-20,-4 L-24,-30 M20,-4 L16,-30 M60,-4 L56,-30", stroke: "#566B7A", sw: 4, flat: true },
      { d: "M-6,-4 L-6,-96", stroke: "#566B7A", sw: 4, flat: true },
      { d: "M-2,-92 C24,-80 44,-50 48,-16 L-2,-16Z", fill: "#3A4C5A", stroke: "#6E8494", sw: 2 }
    ];
  };
  // small open rowing boat, side view (waterline y=0)
  P.rowboat = function () {
    return [
      { d: "M-96,-26 L96,-26 C88,4 60,14 0,14 C-60,14 -88,4 -96,-26Z", fill: "#7A5232" },
      { d: "M-92,-20 L92,-20", stroke: "#4E3220", sw: 3, flat: true },
      { d: "M-40,-22 L-90,22 M40,-22 L-10,22", stroke: "#4E3220", sw: 3, flat: true }
    ];
  };
  // a goat, side view, facing left
  P.goat = function () {
    return [
      { d: "M-40,-10 C-40,-34 30,-40 52,-22 C66,-12 64,16 50,24 L-30,24 C-44,18 -46,4 -40,-10Z", fill: "#E8E0CC" },
      { d: "M-30,22 L-34,70 L-24,70 L-20,24Z M-6,24 L-8,70 L2,70 L4,24Z M28,24 L26,70 L36,70 L38,24Z M46,20 L50,70 L60,70 L56,18Z", fill: "#D6CCB4" },
      { d: "M-36,-14 C-46,-30 -58,-44 -62,-50 C-74,-50 -86,-40 -88,-30 C-88,-20 -78,-14 -66,-16 C-56,-12 -44,-4 -36,-4Z", fill: "#E8E0CC" },
      { d: "M-64,-50 C-62,-68 -50,-78 -38,-80 C-48,-70 -54,-60 -56,-48Z", fill: "#8C7A5C" },
      { d: "M-84,-22 C-86,-8 -82,2 -76,6 C-74,-4 -74,-12 -76,-18Z", fill: "#BFB49A" },
      { d: "M-58,-46 C-48,-50 -40,-46 -38,-40 C-46,-38 -52,-40 -58,-46Z", fill: "#D6CCB4" },
      { d: "M52,-22 C60,-30 66,-34 70,-30 C66,-24 60,-20 56,-16Z", fill: "#D6CCB4" },
      { circle: [-74, -38, 2.6], fill: "#2B1D12", solid: true, flat: true }
    ];
  };
  // a clod of earth with a few roots and grass
  P.clod = function () {
    return [
      { d: "M-70,20 C-80,-10 -56,-36 -20,-40 C10,-50 52,-38 68,-14 C82,8 70,34 40,40 C10,48 -40,46 -70,20Z", fill: "#6B4A2E" },
      { d: "M-50,-6 C-30,-24 0,-30 30,-22 M-40,14 C-10,4 20,6 50,0", stroke: "#4E3220", sw: 3, flat: true },
      { d: "M-30,-38 L-36,-62 M-20,-40 L-14,-66 M0,-44 L-4,-70 M14,-44 L22,-64 M30,-40 L30,-60", stroke: "#376B67", sw: 4 }
    ];
  };
  // a top-view English fort: square with four bastions
  P.fortEN = function () {
    var b = "M-60,-60 L-30,-60 L-20,-74 L20,-74 L30,-60 L60,-60 L74,-20 L74,20 L60,60 L30,60 L20,74 L-20,74 L-30,60 L-60,60 L-74,20 L-74,-20Z";
    return [
      { d: b, fill: "stone" },
      { d: "M-40,-40 L40,-40 L40,40 L-40,40Z", fill: "stoneLight" },
      { d: "M-14,-14 L14,-14 L14,14 L-14,14Z", fill: "#8E3B2A" }
    ];
  };
  // a sack of sago with its label
  P.sago = function () {
    return [
      { d: "M-30,-52 C-70,-40 -84,10 -78,50 C-72,80 -40,88 0,88 C40,88 72,80 78,50 C84,10 70,-40 30,-52Z", fill: "burlap" },
      { d: "M-24,-56 C-34,-80 -16,-92 0,-84 C16,-92 34,-80 24,-56Z", fill: "burlapDark" },
      { d: "M-32,-54 C-12,-46 12,-46 32,-54", stroke: "#6E5A3A", sw: 5 },
      { text: "SAGO", x: 0, y: 34, size: 34, font: "IBM Plex Mono", weight: 700, fill: "#4E3220", tracking: "0.06em", flat: true }
    ];
  };

  // ---- a ship (kit vehicle) inside a wrapper <g> (no transform attribute, safe to tween x/y), with a waving flag on the
  // main mast. englishShip: the built-in St George cloth is hidden and replaced by the waving flag at the same hoist.
  // ship(st, { type, x, y, scale, flip, flag, flagW, parent }) → { g, v, flag, setFlag(tl, t, type) }
  function ship(st, o) {
    var parent = o.parent || st.svg, g = S("g", null, parent), sc = o.scale || 0.4, flip = o.flip || 1;
    var v = Kit.vehicle(g, o.type || "englishShip", { scale: sc });
    v.setPose(o.x, o.y, 0, flip);
    var kids = v.art.childNodes, hx, hy;
    if ((o.type || "englishShip") === "englishShip") {
      for (var i = kids.length - 3; i < kids.length; i++) kids[i].setAttribute("opacity", 0);
      hx = o.x + 4 * sc * flip; hy = o.y - 186 * sc;
    } else { hx = o.x + 4 * sc * flip; hy = o.y - 172 * sc; S("path", { d: "M" + hx + "," + (o.y - 150 * sc) + " L" + hx + "," + hy, stroke: "#4E3220", "stroke-width": 2.5 * sc / 0.4 }, g); }
    var fw = o.flagW || Math.max(26, 54 * sc);
    var api = { g: g, v: v, flags: {}, hoist: [hx, hy], fw: fw };
    function mk(type) { var f = Kit.flag(g, type, { x: hx, y: hy, w: fw, pole: 0, amp: 1.2 }); api.flags[type] = f; return f; }
    if (o.flag !== false) api.flag = mk(o.flag || (o.type === "eastIndiaman" ? "voc" : "england1616"));
    api.setFlag = function (tl, t, type) {
      var old = api.flag, nf = mk(type);
      tl.fromTo(nf.body, { opacity: 0, scaleY: 0.2, svgOrigin: "0 0" }, { opacity: 1, scaleY: 1, duration: 0.35, ease: "back.out(1.6)", svgOrigin: "0 0", immediateRender: true }, t + 0.25);
      if (old) tl.to(old.body, { opacity: 0, duration: 0.25, ease: "power1.in" }, t);
      api.flag = nf;
      return nf;
    };
    return api;
  }

  // ---- day counter (one function of FILM-LOCAL chapter time, so every scene shows the same value at the same moment)
  var DAYKEYS = [[80.91, 1], [89.8, 730], [96.1, 900], [102.2, 1100], [105.9, 1388], [138.1, 1400]];
  function dayAt(t) {
    if (t <= DAYKEYS[0][0]) return DAYKEYS[0][1];
    for (var i = 1; i < DAYKEYS.length; i++) if (t <= DAYKEYS[i][0]) {
      var a = DAYKEYS[i - 1], b = DAYKEYS[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]);
    }
    return DAYKEYS[DAYKEYS.length - 1][1];
  }
  // days(st, tl, g0, len, { stopAt }) → card. g0 = the scene's start in chapter time.
  function days(st, tl, g0, len, o) {
    o = o || {};
    var c = Kit.card(st, { x: 66, y: 896, w: 330, eyebrow: "Siege of Run", big: "Day 1", bigSize: 50, bigColor: "ink" });
    c.parts.big.style.whiteSpace = "nowrap";
    var node = c.parts.big, pr = { t: 0 }, stop = o.stopAt == null ? 1e9 : o.stopAt;
    function put() { var gt = g0 + pr.t; node.textContent = (o.endText && gt >= stop) ? o.endText : "Day " + Kit.fmtInt(Math.round(dayAt(Math.min(gt, stop)))); }
    put();
    tl.fromTo(pr, { t: 0 }, { t: len, duration: len, ease: "none", onUpdate: put, immediateRender: false }, 0);
    return c;
  }
  // garrison(st, opts) → { card, waffle, all }: the 39 Englishmen on Run, lower left, identical in every siege scene
  function garrison(st, o) {
    o = o || {};
    var y = o.y == null ? 700 : o.y;
    var card = Kit.card(st, { x: 66, y: y, w: 330, eyebrow: "Courthope's men on Run", big: "", bigSize: 10 });
    card.parts.big.style.height = "92px";
    var w = Kit.waffle(st, 39, { shape: "figure", cols: 13, size: 18, gap: 4, x: 104, y: y + 72, color: "red", fillColor: "red", filled: 39 });
    return { card: card, waffle: w, all: [card.el, w.el] };
  }

  // ---- Courthope: no portrait survives, so a solid ink-black shadow silhouette of an Englishman (capotain hat, flat
  // falling collar, doublet) in profile, inside the kit's oval frame; the mannequin and its caption are removed.
  function shadowPortrait(st, o) {
    var por = Kit.portrait(st, { name: o.name, role: o.role, x: o.x, y: o.y, w: o.w, seed: o.seed });
    var inner = por.svg.querySelector("g[clip-path]");
    Array.prototype.slice.call(inner.childNodes).forEach(function (n) { var t = (n.tagName || "").toLowerCase(); if (t === "g" || t === "text") inner.removeChild(n); });
    var k = (o.w || 300) / 290, g = S("g", { transform: "scale(" + k + ")" }), ink = "#15120E", edge = "#D8D0BD";
    inner.insertBefore(g, inner.firstChild);
    S("path", { d: "M-64,84 C-104,94 -130,124 -138,200 L152,200 C148,132 130,98 98,84 Z", fill: ink }, g);                     // doublet
    S("path", { d: "M-30,-74 C-40,-60 -42,-48 -44,-38 L-58,-14 C-60,-9 -56,-7 -50,-7 L-48,2 C-52,6 -50,10 -46,12 C-48,18 -46,24 -42,28 C-40,38 -36,46 -30,50 C-24,46 -18,44 -14,42 L-12,70 L42,70 L36,34 C52,18 58,-12 54,-42 C52,-60 46,-72 40,-76 Z", fill: ink }, g); // head, profile left, short beard
    S("path", { d: "M-74,70 C-44,54 62,52 100,66 C108,80 94,96 62,98 C20,102 -42,100 -66,92 C-84,86 -86,76 -74,70 Z", fill: ink, stroke: edge, "stroke-width": 2, "stroke-opacity": 0.55 }, g); // flat falling collar
    S("path", { d: "M-40,-74 C-38,-108 -34,-138 -28,-152 L34,-156 C40,-140 46,-108 50,-76 Z", fill: ink }, g);                      // capotain crown
    S("path", { d: "M-34,-90 C-10,-96 20,-96 47,-92", stroke: edge, "stroke-width": 2, "stroke-opacity": 0.4, fill: "none" }, g);   // hat band
    S("path", { d: "M-94,-70 C-60,-86 62,-90 100,-74 C82,-60 -70,-56 -94,-70 Z", fill: ink }, g);                                  // brim
    return por;
  }

  // ---- a Dutch (VOC) soldier: the kit's dutchman figure with a pike on his shoulder
  function soldier(st, o) {
    var f = Kit.figure(st, "dutchman", { x: o.x, y: o.y, scale: o.scale || 0.3 });
    var p = S("g", null); f.body.insertBefore(p, f.body.firstChild);
    S("path", { d: "M34,100 L34,-176", stroke: "#4E3220", "stroke-width": 7, "stroke-linecap": "round" }, p);
    S("path", { d: "M34,-208 L44,-174 L24,-174 Z", fill: "#8C949A" }, p);
    return f;
  }


  // ---- round 5: the narration was re-recorded as one take. Every scene is still written in v4 chapter time; TMAP
  // ([v4_s, v5_s] at every spoken word, from build_r5/c4/timemap.json) maps it piecewise-linearly onto the v5 voice.
  // warp(tl, G0, LEN) → a v5 timeline whose single tween drives the v4 timeline's playhead through the inverse map.
  var TMAP = [[0.0,0.0],[0.27,0.99],[0.81,1.75],[1.41,2.27],[2.41,3.19],[3.01,3.71],[3.15,3.93],[3.63,4.37],[4.41,5.45],[4.67,5.69],[5.05,5.97],[5.35,6.31],[5.79,6.55],[6.13,6.73],[6.51,7.03],[6.75,7.27],[7.01,7.49],[7.29,7.69],[7.41,7.79],[8.35,8.47],[8.95,9.23],[9.11,9.37],[9.33,9.47],[9.57,9.75],[9.71,9.89],[10.01,10.19],[10.37,10.55],[10.77,10.95],[11.39,11.45],[11.81,11.71],[12.43,12.23],[13.23,13.01],[13.53,13.19],[13.77,13.45],[14.01,13.65],[14.23,13.79],[14.63,13.97],[14.95,14.23],[15.43,15.31],[16.33,15.87],[16.51,16.13],[16.83,16.47],[17.33,17.01],[17.89,17.65],[18.25,17.95],[18.49,18.19],[19.13,18.91],[19.91,19.65],[20.37,19.91],[20.65,20.17],[21.23,21.09],[21.89,21.65],[22.11,21.89],[22.35,22.13],[22.63,22.37],[22.93,22.61],[23.49,22.93],[24.01,23.19],[24.13,23.27],[24.27,23.39],[24.85,24.47],[25.53,25.03],[25.99,25.57],[26.43,26.39],[26.73,26.71],[27.21,27.39],[27.45,27.77],[28.23,28.63],[28.83,29.19],[29.11,29.41],[29.63,29.69],[31.07,31.29],[31.67,31.85],[32.03,32.11],[33.65,33.17],[34.27,33.97],[34.91,34.45],[35.13,34.61],[35.41,34.85],[36.01,35.13],[36.41,35.45],[36.59,35.59],[36.85,35.71],[37.21,35.99],[37.79,36.65],[38.15,37.21],[38.41,37.37],[38.57,37.49],[38.79,38.47],[39.43,38.69],[39.59,38.75],[39.81,38.97],[40.71,39.19],[41.43,39.95],[41.75,40.45],[42.21,40.79],[42.59,41.05],[42.91,41.33],[43.15,41.57],[43.25,41.63],[43.57,41.93],[44.01,42.59],[44.67,43.11],[45.59,43.49],[46.31,44.75],[46.49,44.85],[46.95,45.03],[47.67,45.87],[48.55,46.15],[48.91,46.39],[49.29,46.59],[49.71,46.91],[50.15,47.25],[50.59,47.55],[51.07,47.83],[51.19,47.95],[51.43,48.09],[51.63,48.23],[52.49,48.51],[53.21,49.71],[53.47,49.91],[53.73,50.09],[54.61,51.25],[55.45,51.79],[56.11,52.97],[56.73,53.25],[56.99,53.51],[57.31,54.37],[57.49,54.53],[59.63,54.83],[59.99,56.73],[60.45,57.09],[61.83,57.79],[62.39,58.73],[62.85,59.09],[63.21,59.31],[63.69,59.71],[64.01,59.95],[64.21,60.09],[65.01,60.53],[65.73,61.29],[66.11,62.01],[66.69,62.19],[67.03,62.47],[67.43,62.79],[67.97,63.17],[68.47,63.39],[69.27,63.71],[69.91,64.79],[70.23,65.07],[70.47,65.23],[70.57,65.33],[70.85,65.49],[71.25,65.75],[71.67,65.99],[71.89,66.13],[72.39,66.51],[72.83,66.87],[73.53,67.17],[73.95,67.39],[74.15,67.55],[74.35,67.67],[74.43,67.79],[76.31,69.51],[76.51,69.67],[76.85,69.87],[77.31,70.17],[77.59,70.31],[78.07,70.61],[79.07,71.67],[79.21,71.75],[79.53,71.99],[79.63,72.07],[80.29,72.23],[80.93,73.57],[81.77,74.43],[82.17,74.95],[82.49,75.23],[83.03,75.51],[83.35,75.77],[83.97,76.05],[84.53,77.31],[84.91,77.67],[85.41,78.19],[85.59,78.35],[86.19,78.73],[86.71,79.61],[86.97,79.81],[87.55,80.11],[87.99,80.83],[88.11,80.95],[88.37,81.17],[88.63,81.35],[89.45,82.55],[90.09,83.07],[90.41,83.29],[90.73,83.51],[91.09,83.85],[91.49,84.17],[92.15,84.55],[92.77,85.59],[93.01,85.75],[93.39,86.15],[94.45,87.49],[94.55,87.63],[94.75,87.81],[96.13,88.19],[96.65,89.35],[97.25,90.57],[97.63,91.09],[97.89,91.27],[98.27,91.59],[98.55,91.81],[98.65,91.91],[98.87,92.09],[99.09,92.21],[99.49,92.47],[100.39,93.45],[100.55,93.53],[100.79,93.73],[100.99,93.91],[101.07,94.01],[102.25,94.27],[102.77,94.53],[102.91,95.63],[104.33,97.11],[104.55,97.31],[105.41,97.97],[105.93,98.49],[106.25,98.83],[108.51,100.85],[108.79,101.15],[109.13,101.47],[109.83,102.27],[110.33,102.75],[110.45,102.93],[110.73,103.23],[110.93,103.45],[110.97,103.49],[111.53,103.93],[112.27,104.51],[112.53,104.75],[112.71,104.93],[113.19,105.35],[113.29,105.43],[113.55,105.67],[114.23,106.25],[114.61,106.63],[114.87,106.87],[115.43,107.15],[116.63,108.13],[117.15,108.65],[117.39,108.95],[117.57,109.17],[117.87,109.41],[118.59,110.11],[118.75,110.23],[118.95,110.43],[119.33,110.65],[119.59,111.45],[119.69,111.53],[119.81,111.67],[120.07,111.87],[120.67,112.29],[120.93,112.59],[122.01,113.61],[122.57,114.13],[122.69,114.25],[123.31,114.77],[123.99,115.41],[124.17,115.59],[124.63,116.11],[125.39,116.87],[125.73,117.21],[125.95,117.41],[127.15,118.57],[127.71,119.05],[127.81,119.25],[127.93,119.35],[128.37,119.75],[128.97,120.45],[129.25,120.73],[129.45,120.93],[129.71,121.17],[129.91,121.39],[129.99,121.45],[132.17,123.63],[132.31,123.79],[132.59,124.03],[132.75,124.23],[132.81,124.27],[133.35,124.81],[134.31,125.67],[134.51,125.85],[134.65,125.97],[135.13,126.33],[136.01,127.31],[136.17,127.45],[136.37,127.61],[136.59,127.83],[137.55,131.59],[138.11,132.07],[138.39,132.31],[139.17,132.81],[139.87,133.11],[140.17,133.35],[140.35,133.49],[140.43,133.59],[141.01,134.09],[141.21,134.37],[141.61,134.71],[142.31,135.01],[142.61,135.29],[142.95,135.51],[143.33,135.77],[143.77,136.13],[146.5,137.47]];
  function lerp(t, a, b) {
    if (t <= TMAP[0][a]) return TMAP[0][b];
    for (var i = 1; i < TMAP.length; i++) if (t <= TMAP[i][a]) {
      var p = TMAP[i - 1], q = TMAP[i]; return q[a] === p[a] ? q[b] : p[b] + (q[b] - p[b]) * (t - p[a]) / (q[a] - p[a]);
    }
    return TMAP[TMAP.length - 1][b];
  }
  function v5(t) { return lerp(t, 0, 1); }
  function v4(t) { return lerp(t, 1, 0); }
  function warp(tl, G0, LEN, D5) {
    var S5 = v5(G0); D5 = D5 || (v5(G0 + LEN) - S5);
    var outer = gsap.timeline({ paused: true });
    outer.fromTo(tl, { time: 0 }, { time: LEN, duration: D5, immediateRender: true,
      ease: function (p) { return Math.max(0, Math.min(LEN, v4(S5 + p * D5) - G0)) / LEN; } }, 0);
    return outer;
  }

  window.C4 = { v5: v5, v4: v4, warp: warp, S: S, cut: cut, P: P, ship: ship, dayAt: dayAt, days: days, garrison: garrison, shadowPortrait: shadowPortrait, soldier: soldier };
})();
