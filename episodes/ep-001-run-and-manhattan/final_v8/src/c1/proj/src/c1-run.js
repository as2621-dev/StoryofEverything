    (function () {
      // 1a, 37.3–52.5: the Banda group -> the island of Run -> Run on top of Manhattan over Central Park -> the balance
      const root = document.querySelector('[data-composition-id="c1-run"]');
      const tl = gsap.timeline({ paused: true });
      const START = 37.3, LEN = 15.2;
      const T = (g) => +(g - START).toFixed(3);
      const st = Kit.stage(root, { theme: "navy", date: "31 July 1667", reasons: false });
      st.fadeIn(tl, 0.38, 0.3);
      const S = C1.S, C = Kit.C, PF = (c) => Kit.paperFill(st.svg, c), PIECE = Kit.filter(st.svg, "piece"), LIFT = Kit.filter(st.svg, "lift");

      // ---------- the Banda group; the camera arrives, then finds the speck at the western edge
      const K = 4600, isl = Kit.islands(st.svg, { center: [129.80, -4.53], scale: K, x: 960, y: 560 });
      const RUNLL = [129.69, -4.55], rp = isl.project(RUNLL);
      const camSvg = (s, p) => ({ x: 960 - s * p[0], y: 540 - s * p[1], scale: s, transformOrigin: "0px 0px" });
      tl.fromTo(st.svg, camSvg(0.72, [960, 560]), Object.assign(camSvg(1, [960, 540]), { duration: 0.6, ease: "power2.out", immediateRender: true }), 0.38);
      const Z = 2.2;
      tl.to(st.svg, Object.assign(camSvg(Z, rp), { duration: 1.05, ease: "power3.inOut" }), T(38.0));
      isl.highlight(tl, T(38.6), "run");
      const runL = Kit.label(st.top, [960, 728], "THE ISLAND OF RUN", { anchor: "middle", size: 30, color: "gold", haloColor: "bg" });
      runL.in(tl, T(38.75));

      // ---------- 40.45: the paper Run takes over at the same size, then fills the frame
      const worldG = S("g", null, st.top), cam = C1.cam(worldG);
      const MS = 4.0, MXY = [560, 560];
      const mh = Kit.cutout(worldG, "manhattanIsland", { x: MXY[0], y: MXY[1], scale: MS, water: false });
      // Central Park in the cutout's own units (same projection and 1.3 widening as the kit's Manhattan outline)
      const cl = Math.cos(40.79 * Math.PI / 180), mu = (ll) => [(ll[0] + 73.965) * cl * 1120 * 1.3, -(ll[1] - 40.79) * 1120];
      const park = [[-73.9730, 40.7644], [-73.9819, 40.7681], [-73.9582, 40.8006], [-73.9493, 40.7969]].map(mu);
      const parkC = park.reduce((a, p) => [a[0] + p[0] / 4, a[1] + p[1] / 4], [0, 0]);
      const parkG = S("g", { transform: "translate(" + MXY[0] + "," + MXY[1] + ") scale(" + MS + ")" }, worldG), parkB = S("g", null, parkG);
      const parkFill = S("path", { d: "M" + park.map((p) => p[0].toFixed(2) + "," + p[1].toFixed(2)).join(" L") + "Z", fill: PF("#5E9A6A"), filter: PIECE }, parkB);
      const parkLine = S("path", { d: "M" + park.map((p) => p[0].toFixed(2) + "," + p[1].toFixed(2)).join(" L") + "Z", fill: "none", stroke: "#9AD3A0", "stroke-width": 0.9, "stroke-linejoin": "round" }, parkB);
      const run = Kit.cutout(worldG, "runIsland", { x: 960, y: 540, scale: 1, water: false });
      const s0 = K * Z / 6200;                           // Run's size in the zoomed map
      const rk = { x: 960, y: 540, sx: s0, sy: s0, r: 0, h: 0 };
      const wr = () => { const k = 1 + 0.07 * rk.h; run.el.setAttribute("transform", "translate(" + rk.x.toFixed(2) + "," + (rk.y - 34 * rk.h).toFixed(2) + ") scale(" + (rk.sx * k).toFixed(4) + "," + (rk.sy * k).toFixed(4) + ") rotate(" + rk.r.toFixed(2) + ")"); };
      wr();
      let rkS = Object.assign({}, rk);
      const runTo = (t, dur, to, ease) => { const from = Object.assign({}, rkS), tg = Object.assign({}, rkS, to); rkS = tg; tl.fromTo(rk, from, Object.assign({}, tg, { duration: dur, ease: ease || "power3.inOut", immediateRender: false, onUpdate: wr }), t); };
      tl.fromTo(run.body, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "none", immediateRender: true }, T(40.42));
      tl.to(st.svg, { opacity: 0, duration: 0.45, ease: "power1.inOut" }, T(40.5));
      Kit.exit(tl, T(40.45), runL, { style: "fade" });
      const BIG = 5.6, RC = [960, 560];
      runTo(T(40.5), 0.45, { x: RC[0], y: RC[1], sx: BIG, sy: BIG });
      // the scale bar: 3 km long, 1 km wide (dimension lines along Run's axis)
      const ppk = BIG * 6200 / 111.2, ua = 58 * Math.PI / 180, u = [Math.cos(ua), -Math.sin(ua)], n = [-u[1], u[0]];
      const at = (a, b) => [RC[0] + u[0] * a + n[0] * b, RC[1] + u[1] * a + n[1] * b];
      const dims = S("g", null, st.top), ink = C.ivory;
      const seg = (p, q) => "M" + p[0].toFixed(1) + "," + p[1].toFixed(1) + " L" + q[0].toFixed(1) + "," + q[1].toFixed(1);
      function dimLine(a, b, lab, lxy) {
        const g = S("g", null, dims);
        const line = S("path", { d: seg(a, b), stroke: ink, "stroke-width": 3, fill: "none", "stroke-linecap": "round" }, g);
        const v = [b[0] - a[0], b[1] - a[1]], L = Math.hypot(v[0], v[1]), w = [-v[1] / L * 14, v[0] / L * 14];
        const tk = S("path", { d: seg([a[0] - w[0], a[1] - w[1]], [a[0] + w[0], a[1] + w[1]]) + " " + seg([b[0] - w[0], b[1] - w[1]], [b[0] + w[0], b[1] + w[1]]), stroke: ink, "stroke-width": 3 }, g);
        const label = Kit.label(g, lxy, lab, { anchor: "middle", size: 28, haloColor: "bg", color: "ink" });
        return { line, tk, label };
      }
      const L3 = dimLine(at(-1.5 * ppk, 230), at(1.5 * ppk, 230), "3 KM", at(0.1 * ppk, 290));
      const L1 = dimLine(at(-0.95 * ppk, -0.5 * ppk), at(-0.95 * ppk, 0.5 * ppk), "1 KM", at(-0.95 * ppk - 70, -0.5 * ppk - 40));
      C1.drawLine(tl, L3.line, T(40.62), 0.4); Kit.enter(tl, L3.tk, T(40.62), "fade"); L3.label.in(tl, T(40.8));
      C1.drawLine(tl, L1.line, T(40.8), 0.3); Kit.enter(tl, L1.tk, T(40.8), "fade"); L1.label.in(tl, T(40.95));
      const chip1 = Kit.chip(st, "Schematic · both islands drawn to one scale", {});
      chip1.in(tl, T(41.0));

      // ---------- 41.4: Manhattan slides in; Run lifts, travels on top of Manhattan, settles over Central Park
      Kit.exit(tl, T(41.75), dims, { style: "fade" });
      mh.place(tl, T(41.6), { from: "left", dist: 120, rot: -3, dur: 0.7 });
      const mhL = Kit.label(st.top, [MXY[0] - 120, 300], "MANHATTAN", { anchor: "end", size: 26, haloColor: "bg", color: "ink" });
      mhL.in(tl, T(41.95));
      const pS = [MXY[0] + MS * parkC[0], MXY[1] + MS * parkC[1]];
      const fsx = MS * 1120 * 1.3 / 111.32 / (6200 / 111.2), fsy = MS * 1120 / 111.2 / (6200 / 111.2); // km scale of the widened Manhattan
      runTo(T(41.75), 0.55, { x: 1420, y: 560, sx: 2.6, sy: 2.6, h: 0.6 }, "power2.inOut");
      runTo(T(42.3), 0.7, { x: pS[0], y: pS[1], sx: fsx, sy: fsy, r: -3, h: 1 }, "power2.inOut");
      runTo(T(43.0), 0.35, { h: 0 }, "back.out(2)");
      C1.drawLine(tl, parkLine, T(42.3), 0.6);
      tl.fromTo(parkFill, { opacity: 0 }, { opacity: 0.92, duration: 0.4, ease: "power1.out", immediateRender: true }, T(42.45));
      const parkL = Kit.label(st.top, [0, 0], "CENTRAL PARK", { anchor: "start", size: 22, haloColor: "bg", color: "#9AD3A0" });
      parkL.el.setAttribute("x", (960 + 92).toFixed(0)); parkL.el.setAttribute("y", "560");
      // the camera pushes in on the pair
      cam.to(tl, T(43.2), 0.9, { s: 2.2, cx: pS[0] + 40, cy: pS[1] + 10 }, "power3.inOut");
      parkL.in(tl, T(43.75));
      const card = Kit.card(st, { x: 1220, y: 660, w: 560, eyebrow: "Run · 3 km × 1 km", big: "About the size of *Central Park*", bigSize: 58 });
      card.in(tl, T(43.35), "place");

      // ---------- 45.0: Run slides back to the Banda Sea, Manhattan to the Hudson; a balance between them
      Kit.exit(tl, T(44.95), [card.el, parkL, parkB, mhL], { style: "lift", stagger: 0.03 });
      Kit.exit(tl, T(44.95), chip1.el, { style: "fade" });
      cam.to(tl, T(45.0), 0.85, { s: 1, cx: 960, cy: 540 }, "power3.inOut");
      C1.move(tl, mh, T(45.0), 0.85, { x: 380, y: 590, s: 2.2 }, "power3.inOut");
      runTo(T(45.0), 0.85, { x: 1540, y: 600, sx: 2.5, sy: 2.5, r: 0, h: 0 }, "power3.inOut");
      const hud = Kit.label(st.top, [380, 880], "Hudson", { font: "ocean", size: 30, anchor: "middle", color: "ink", haloColor: "bg" });
      const bsea = Kit.label(st.top, [1540, 880], "Banda Sea", { font: "ocean", size: 30, anchor: "middle", color: "ink", haloColor: "bg" });
      hud.in(tl, T(45.75), "fade"); bsea.in(tl, T(45.85), "fade");
      const chip2 = Kit.chip(st, "Not to scale", {}); chip2.in(tl, T(45.6));
      // the paper balance (beam tilts; the pans hang straight)
      const PV = [960, 470], ARM = 190, DROP = 150;
      const bal = S("g", null, st.top), balB = S("g", null, bal), balA = S("g", { filter: LIFT }, balB);
      S("path", { d: "M890,820 L1030,820 L1006,790 L914,790Z", fill: PF("#6E4A2C"), filter: PIECE }, balA);
      S("path", { d: "M954,792 L966,792 L964," + (PV[1] + 6) + " L956," + (PV[1] + 6) + "Z", fill: PF("#C9962E"), filter: PIECE }, balA);
      const beam = S("g", null, balA);
      S("path", { d: "M" + (PV[0] - ARM) + "," + (PV[1] - 3) + " L" + (PV[0] + ARM) + "," + (PV[1] - 3) + " L" + (PV[0] + ARM) + "," + (PV[1] + 5) + " L" + (PV[0] - ARM) + "," + (PV[1] + 5) + "Z", fill: PF("#C9962E"), filter: PIECE }, beam);
      S("circle", { cx: PV[0], cy: PV[1], r: 11, fill: PF("#E2AF51"), filter: PIECE }, balA);
      function pan(side) {
        const g = S("g", null, balA);
        S("path", { d: "M0,0 L-64," + DROP + " M0,0 L64," + DROP, stroke: "#B9B2A2", "stroke-width": 2, fill: "none" }, g);
        S("path", { d: "M-80," + DROP + " C-70," + (DROP + 34) + " 70," + (DROP + 34) + " 80," + DROP + "Z", fill: PF("#E2AF51"), filter: PIECE }, g);
        const icon = side < 0 ? Kit.cutout(g, "manhattanIsland", { x: 0, y: DROP - 34, scale: 0.3, water: false, paper: false })
                              : Kit.cutout(g, "runIsland", { x: 0, y: DROP - 6, scale: 0.55, water: false, paper: false });
        return g;
      }
      const panL = pan(-1), panR = pan(1), tilt = { a: 0 };
      const wb = () => {
        const a = tilt.a * Math.PI / 180;
        beam.setAttribute("transform", "rotate(" + tilt.a.toFixed(2) + " " + PV[0] + " " + PV[1] + ")");
        panL.setAttribute("transform", "translate(" + (PV[0] - ARM * Math.cos(a)).toFixed(1) + "," + (PV[1] - ARM * Math.sin(a)).toFixed(1) + ")");
        panR.setAttribute("transform", "translate(" + (PV[0] + ARM * Math.cos(a)).toFixed(1) + "," + (PV[1] + ARM * Math.sin(a)).toFixed(1) + ")");
      };
      wb();
      Kit.place(tl, { el: bal, body: balB, x: 960, y: 600, scale: 1 }, T(45.9), { from: "bottom", dist: 60, rot: 0, dur: 0.6 });
      tl.fromTo(tilt, { a: 0 }, { a: -4, duration: 0.5, ease: "sine.inOut", immediateRender: false, onUpdate: wb }, T(46.8));
      tl.fromTo(tilt, { a: -4 }, { a: 13, duration: 1.0, ease: "back.out(1.6)", immediateRender: false, onUpdate: wb }, T(47.4));
      // "They chose Run": one amber pin lands on Run
      const pin = Kit.pin(st.top, [1540, 585], "RUN", { color: "gold", r: 16, pos: "r", dx: 10, label: { haloColor: "bg", color: "gold", size: 28 } });
      pin.in(tl, T(49.3));
      const pulse = S("circle", { cx: 1540, cy: 585, r: 16, fill: "none", stroke: C.gold, "stroke-width": 3, opacity: 0 }, st.top);
      tl.fromTo(pulse, { attr: { r: 16 }, opacity: 0.9 }, { attr: { r: 70 }, opacity: 0, duration: 0.9, ease: "power2.out", immediateRender: false }, T(49.4));
      tl.to({}, { duration: 0.01 }, LEN - 0.01);
      window.__timelines["c1-run"] = tl;
    })();
