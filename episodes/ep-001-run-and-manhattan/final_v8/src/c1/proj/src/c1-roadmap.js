    (function () {
      // 1b, 71.05–87.82: "Why kill for a seed?" -> the five reasons, revealed one by one, shrink into the reason bar
      const root = document.querySelector('[data-composition-id="c1-roadmap"]');
      const tl = gsap.timeline({ paused: true });
      const START = 71.05, LEN = 16.7667;
      const T = (g) => +(g - START).toFixed(3);
      const st = Kit.stage(root, { theme: "cream", date: "Today", active: -1 });
      st.fadeIn(tl, 0, 0.3);
      const S = C1.S, C = Kit.C;
      const bar = st.reasons;
      bar.items.forEach((it) => gsap.set(it.el, { opacity: 0 })); // the bar's icons arrive one by one on the roadmap words

      // ---------- the question
      const ttl = Kit.title(st, "Why *kill* for a seed?", { align: "center", y: 300, size: 124 });
      ttl.el.querySelectorAll(".kit-accent").forEach((w) => { w.style.color = C.red; });
      ttl.in(tl, T(71.35));
      tl.set(ttl.words, { filter: "none" }, T(71.35) + ttl.words.length * 0.07 + 0.2);
      const seedC = Kit.cutout(st, "nutmegSeed", { x: 960, y: 690, size: 130, rotate: -10 });
      seedC.place(tl, T(72.75), { from: "bottom", dist: 40, rot: -4, dur: 0.5 });
      const flag = Kit.flag(st, "grenada", { x: 560, y: 600, w: 230, pole: 1.5 });
      flag.place(tl, T(75.75), { from: "bottom", dist: 50, rot: 3, dur: 0.5 });
      flag.wave(tl, T(75.7), T(80.5) - T(75.7));
      const mh = Kit.cutout(st, "manhattanIsland", { x: 1330, y: 700, scale: 1.05 });
      mh.place(tl, T(77.95), { from: "bottom", dist: 50, rot: -3, dur: 0.5 });
      Kit.exit(tl, T(79.9), [ttl, seedC, flag, mh], { style: "lift", stagger: 0.05 });

      // ---------- five large icons along a dotted line: a scaled copy of the reason bar itself
      const Y = 590, XS = [360, 660, 960, 1260, 1560], SC = 2.0, words = [81.5, 82.3, 83.1, 84.1, 85.4];
      const line = Kit.route(st.svg, null, [[170, Y], [1750, Y]], { color: "ink2", width: 5, dash: "dotted", greatCircle: false });
      line.drawOn(tl, T(80.1), 0.9, "power2.inOut");
      const big = Kit.reasonBar(st, Kit.reasons, -1);
      st.reasons = bar; st.tabs = bar;          // the small bar stays the scene's reason bar
      Object.assign(big.el.style, { right: "auto", left: "0px", top: "0px" });
      big.el.querySelector(".kit-reason-labels").style.display = "none";
      const BL = 0, BT = Y - SC * 35;
      gsap.set(big.el, { x: BL, y: BT, scale: SC, transformOrigin: "0px 0px" });
      big.items.forEach((it, i) => {
        it.sheet.style.backgroundColor = C.ivory; it.icon.style.filter = "none"; it.rim.style.opacity = 0;
        const dx = (XS[i] - BL) / SC - 82 * i - 35;
        gsap.set(it.el, { x: dx, opacity: 0 });
        it.dx = dx;
      });
      const names = Kit.reasons.map((r) => r.label.toUpperCase());
      const labs = words.map((w, i) => {
        const t = T(w) - 0.1, it = big.items[i];
        tl.fromTo(it.el, { opacity: 0, scale: 0.55, y: 18 }, { opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(1.7)", immediateRender: false }, t);
        const l = Kit.label(st.top, [XS[i], Y + SC * 35 + 46], names[i], { anchor: "middle", size: 26, haloColor: "bg", color: "ink" });
        l.in(tl, t + 0.12);
        // the matching small icon arrives and lights, with its label
        tl.fromTo(bar.items[i].el, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t);
        Kit.setReason(tl, t, i);
        return l;
      });

      // ---------- the big icons shrink up into the bar; REASON returns to -1
      const UP = T(85.95), D = 0.6;
      Kit.exit(tl, UP - 0.05, labs.map((l) => l.el), { style: "fade", dur: 0.25 });
      Kit.exit(tl, UP - 0.05, line.g, { style: "fade", dur: 0.3 });
      tl.to(big.el, { x: 1456, y: 34, scale: 1, duration: D, ease: "power3.inOut" }, UP);
      big.items.forEach((it, i) => tl.to(it.el, { x: 0, duration: D, ease: "power3.inOut" }, UP + i * 0.025));
      tl.to(big.el, { opacity: 0, duration: 0.2, ease: "power1.in" }, UP + D - 0.12);
      Kit.setReason(tl, UP + D - 0.15, -1);
      tl.to({}, { duration: 0.01 }, LEN - 0.01);
      window.__timelines["c1-roadmap"] = tl;
    })();
