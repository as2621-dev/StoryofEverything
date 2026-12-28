  // v13 (owner note 6b-1): Norway's law book. Closed, its gilt title sits inside the frame. open() turns the cover over: Norway's flag on
  // the left page, the date and the law's paragraphs on the right, so nothing is shown twice; stamp() passes the law.
  // x, y = the middle of the book, closed and open. Inside, x 0 is the spine: the right page runs to +W, the opened cover to -W.
  function lawBook(st, o) {
    var W = 460, H = 600, blue = "#24506C", rule = "#B7AC95", ob = cut(st, { x: o.x, y: o.y }, []);
    var all = S("g", null, ob.art), defs = S("defs", null, all), right = S("g", null, all), left = S("g", null, all), front = S("g", null, all);
    function half(g, s) {                                                             // board, page block and the soft shade at the spine
      function r(w, y, h) { return [s > 0 ? 0 : -w, y, w, h, 5]; }
      var id = "c6-lawbook-" + (s > 0 ? "r" : "l"), lg = S("linearGradient", { id: id, x1: s > 0 ? 0 : 1, x2: s > 0 ? 1 : 0, y1: 0, y2: 0 }, defs);
      S("stop", { offset: 0, "stop-color": "#3A2E1A", "stop-opacity": 0.26 }, lg); S("stop", { offset: 1, "stop-color": "#3A2E1A", "stop-opacity": 0 }, lg);
      WG.draw(g, [{ rect: r(W, -H / 2, H), fill: blue }, { rect: r(W - 9, -286, 578), fill: P.chalkDeep }, { rect: r(W - 14, -288, 576), fill: P.chalkShade },
        { rect: r(W - 19, -290, 574), fill: P.ivory }]);
      S("rect", { x: s > 0 ? 0 : -80, y: -289, width: 80, height: 572, fill: "url(#" + id + ")" }, g);
    }
    function shade(g, x, y, w, h) { return S("rect", { x: x, y: y, width: w, height: h, rx: 8, fill: "#1A1408", opacity: 0 }, g); }

    // right page: the law itself
    WG.draw(right, [{ rect: [-14, -H / 2, 28, H, 4], fill: "#1B3D55" }]);
    half(right, 1);
    WG.draw(right, [
      { d: "M70,285 L94,285 L94,352 L82,339 L70,352Z", fill: P.red },                 // ribbon
      { text: "22 JUNE 1990", x: 229, y: -222, size: 37, font: "mono", weight: 700, fill: P.ink, tracking: "0.05em" },
      { d: "M58,-192 L398,-192", stroke: P.goldDeep, sw: 4, flat: true },
      { text: "§ 1", x: 58, y: -124, size: 44, anchor: "start", fill: P.ink },
      { d: "M138,-150 L396,-150 M138,-126 L396,-126 M138,-102 L318,-102", stroke: rule, sw: 7, flat: true },
      { text: "§ 2", x: 58, y: -20, size: 44, anchor: "start", fill: P.ink },
      { d: "M138,-46 L396,-46 M138,-22 L396,-22 M138,2 L288,2", stroke: rule, sw: 7, flat: true }
    ]);
    var ink = S("g", { opacity: 0 }, S("g", { transform: "translate(229,140) rotate(-7)" }, right)), rough = Kit.filter(right, "rough");
    S("rect", { x: -146, y: -54, width: 292, height: 108, rx: 10, fill: "none", stroke: P.red, "stroke-width": 7, filter: rough }, ink);
    S("text", { x: 2, y: 22, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-size": 62, "font-weight": 700, "letter-spacing": "0.06em", fill: P.red, filter: rough }, ink).textContent = "PASSED";
    var shR = shade(right, 0, -290, W - 19, 574);

    // left page: whose law it is (the flag is 22 x 16 parts)
    half(left, -1);
    var u = 15, fx = -225 - 11 * u, fy = -36 - 8 * u, white = "#F4F1E8", navy = "#2A4478";
    function bar(x, y, w, h, c) { return { rect: [fx + x * u, fy + y * u, w * u, h * u], fill: c }; }
    WG.draw(left, [{ group: [bar(0, 0, 22, 16, "#C8312B"), bar(6, 0, 4, 16, white), bar(0, 6, 22, 4, white), bar(7, 0, 2, 16, navy), bar(0, 7, 22, 2, navy)] },
      { text: "NORWAY", x: -222, y: 152, size: 38, font: "mono", weight: 700, fill: P.ink, tracking: "0.16em" }]);
    var shL = shade(left, -W, -H / 2, W, H);

    // front cover, a little up and left of the pages so their edges show
    WG.draw(front, [
      { rect: [-14, -318, W, H, 10], fill: blue }, { rect: [-14, -318, 50, H, 8], fill: "#1B3D55", flat: true },
      { rect: [54, -292, 376, 548, 6], stroke: P.gold, sw: 4, flat: true },
      { d: "M0,-40 C10,-22 28,-4 28,14 C28,30 15,40 0,40 C-15,40 -28,30 -28,14 C-28,-4 -10,-22 0,-40Z", fill: P.gold, transform: "translate(242,-160) scale(1.4)", flat: true },
      { d: "M-14,8 C-14,20 -8,28 2,30", stroke: P.goldCore, sw: 4, transform: "translate(242,-160) scale(1.4)", flat: true },
      { text: "PETROLEUM", x: 243, y: -24, size: 45, fill: P.goldCore, tracking: "0.04em" },
      { text: "FUND ACT", x: 243, y: 32, size: 45, fill: P.goldCore, tracking: "0.04em" },
      { d: "M182,72 L302,72", stroke: P.gold, sw: 3, flat: true },
      { text: "1990", x: 242, y: 170, size: 88, font: "mono", weight: 700, fill: P.goldCore }
    ]);
    var shF = shade(front, -14, -318, W, H);

    function turn(v) {                                                                // 0 closed, 1 open; the book stays in the middle
      var c = Math.cos(v * Math.PI), s = Math.sin(v * Math.PI), sy = 1 + 0.04 * s;
      all.setAttribute("transform", "translate(" + (-W / 2 * (1 - v)) + ",0)");
      front.style.display = c > 0 ? "" : "none"; front.setAttribute("transform", "scale(" + c + "," + sy + ")");
      left.style.display = c > 0 ? "none" : ""; left.setAttribute("transform", "scale(" + -c + "," + sy + ")");
      shF.setAttribute("opacity", 0.3 * s); shL.setAttribute("opacity", 0.3 * s); shR.setAttribute("opacity", 0.35 * (1 - v));
    }
    turn(0);
    ob.open = function (tl, t, dur) {
      var px = { v: 0 };
      tl.fromTo(px, { v: 0 }, { v: 1, duration: dur, ease: "power2.inOut", immediateRender: false, onUpdate: function () { turn(px.v); } }, t); return ob;
    };
    ob.stamp = function (tl, t) {
      tl.fromTo(ink, { opacity: 0, scale: 1.3, svgOrigin: "0 0" }, { opacity: 1, scale: 0.97, svgOrigin: "0 0", duration: 0.14, ease: "power3.in", immediateRender: false }, t);
      tl.to(ink, { scale: 1, svgOrigin: "0 0", duration: 0.14, ease: "power2.out" }, t + 0.14); return ob;
    };
    return ob;
  }

