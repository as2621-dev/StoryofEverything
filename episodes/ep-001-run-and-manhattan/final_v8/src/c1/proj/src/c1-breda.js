    (function () {
      // 1a, 25.98–37.88: Breda 1667 on a navy world map, the envoys sign, Manhattan lifts off, the line to Run
      const root = document.querySelector('[data-composition-id="c1-breda"]');
      const tl = gsap.timeline({ paused: true });
      const START = 25.98, LEN = 11.9;
      const T = (g) => +(g - START).toFixed(3);
      const st = Kit.stage(root, { theme: "navy", date: "31 July 1667", reasons: false });
      st.fadeIn(tl, 0, 0.4);
      const S = C1.S, C = Kit.C, P = Kit.places;
      const map = Kit.flatMap(st.svg, { projection: "equirect", fitBounds: [[-168, -56], [178, 78]], land: "110m", graticuleStep: 20 });
      const pr = map.project;

      // Breda, then the two envoys over the North Sea, each under his own pennant
      const breda = Kit.pin(map, P.breda, "BREDA", { color: "gold", pos: "b", dy: 4 });
      breda.in(tl, T(27.7));
      const bx = pr(P.breda);
      const FS = 1.0, FEET = 480;
      const eng = Kit.figure(st, "englishman", { pose: "sign", x: bx[0] - 250, y: FEET - 100 * FS, scale: FS, flagOnTop: "england1616" });
      const dut = Kit.figure(st, "dutchman", { pose: "sign", x: bx[0] + 250, y: FEET - 100 * FS, scale: FS, flagOnTop: "dutchRepublic" });
      eng.place(tl, T(28.2), { from: "left", dist: 60, rot: -3, dur: 0.6 });
      dut.place(tl, T(29.2), { from: "right", dist: 60, rot: 3, dur: 0.6 });
      const pE = C1.plate(st, bx[0] - 250, FEET + 18, "ENGLAND", "#B8322A", 210);
      const pD = C1.plate(st, bx[0] + 250, FEET + 18, "THE DUTCH REPUBLIC", "#21468B", 330);
      Kit.enter(tl, pE, T(28.45), "fadeUp"); Kit.enter(tl, pD, T(29.45), "fadeUp");
      const scroll = Kit.cutout(st, "treatyScroll", { x: bx[0], y: FEET - 120, size: 150 });
      Kit.exit(tl, T(29.85), [breda.group, breda.label && breda.label.el], { style: "lift" });
      scroll.art.querySelectorAll("text").forEach((e) => { if (e.textContent === "VOC") e.remove(); }); // Breda was signed by the States General, not the VOC
      scroll.place(tl, T(30.0), { from: "top", dist: 50, rot: -4, dur: 0.55 });
      scroll.wobble(tl, T(30.6), 2.8, { px: 0.6, deg: 0.3 });
      Kit.waveFlags(tl, 0, T(34.2));

      // "...that settled two islands": two gold rings, on the Hudson and on the Banda Sea
      const mhXY = pr(P.manhattan), runXY = pr(P.run);
      const ring = (xy) => S("circle", { cx: xy[0], cy: xy[1], r: 26, fill: "none", stroke: C.gold, "stroke-width": 3, "stroke-dasharray": "7 6" }, map.gPins);
      const r1 = ring(mhXY), r2 = ring(runXY);
      Kit.enter(tl, r1, T(31.5), "pop", { dur: 0.3 }); Kit.enter(tl, r2, T(31.75), "pop", { dur: 0.3 });

      // 33.62: the envoys and the scroll lift off; an amber pin on the mouth of the Hudson; Manhattan lifts off the map
      Kit.exit(tl, T(33.62), [eng, dut, scroll, pE, pD], { style: "lift", stagger: 0.04 });
      Kit.exit(tl, T(33.62), r1, { style: "fade" });
      const mhPin = Kit.pin(map, P.manhattan, null, { color: "gold" });
      mhPin.in(tl, T(33.62));
      const tgt = [mhXY[0] - 190, mhXY[1] + 300];
      const lead = S("path", { d: "M" + mhXY[0] + "," + (mhXY[1] + 12) + " C" + (mhXY[0] - 10) + "," + (mhXY[1] + 90) + " " + (tgt[0] + 40) + "," + (tgt[1] - 170) + " " + (tgt[0] + 20) + "," + (tgt[1] - 120), fill: "none", stroke: C.gold, "stroke-width": 2.5, "stroke-dasharray": "3 6", "stroke-linecap": "round" }, st.top);
      C1.drawLine(tl, lead, T(33.8), 0.35);
      const mh = Kit.cutout(st, "manhattanIsland", { x: mhXY[0], y: mhXY[1], scale: 0.1 });
      tl.fromTo(mh.body, { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(33.85));
      C1.move(tl, mh, T(33.85), 0.75, { x: tgt[0], y: tgt[1], s: 1.05, r: -3 }, "back.out(1.3)");
      C1.move(tl, mh, T(34.6), 0.5, { r: 0 }, "power2.out");
      const mhL = Kit.label(st.top, [tgt[0], tgt[1] + 150], "MANHATTAN", { anchor: "middle", size: 26, haloColor: "sea", color: "gold" });
      mhL.in(tl, T(34.05));

      // 34.52: a dotted line runs to the Banda Sea; the counter climbs to about 15,000 km
      const road = Kit.route(st.svg, map, [P.manhattan, [-45, 33], [-14, 12], [5, -14], [28, -38], [62, -24], [92, -10], [112, -9], P.run], { color: "gold", width: 4, dash: "dotted", greatCircle: false, smooth: true, glow: true });
      road.drawOn(tl, T(34.55), 2.3, "power2.inOut");
      Kit.chip(st, "Route illustrative · distance approximate", {}).in(tl, T(34.7));
      const km = Kit.card(st, { x: 700, y: 780, w: 520, eyebrow: "Manhattan → Run", big: "≈ 0 km", bigSize: 74 });
      km.in(tl, T(34.9), "place");
      Kit.counter(km.parts.big, 0, 15000, { format: (v) => "≈ " + Kit.fmtInt(Math.round(v / 100) * 100) + " km", tl, at: T(35.3), dur: 1.6, ease: "power2.inOut" });

      // 37.0: the camera dives past the Banda group (c1-run crossfades in on top)
      Kit.exit(tl, T(36.85), [km.el, mh, mhL, lead, mhPin], { style: "lift", stagger: 0.03 });
      tl.fromTo(st.svg, { scale: 1, transformOrigin: runXY[0] + "px " + runXY[1] + "px" }, { scale: 14, duration: 0.95, ease: "power3.in", transformOrigin: runXY[0] + "px " + runXY[1] + "px", immediateRender: false }, T(36.92));
      tl.to({}, { duration: 0.01 }, LEN - 0.01);
      window.__timelines["c1-breda"] = tl;
    })();
