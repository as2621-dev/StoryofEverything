/* Story of Everything ep-004 "The Cable": the five reason-bar icons (owned by c1; c2–c6 copy this file).
 *
 * window.CABLE_ICONS.<name>() returns kit "pieces" (the format Kit.reasonBar accepts for a function icon),
 * drawn in the reason tile's box (viewBox -56..56). Names: bolt, leaf, twoShips, bigShip, glass.
 *
 *   const st = Kit.stage(root, { channel: "STORY OF EVERYTHING", date: "1858", reasons: CABLE_ICONS.reasons, active: 0 });
 *
 * Big copies of the same icons: CABLE_ICONS.draw(svgParent, "bolt", { x, y, scale }) returns { el, body }, drawn with
 * the kit paper fill and piece filter (svgParent must live inside a Kit.stage scene, e.g. st.top).
 * CABLE_ICONS.colors holds the shared episode palette (copper, gum, hemp, armour, glass, teal light).
 *
 * Load after kit.js: <script src="assets/c1/icons.js"></script>
 */
(function () {
  var COL = {
    copper: "#C8743A", copperDark: "#8E4A22", copperLight: "#E39A5C",
    gum: "#A8742E", gumDark: "#6E4A20", gumSheen: "#D9A95A",
    hemp: "#5A3E26", armour: "#8B9196", armourDark: "#5E656B",
    hull: "#7D858A", hullDark: "#4F575C", bigHull: "#2C3136", funnel: "#4A5258", funnelBand: "#C03F27",
    glass: "#E4EEEC", glassEdge: "#B9CCCA", teal: "#2E8C80", tealLight: "#6FD8C8", tealDeep: "#376B67",
    cream: "#F4F0E6", ink: "#242018", sea: "#9AB3BE"
  };

  var ICONS = {
    // copper-orange zigzag bolt
    bolt: function () {
      return [
        { d: "M10,-48 L-26,4 L-4,4 L-14,48 L28,-10 L4,-10 L18,-48 Z", fill: COL.copper },
        { d: "M10,-48 L18,-48 L4,-10 L-2,-10 Z", fill: COL.copperLight, flat: true },
        { d: "M-4,4 L-14,48 L-8,40 L2,4 Z", fill: COL.copperDark, flat: true }
      ];
    },
    // amber-brown leaf with one drop of sap
    leaf: function () {
      return [
        { d: "M-40,40 C-46,0 -20,-36 34,-44 C40,4 12,36 -40,40 Z", fill: COL.gum },
        { d: "M-38,38 C-18,14 4,-10 30,-40", stroke: COL.gumDark, sw: 3, flat: true },
        { d: "M-20,16 L-8,-4 M-10,4 L10,2 M-2,-8 L4,-24 M8,-16 L22,-18", stroke: COL.gumDark, sw: 2, flat: true },
        { d: "M-34,10 C-30,-10 -14,-26 8,-34", stroke: COL.gumSheen, sw: 2.5, flat: true, opacity: 0.8 },
        { d: "M30,22 C30,22 22,32 22,38 C22,43 26,46 30,46 C34,46 38,43 38,38 C38,32 30,22 30,22 Z", fill: COL.gumSheen },
        { circle: [27.5, 37, 2.2], fill: COL.cream, solid: true, flat: true }
      ];
    },
    // two small grey hulls bow to bow with a cable line between
    twoShips: function () {
      return [
        { d: "M-50,22 Q-46,10 -38,8 L-4,6 Q-2,16 -12,26 L-44,28 Z", fill: COL.hull },
        { d: "M50,22 Q46,10 38,8 L4,6 Q2,16 12,26 L44,28 Z", fill: COL.hull },
        { d: "M-34,6 L-34,-22 M-22,6 L-22,-14", stroke: COL.hullDark, sw: 3, flat: true },
        { d: "M34,6 L34,-22 M22,6 L22,-14", stroke: COL.hullDark, sw: 3, flat: true },
        { d: "M-48,22 L-12,22 M48,22 L12,22", stroke: COL.hullDark, sw: 2, flat: true },
        { d: "M-4,14 Q0,34 4,14", stroke: COL.copper, sw: 3, flat: true },
        { d: "M-54,40 Q-36,34 -18,40 T18,40 T54,40", stroke: COL.sea, sw: 3, flat: true }
      ];
    },
    // long dark hull with five small funnels (the Great Eastern)
    bigShip: function () {
      return [
        { d: "M-54,10 L54,10 Q52,24 40,30 L-44,30 Q-52,24 -54,10 Z", fill: COL.bigHull },
        { d: "M-48,10 L48,10 L46,4 L-46,4 Z", fill: COL.cream },
        { d: "M-30,4 L-30,-18 L-24,-18 L-24,4 Z M-16,4 L-16,-20 L-10,-20 L-10,4 Z M-2,4 L-2,-20 L4,-20 L4,4 Z M12,4 L12,-20 L18,-20 L18,4 Z M26,4 L26,-18 L32,-18 L32,4 Z", fill: COL.funnel },
        { d: "M-30,-14 H-24 M-16,-16 H-10 M-2,-16 H4 M12,-16 H18 M26,-14 H32", stroke: COL.funnelBand, sw: 2.5, flat: true },
        { d: "M-50,22 L48,22", stroke: COL.armourDark, sw: 1.5, flat: true },
        { d: "M-54,40 Q-36,34 -18,40 T18,40 T54,40", stroke: COL.sea, sw: 3, flat: true }
      ];
    },
    // a thin pale glass thread with a teal spark on it
    glass: function () {
      return [
        { d: "M-50,22 C-20,10 10,-6 50,-22", stroke: COL.glassEdge, sw: 9, flat: true },
        { d: "M-50,22 C-20,10 10,-6 50,-22", stroke: COL.glass, sw: 5, flat: true },
        { d: "M-30,14 L-18,9 M-4,3 L8,-2", stroke: COL.tealLight, sw: 4, flat: true },
        { d: "M22,-16 L26,-6 L36,-8 L28,-1 L32,9 L22,2 L12,8 L16,-2 L8,-8 L18,-6 Z", fill: COL.tealLight, solid: true },
        { circle: [22, -3, 3], fill: COL.cream, solid: true, flat: true }
      ];
    }
  };

  var NS = "http://www.w3.org/2000/svg";
  function S(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function drawPieces(svg, parent, pieces) {
    var piece = Kit.filter(svg, "piece");
    pieces.forEach(function (p) {
      var a = { filter: p.flat ? null : piece, transform: p.transform, opacity: p.opacity };
      a.fill = p.fill ? (p.solid ? p.fill : Kit.paperFill(svg, p.fill)) : "none";
      if (p.stroke) { a.stroke = p.stroke; a["stroke-width"] = p.sw || 3; a["stroke-linecap"] = "round"; a["stroke-linejoin"] = "round"; }
      if (p.circle) S("circle", Object.assign(a, { cx: p.circle[0], cy: p.circle[1], r: p.circle[2] }), parent);
      else if (p.ellipse) S("ellipse", Object.assign(a, { cx: p.ellipse[0], cy: p.ellipse[1], rx: p.ellipse[2], ry: p.ellipse[3] }), parent);
      else S("path", Object.assign(a, { d: p.d, "fill-rule": p.evenodd ? "evenodd" : null }), parent);
    });
  }

  window.CABLE_ICONS = {
    bolt: ICONS.bolt, leaf: ICONS.leaf, twoShips: ICONS.twoShips, bigShip: ICONS.bigShip, glass: ICONS.glass,
    colors: COL,
    reasons: [
      { icon: ICONS.bolt, label: "The fault" }, { icon: ICONS.leaf, label: "The gum" },
      { icon: ICONS.twoShips, label: "The ocean" }, { icon: ICONS.bigShip, label: "The ship" },
      { icon: ICONS.glass, label: "The floor" }
    ],
    draw: function (parent, name, opts) {
      opts = opts || {};
      var svg = parent.ownerSVGElement || parent;
      var outer = S("g", { transform: "translate(" + (opts.x || 0) + "," + (opts.y || 0) + ")" }, parent);
      var body = S("g", { transform: "scale(" + (opts.scale || 1) + ")", filter: Kit.filter(svg, "lift") }, outer);
      drawPieces(svg, body, ICONS[name]());
      return { el: outer, body: body };
    }
  };
})();
