    (function () {
      // 1b, 52.05–71.45: Manhattan's trillion vs Run's 50 tonnes (ten seconds) -> uti possidetis on a scroll
      const root = document.querySelector('[data-composition-id="c1-truth"]');
      const tl = gsap.timeline({ paused: true });
      const START = 52.05, LEN = 19.4;
      const T = (g) => +(g - START).toFixed(3);
      const st = Kit.stage(root, { theme: "cream", date: "Today", reasons: false });
      st.fadeIn(tl, 0, 0.3);
      const S = C1.S, C = Kit.C, PF = (c) => Kit.paperFill(st.svg, c), PIECE = Kit.filter(st.svg, "piece"), LIFT = Kit.filter(st.svg, "lift");

      // ---------- left: Manhattan and its economy
      const mh = Kit.cutout(st, "manhattanIsland", { x: 440, y: 400, scale: 1.25 });
      mh.place(tl, T(52.5), { from: "left", dist: 50, rot: -3 });
      const cM = Kit.card(st, { x: 200, y: 610, w: 480, eyebrow: "Manhattan's economy", big: "≈ $0", small: "a year · source: BEA, 2024", bigSize: 64 });
      cM.in(tl, T(53.4), "place");
      Kit.counter(cM.parts.big, 0, 1000, { format: (v) => v >= 999.5 ? "≈ $1 trillion" : "≈ $" + Math.round(v) + " billion", tl, at: T(54.2), dur: 0.9, ease: "power2.inOut" });
      // ---------- right: Run and its harvest
      const run = Kit.cutout(st, "runIsland", { x: 1440, y: 390, scale: 1.3 });
      run.place(tl, T(56.7), { from: "right", dist: 50, rot: 3 });
      const sack = Kit.cutout(st, "sack", { x: 1690, y: 478, size: 150 });
      const vocTxt = sack.art.querySelectorAll("text")[1]; if (vocTxt) vocTxt.remove(); // the "VOC" stencil belongs to 1621, not today
      sack.place(tl, T(57.6), { from: "top", dist: 50, rot: 4 });
      const cR = Kit.card(st, { x: 1240, y: 610, w: 480, eyebrow: "Run's nutmeg harvest", big: "≈ 50 tonnes", small: "of nutmeg a year · estimate", bigSize: 64 });
      cR.in(tl, T(58.0), "place");

      // ---------- "ten seconds": the stopwatch ticks 0 to 10; a coin stack grows under Manhattan to match the sack
      const SW = [960, 400], R = 104;
      const sw = S("g", { transform: "translate(" + SW[0] + "," + SW[1] + ")" }, st.top), swB = S("g", null, sw), swA = S("g", { filter: LIFT }, swB);
      S("rect", { x: -16, y: -R - 34, width: 32, height: 22, rx: 4, fill: PF("#7E8A90"), filter: PIECE }, swA);
      S("rect", { x: -26, y: -R - 46, width: 52, height: 16, rx: 6, fill: PF("#5C676D"), filter: PIECE }, swA);
      S("circle", { r: R + 12, fill: PF("#5C676D"), filter: PIECE }, swA);
      S("circle", { r: R, fill: PF(C.ivory), filter: PIECE }, swA);
      for (let i = 0; i < 10; i++) {
        const a = i / 10 * Math.PI * 2, c = Math.sin(a), d = -Math.cos(a);
        S("path", { d: "M" + (c * (R - 8)).toFixed(1) + "," + (d * (R - 8)).toFixed(1) + " L" + (c * (R - 24)).toFixed(1) + "," + (d * (R - 24)).toFixed(1), stroke: C.ink, "stroke-width": 4, "stroke-linecap": "round" }, swA);
      }
      const sweep = S("path", { d: "M0,0", fill: C.red, opacity: 0.22 }, swA);
      const hand = S("path", { d: "M-3,10 L0," + (-(R - 14)) + " L3,10Z", fill: C.red }, swA);
      S("circle", { r: 7, fill: C.ink }, swA);
      const read = S("text", { y: 52, "text-anchor": "middle", "font-family": "IBM Plex Mono", "font-weight": 700, "font-size": 26, fill: C.ink, class: "kit-mono" }, swA);
      read.textContent = "0 s";
      Kit.place(tl, { el: sw, body: swB, x: SW[0], y: SW[1], scale: 1 }, T(59.0), { from: "top", dist: 50, rot: -3, dur: 0.45 });
      const tick = { n: 0 };
      const wt = () => {
        const n = Math.min(10, Math.floor(tick.n + 1e-4)), a = n / 10 * 360;
        hand.setAttribute("transform", "rotate(" + a + ")");
        read.textContent = n + " s";
        const ar = a * Math.PI / 180, big = a > 180 ? 1 : 0;
        sweep.setAttribute("d", n === 0 ? "M0,0" : n === 10 ? "M0," + (-(R - 4)) + " A" + (R - 4) + "," + (R - 4) + " 0 1 1 -0.01," + (-(R - 4)) + "Z" : "M0,0 L0," + (-(R - 4)) + " A" + (R - 4) + "," + (R - 4) + " 0 " + big + " 1 " + (Math.sin(ar) * (R - 4)).toFixed(1) + "," + (-Math.cos(ar) * (R - 4)).toFixed(1) + "Z");
      };
      wt();
      tl.fromTo(tick, { n: 0 }, { n: 10, duration: 1.7, ease: "none", immediateRender: false, onUpdate: wt }, T(59.3));
      // coins: one per second
      const CB = [676, 556], coins = [];
      for (let i = 0; i < 10; i++) {
        const g = S("g", { filter: PIECE, opacity: 0 }, st.top);
        S("ellipse", { cx: CB[0], cy: CB[1] - i * 14.5, rx: 44, ry: 13, fill: PF("#B07F2A") }, g);
        S("ellipse", { cx: CB[0], cy: CB[1] - i * 14.5 - 4, rx: 44, ry: 12, fill: PF(C.gold) }, g);
        tl.fromTo(g, { opacity: 0, y: -26 }, { opacity: 1, y: 0, duration: 0.14, ease: "power2.in", immediateRender: false }, T(59.3) + (i + 0.6) * 0.17);
        coins.push(g);
      }
      const lvl = S("path", { d: "M" + (CB[0] - 60) + "," + (CB[1] - 9 * 14.5 - 16) + " L" + 1780 + "," + (CB[1] - 9 * 14.5 - 16), stroke: C.red, "stroke-width": 2.5, "stroke-dasharray": "2 8", "stroke-linecap": "round", fill: "none" }, st.top);
      st.top.insertBefore(lvl, st.top.firstChild);
      C1.drawLine(tl, lvl, T(61.0), 0.5);
      tl.set(lvl, { attr: { "stroke-dasharray": "2 8" } }, T(61.52));
      const cT = Kit.card(st, { x: 560, y: 846, w: 800, eyebrow: "Run's whole harvest", big: "≈ *10 seconds* of Manhattan", bigSize: 60 });
      cT.in(tl, T(60.3), "place");

      // ---------- 61.48: all of it lifts off; a parchment unrolls: uti possidetis
      Kit.exit(tl, T(61.48), [mh, cM.el, run, sack, cR.el, swB, cT.el].concat(coins), { style: "lift", stagger: 0.02 });
      Kit.exit(tl, T(61.48), lvl, { style: "fade" });
      const sc = Kit.scrollPaper(st, { x: 460, y: 300, w: 1000, h: 300, lines: [{ text: "UTI POSSIDETIS", style: "head" }, { text: "WHAT YOU HAVE, YOU HOLD.", style: "body" }] });
      const rows = sc.content.children;
      Object.assign(rows[0].style, { fontSize: "82px", textAlign: "center", marginTop: "38px", letterSpacing: "0.04em" });
      Object.assign(rows[1].style, { fontSize: "46px", textAlign: "center", marginTop: "26px", letterSpacing: "0.06em" });
      sc.unroll(tl, T(61.75), 0.9);
      sc.type(tl, T(65.4), 14);
      const kick = Kit.label(st.top, [960, 272], "THE TREATY'S OLD LATIN RULE", { anchor: "middle", size: 22, color: "ink2", haloColor: "bg" });
      kick.in(tl, T(63.3));
      // the pin tag: REMEMBER THIS
      const tag = C1.D(null, st.layer, { position: "absolute", left: "1190px", top: "608px", width: "290px", height: "64px" });
      const tsh = C1.sheet(st, tag, "#F4EDDC"); Object.assign(tsh.style, { position: "absolute", inset: "0", borderRadius: "4px" });
      const ttx = C1.D("kit-mono", tag, { position: "absolute", inset: "0", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "IBM Plex Mono, monospace", fontWeight: 700, fontSize: "24px", letterSpacing: "0.18em", color: C.red });
      ttx.textContent = "REMEMBER THIS";
      C1.D(null, tag, { position: "absolute", left: "-9px", top: "-9px", width: "22px", height: "22px", borderRadius: "50%", background: "radial-gradient(circle at 35% 35%, #E2735C, #A8301E)", boxShadow: "2px 3px 3px rgba(0,0,0,0.35)" });
      tl.fromTo(tag, { opacity: 0, y: -34, scale: 1.25, rotation: -12 }, { opacity: 1, y: 0, scale: 1, rotation: -5, duration: 0.32, ease: "back.out(1.6)", immediateRender: true }, T(68.75));

      // ---------- 70.78: the scroll rolls up and lifts off
      const view = sc.el.querySelector(".kit-scroll-view"), rBot = sc.el.querySelector(".kit-scroll-roll-bot");
      Kit.exit(tl, T(70.7), [tag, kick.el], { style: "lift", stagger: 0.04 });
      tl.to(view, { clipPath: "inset(0% 0% 100% 0%)", duration: 0.38, ease: "power2.in" }, T(70.78));
      tl.to(rBot, { y: 0, duration: 0.38, ease: "power2.in" }, T(70.78));
      Kit.exit(tl, T(71.1), sc, { style: "lift" });
      tl.to({}, { duration: 0.01 }, LEN - 0.01);
      window.__timelines["c1-truth"] = tl;
    })();
