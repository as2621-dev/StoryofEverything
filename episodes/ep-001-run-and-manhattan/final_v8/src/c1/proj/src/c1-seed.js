    (function () {
      // 1a, 0.00–26.5: kitchen table -> the seed at night over eastern Indonesia -> 15 islanders, one remains -> Grenada's flag
      const root = document.querySelector('[data-composition-id="c1-seed"]');
      const tl = gsap.timeline({ paused: true });
      const START = 0, LEN = 26.5;
      const T = (g) => +(g - START).toFixed(3);
      const st = Kit.stage(root, { theme: "cream", date: "Today", reasons: false });
      const S = C1.S, C = Kit.C, PF = (c) => Kit.paperFill(st.svg, c), PIECE = Kit.filter(st.svg, "piece"), LIFT = Kit.filter(st.svg, "lift");

      // ---------- map of eastern Indonesia (behind everything, revealed at 6.9)
      const map = Kit.flatMap(st.svg, { projection: "equirect", fitBounds: [[115.5, -14.5], [144.3, 5.5]], land: "50m", graticuleStep: 5 });
      const BXY = map.project(Kit.places.banda);
      tl.set(map.g, { opacity: 0 }, 0);
      tl.fromTo(st.svg, { x: 150 }, { x: 0, duration: 1.3, ease: "power3.out", immediateRender: false }, T(6.85));
      tl.fromTo(map.g, { opacity: 0 }, { opacity: 1, duration: 0.9, ease: "power2.out", immediateRender: false }, T(6.85));
      const lSea = Kit.label(map, map.project([127.6, -6.6]), "Banda Sea", { font: "ocean", size: 30, anchor: "middle" });
      const lInd = Kit.label(map, map.project([119.6, -10.3]), "INDONESIA", { size: 24, anchor: "middle" });
      lSea.in(tl, T(10.4), "fade"); lInd.in(tl, T(11.7));

      // ---------- the kitchen table (warm wood, cloth, a mug of eggnog)
      const kitchen = S("g", null, st.top);
      const table = S("g", { filter: PIECE }, kitchen);
      S("path", { d: "M-40,700 C400,690 1500,690 1960,700 L1960,1120 L-40,1120Z", fill: PF("#B07A48") }, table);
      ["M-40,800 C500,794 1400,796 1960,802", "M-40,925 C600,918 1300,922 1960,930", "M-40,1045 C500,1040 1400,1042 1960,1050"].forEach((d) =>
        S("path", { d, fill: "none", stroke: "#8E5E34", "stroke-width": 3, opacity: 0.55 }, table));
      S("path", { d: "M-40,700 C400,690 1500,690 1960,700", fill: "none", stroke: "#D1A273", "stroke-width": 5, opacity: 0.8 }, table);
      // a folded red-and-cream tea towel at the left
      const towelO = S("g", { transform: "translate(250,820) rotate(-7)" }, kitchen), towel = S("g", { filter: PIECE }, towelO);
      S("rect", { x: -190, y: -70, width: 380, height: 150, rx: 6, fill: PF("#EFE4CC") }, towel);
      for (let i = 0; i < 6; i++) S("rect", { x: -190 + i * 66, y: -70, width: 26, height: 150, fill: "#B5442F", opacity: 0.78 }, towel);
      for (let j = 0; j < 3; j++) S("rect", { x: -190, y: -60 + j * 52, width: 380, height: 18, fill: "#B5442F", opacity: 0.5 }, towel);
      // the mug
      const MX = 900, MY = 520;
      const mug = S("g", { transform: "translate(" + MX + "," + MY + ")" }, kitchen), mugB = S("g", null, mug), mugA = S("g", { filter: LIFT }, mugB);
      const mugSh = S("ellipse", { cx: 0, cy: 232, rx: 210, ry: 26, fill: "#3B2A1A", opacity: 0.22 }, mug);
      S("path", { d: "M150,-60 C262,-78 270,118 142,118", fill: "none", stroke: "#A2402B", "stroke-width": 38, "stroke-linecap": "round", filter: PIECE }, mugA);
      S("path", { d: "M-158,-96 L158,-96 L146,196 C144,222 124,234 96,234 L-96,234 C-124,234 -144,222 -146,196Z", fill: PF("#BE5238"), filter: PIECE }, mugA);
      S("path", { d: "M-154,4 L154,4 L151,56 L-151,56Z", fill: PF("#EFE4CC"), filter: PIECE }, mugA);
      [-110, -55, 0, 55, 110].forEach((x) => S("circle", { cx: x, cy: 30, r: 9, fill: "#BE5238" }, mugA));
      S("ellipse", { cx: 0, cy: -96, rx: 158, ry: 36, fill: PF("#9E3E29"), filter: PIECE }, mugA);
      S("ellipse", { cx: 0, cy: -92, rx: 142, ry: 28, fill: PF("#F4E4B4"), filter: PIECE }, mugA);
      S("path", { d: "M-80,-94 C-40,-110 20,-74 70,-96 C90,-104 104,-98 112,-92", fill: "none", stroke: "#FFF6DC", "stroke-width": 6, "stroke-linecap": "round" }, mugA);
      S("path", { d: "M-100,-84 C-60,-76 -30,-86 0,-80", fill: "none", stroke: "#E9D094", "stroke-width": 4, "stroke-linecap": "round" }, mugA);
      // the grater, leaning in from the right
      const GX = 1430, GY = 470;
      const grater = S("g", { transform: "translate(" + GX + "," + GY + ") rotate(16)" }, kitchen), grB = S("g", null, grater), grA = S("g", { filter: LIFT }, grB);
      S("path", { d: "M-58,-150 L58,-150 L70,180 L-70,180Z", fill: PF("#C9C5BA"), filter: PIECE }, grA);
      for (let r = 0; r < 10; r++) for (let c = 0; c < 5; c++) {
        const x = -44 + c * 22 + (r % 2 ? 11 : 0), y = -120 + r * 28; if (x > 50) continue;
        S("path", { d: "M" + (x - 6) + "," + (y + 3) + " C" + (x - 4) + "," + (y - 6) + " " + (x + 4) + "," + (y - 6) + " " + (x + 6) + "," + (y + 3) + "Z", fill: "#7F7B71" }, grA);
      }
      S("path", { d: "M-34,-150 C-34,-220 34,-220 34,-150", fill: "none", stroke: "#6E4A2C", "stroke-width": 16, "stroke-linecap": "round", filter: PIECE }, grA);
      Kit.place(tl, { el: grater, body: grB, x: GX, y: GY, scale: 1 }, T(0.15), { from: "right", dist: 70, rot: 4, dur: 0.6 });
      // the seed (it stays when the kitchen goes)
      const seed = Kit.cutout(st, "nutmegSeed", { x: 1288, y: 330, size: 150, rotate: -12 });
      seed.place(tl, T(0.35), { from: "right", dist: 60, rot: -4, dur: 0.6 });
      // a pinch: the seed rubs down the grater three times
      for (let k = 0; k < 3; k++) {
        C1.move(tl, seed, T(0.95 + k * 0.42), 0.21, { x: 1310, y: 430, r: -8 }, "power1.in");
        C1.move(tl, seed, T(1.16 + k * 0.42), 0.21, { x: 1288, y: 330, r: -12 }, "power1.out");
      }
      // three paper flakes drift onto the foam
      const fl = [[-50, -96, 1.25], [12, -100, 1.55], [58, -90, 1.85]].map(([dx, dy, t0], i) => {
        const g = S("g", { transform: "translate(1330,520)" }, kitchen);
        const p = S("path", { d: "M-9,-5 L6,-8 L10,3 L-2,8 L-10,3Z", fill: PF(i === 1 ? "#8A5A2E" : "#6E4424"), filter: PIECE }, g);
        const o = { x: 1330, y: 520, r: 0 };
        const tgt = { x: MX + dx, y: MY + dy, r: 140 + i * 50 };
        tl.fromTo(o, { x: 1330, y: 520, r: 0 }, { x: tgt.x, y: tgt.y, r: tgt.r, duration: 1.3, ease: "sine.inOut", immediateRender: false,
          onUpdate: () => g.setAttribute("transform", "translate(" + o.x.toFixed(1) + "," + (o.y + Math.sin((o.x - 1330) / 60) * 14).toFixed(1) + ") rotate(" + o.r.toFixed(1) + ")") }, T(t0));
        tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: true }, T(t0));
        return g;
      });
      const nm = Kit.label(st.top, [1290, 250], "NUTMEG", { anchor: "middle", size: 26, haloColor: "bg", color: "ink" });
      nm.in(tl, T(4.7));

      // ---------- 6.58: the kitchen lifts off, night falls, the seed grows over the map
      Kit.exit(tl, T(6.58), [grB, mugB, mugSh, towel, nm.el], { style: "lift", stagger: 0.03 });
      Kit.exit(tl, T(6.58), fl, { style: "fade" });
      Kit.exit(tl, T(6.62), table, { style: "fade", dur: 0.5 });
      C1.move(tl, seed, T(6.62), 1.4, { x: BXY[0], y: BXY[1], s: 2.6, r: -6 }, "power3.inOut");
      seed.wobble(tl, T(8.1), 7.5, { px: 0.5, deg: 0.25 });
      Kit.setDate(tl, T(6.58), "1621");

      // ---------- 15.77: the seed shrinks to a pin on the Banda Islands; 15 islanders on the shore
      C1.move(tl, seed, T(15.72), 0.6, { s: 0.16, r: 0 }, "power3.in");
      tl.to(seed.body, { opacity: 0, duration: 0.15 }, T(16.25));
      const bpin = Kit.pin(map, Kit.places.banda, "BANDA ISLANDS", { color: "red", pos: "r", dx: 6 });
      bpin.in(tl, T(16.2));
      const shore = S("g", { filter: PIECE }, st.top), shoreB = S("g", null, shore);
      S("path", { d: "M-40,880 C300,858 620,890 960,872 C1300,856 1600,884 1960,866 L1960,1120 L-40,1120Z", fill: PF("#CDB78A") }, shoreB);
      S("path", { d: "M-40,880 C300,858 620,890 960,872 C1300,856 1600,884 1960,866", fill: "none", stroke: "#EFE6D2", "stroke-width": 5, opacity: 0.75 }, shoreB);
      tl.fromTo(shoreB, { y: 230 }, { y: 0, duration: 0.6, ease: "power3.out", immediateRender: true }, T(15.8));
      const N = 15, SURV = 7, FS = 0.72, FEET = 950, xs = (i) => 250 + i * 101.4;
      const figs = [];
      for (let i = 0; i < N; i++) {
        const f = Kit.figure(st, "bandanese", { variant: i % 2 ? "female" : "male", x: xs(i), y: FEET - 100 * FS, scale: FS });
        f.place(tl, T(15.9) + Math.abs(i - SURV) * 0.035, { from: "bottom", dist: 40, dur: 0.5, seed: i + 11 });
        figs.push(f);
      }
      const est = Kit.label(st.top, [960, 770], "≈ 15,000  →  ≈ 1,000  ·  ESTIMATES", { anchor: "middle", size: 30, color: "gold", haloColor: "bg" });
      est.in(tl, T(16.3));
      // fourteen fall, one after another, from the ends inward; each lifts off once it is down
      const order = []; for (let k = 0; k < 7; k++) { order.push(k); order.push(N - 1 - k); }
      order.forEach((i, k) => {
        const t0 = T(16.5) + k * 0.17;
        figs[i].fall(tl, t0, { dir: i < SURV ? "left" : "right" });
        Kit.exit(tl, t0 + 1.0, figs[i], { style: "lift", dist: 20 });
      });

      // ---------- 19.74: the last islander lifts off; 1974, Grenada's flag rises
      Kit.exit(tl, T(19.74), [figs[SURV], est, bpin], { style: "lift", stagger: 0.06 });
      Kit.exit(tl, T(19.8), shore, { style: "fade", dur: 0.5 });
      tl.to(map.g, { opacity: 0, duration: 0.7, ease: "power1.inOut" }, T(19.8));
      Kit.setDate(tl, T(19.74), "1974");
      const camG = S("g", null, st.top), cam = C1.cam(camG);
      const FX = 1010, FY = 250, FW = 540, fsc = FW / 50;
      const flag = Kit.flag(camG, "grenada", { x: FX, y: FY, w: FW, pole: 1.85, label: "GRENADA", labelOpts: { size: 26, color: "ink" } });
      flag.place(tl, T(19.95), { from: "bottom", dist: 120, rot: 2.5, dur: 0.8, ease: "back.out(1.1)" });
      flag.wave(tl, T(19.9), LEN - T(19.9));
      const NX = FX + (4.4 + (25 - 4.4) * 0.36) * fsc, NY = FY + 15 * fsc; // the nutmeg in the hoist triangle (kit geometry)
      cam.to(tl, T(21.2), 1.2, { s: 3.2, cx: NX + 10, cy: NY }, "power3.inOut");
      const ring = S("circle", { cx: NX, cy: NY, r: 34, fill: "none", stroke: C.gold, "stroke-width": 2.2, "stroke-dasharray": "5 4", "stroke-linecap": "round" }, camG);
      Kit.enter(tl, ring, T(22.3), "pop", { dur: 0.3 });
      const nl = Kit.label(st.top, [960, 905], "A NUTMEG, ON THE FLAG OF GRENADA", { anchor: "middle", size: 26, color: "gold", haloColor: "bg" });
      nl.in(tl, T(22.5));
      Kit.exit(tl, T(23.75), [ring, nl], { style: "fade" });
      cam.to(tl, T(23.85), 1.0, { s: 1, cx: 960, cy: 540 }, "power3.inOut");
      // "...and in a deal over Manhattan": the island slips in beside the flag
      const mh = Kit.cutout(st, "manhattanIsland", { x: 560, y: 560, scale: 1.55, label: "MANHATTAN", labelDy: 200, labelOpts: { size: 24, color: "ink" } });
      mh.place(tl, T(24.1), { from: "left", dist: 60, rot: -3, dur: 0.6 });

      // ---------- 25.98: everything lifts off (c1-breda fades in on top)
      Kit.exit(tl, T(25.55), [flag, mh], { style: "lift", stagger: 0.05 });
      Kit.setDate(tl, T(25.45), "31 July 1667");

      Kit.themeFlip(tl, T(6.58));
      tl.to({}, { duration: 0.01 }, LEN - 0.01);
      window.__timelines["c1-seed"] = tl;
    })();
