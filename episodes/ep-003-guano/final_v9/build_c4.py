# Rebuilds White Gold v9 chapter 4 scenes. Run from build_v9/c4/proj. Sources are read from the untouched v8 project, so it can be rerun.
import re, os
SRC = '../../../build_v8/c4/proj/compositions/'
RD = lambda p: open(p, encoding='utf8').read()
def WR(p, s): open(p, 'w', encoding='utf8', newline='\n').write(s)
def sub(s, reps, tag=''):
    for a, b in reps:
        assert s.count(a) == 1, (tag, a[:90], s.count(a)); s = s.replace(a, b)
    return s

# ---------------------------------------------------------------- 4a, paragraphs 19-20
s = RD(SRC + 'c4a-spend.html')
s = sub(s, [
 ('const LEN = 36.4;', 'const LEN = 34.8;   // v9: "Hold on to that thought." is gone, the scene ends on the oil emirate (owner note 4a-2)'),
 ('A(2.7 + i * 0.12)', 'A(2.85 + i * 0.12)'),
 ('Kit.place(tl, c, A(3.1),', 'Kit.place(tl, c, A(3.2),'), ('immediateRender: false }, A(4.45)); return c; });', 'immediateRender: false }, A(4.3)); return c; });'),
 ('A(4.75 + i * 0.08)', 'A(4.6 + i * 0.08)'), ('c1.in(tl, A(4.35), "place");', 'c1.in(tl, A(4.25), "place");'),
 ('// "dropped the head tax": the tax paper is struck out and falls away', '// "dropped a tax that only Indigenous people had to pay" (5.5 – 8.1): the card on "dropped", who paid it on "only", struck out on "pay" (v9, plain words)'),
 ('{ text: "HEAD TAX", y: -130, size: 38,', '{ text: "TAX", y: -130, size: 46,'),
 ('{ circle: [0, -45, 34], fill: P.ink }, { d: "M-62,55 C-62,-5 62,-5 62,55Z", fill: P.ink },\n        { circle: [-55, 125, 28], fill: P.gold }, { circle: [0, 125, 28], fill: P.gold }, { circle: [55, 125, 28], fill: P.gold }]);',
  '{ circle: [0, -52, 30], fill: P.ink }, { d: "M-34,-62 C-30,-92 30,-92 34,-62 L46,-58 L-46,-58Z", fill: "#7C3222" }, { d: "M0,-22 L74,58 C40,74 -40,74 -74,58Z", fill: "#A5482F" }, { d: "M-46,30 C-20,42 20,42 46,30 M-60,46 C-26,60 26,60 60,46", stroke: P.gold, sw: 6, flat: true }]);\n      const only = C4.shell(tax.art, 0, 0, 1, 0, false);\n      WG.draw(only.art, [{ text: "INDIGENOUS", y: 118, size: 33, font: "mono", weight: 700, fill: P.ink }, { text: "PEOPLE ONLY", y: 160, size: 33, font: "mono", weight: 700, fill: P.ink }]);\n      Kit.place(tl, only, A(6.5), { from: "bottom", dist: 16, dur: 0.25 });'),
 ('Kit.place(tl, tax, A(5.15),', 'Kit.place(tl, tax, A(5.1),'),
 ('Kit.place(tl, cross, A(6.1),', 'Kit.place(tl, cross, A(7.72),'),
 ('big: "Indian head tax *dropped*", bigSize: 50, seed: 3', 'big: "Tax on Indigenous people *dropped*", bigSize: 46, seed: 3'),
 ('c2.in(tl, A(5.8), "place");', 'c2.in(tl, A(5.45), "place");'),
 ('duration: 0.55, ease: "power2.in", immediateRender: false }, A(7.75));', 'duration: 0.5, ease: "power2.in", immediateRender: false }, A(8.15));'),
 ('Kit.exit(tl, A(7.95), held,', 'Kit.exit(tl, A(8.1), held,'),
 ('seal.place(tl, A(8.35),', 'seal.place(tl, A(8.6),'), ('Kit.enter(tl, sealLab.el, A(8.6), "fadeUp");', 'Kit.enter(tl, sealLab.el, A(8.8), "fadeUp");'),
 ('A(8.8 + i * 0.1)', 'A(9.0 + i * 0.1)'), ('Kit.enter(tl, ownLab.el, A(9.6), "fadeUp");', 'Kit.enter(tl, ownLab.el, A(10.25), "fadeUp");'),
 ('C4.coinRun(tl, st.top, A(9.2), [L + 190, 560], null, 10,', 'C4.coinRun(tl, st.top, A(9.4), [L + 190, 560], null, 9,'),
 ('Kit.exit(tl, A(11.1), [c1.el, c2.el, seal,', 'Kit.exit(tl, A(11.25), [c1.el, c2.el, seal,'),
], 'c4a')
OUT = {'c4a-spend': s}

BASE = RD(SRC + 'c4b-pardo.html').partition('  <script>\n    (function () {\n')[0]
def scene(n, T0, LEN, body):
    OUT[n] = BASE.replace('c4b-pardo', n) + f'''  <script>
    (function () {{
      const root = document.querySelector('[data-composition-id="{n}"]');
      const tl = gsap.timeline({{ paused: true }});
      const T0 = {T0}, LEN = {LEN}, P = WG.P;
      const A = (t) => Math.max(0, +(t - T0).toFixed(3));
{body}
      tl.to({{}}, {{ duration: 0.01 }}, LEN - 0.01);
      window.__timelines["{n}"] = tl;
    }})();
  </script>
</template>
'''
ENGINE = '''[
        { rect: [-34, -34, 44, 22, 3], fill: P.red }, { rect: [8, -50, 28, 38, 2], fill: "#8E2F22" }, { rect: [14, -44, 14, 13, 1], fill: P.ivory, flat: true },
        { rect: [-28, -52, 11, 20, 1], fill: P.ink }, { d: "M-34,-12 L-50,-4 L-34,-4Z", fill: P.ink },
        { circle: [-22, -7, 8], fill: P.ink }, { circle: [-2, -7, 8], fill: P.ink }, { circle: [22, -8, 9], fill: P.ink }]'''

# ---------------------------------------------------------------- 4a, paragraph 21
scene('c4b-pardo', 34.3, 17.9, '''      // 4a, paragraph 21 (v9): Pardo does the sums, "ten or twelve years", "This cannot be eternal", his advice: something lasting.
      // The sum in pictures: guano left ÷ shipped a year = 10–12 years. The advice in pictures: the heap becomes a stone viaduct.
      const st = Kit.stage(root, { theme: "cream", date: "PERU, 1860", reasons: WG.reasons, active: 2, channel: "STORY OF EVERYTHING" });
      st.fadeIn(tl, 0, 0.5);
      const pg = WG.group(st), pz = { v: 0 }, setP = () => pg.setAttribute("transform", `translate(${(399 * (1 - pz.v)).toFixed(1)},${(-120 * (1 - pz.v)).toFixed(1)}) scale(${(1.7 - 0.7 * pz.v).toFixed(4)})`); setP();
      const pardo = WG.person(st, { parent: pg, x: 330, y: 400, size: 260, pose: "seated", label: "MANUEL PARDO", labelDy: 178 });
      pardo.place(tl, A(35.15), { from: "left" });
      pardo.wobble(tl, A(35.7), 1.3, { px: 1.2, deg: 0.6 });
      tl.fromTo(pz, { v: 0 }, { v: 1, duration: 0.55, ease: "power2.inOut", immediateRender: false, onUpdate: setP }, A(37.05));   // he moves aside for the sums
      pardo.wobble(tl, A(37.8), 4.4, { px: 1.2, deg: 0.6 });                                           // writing

      // "did the sums" (37.8 – 38.7), "the best guano would last" (39.2 – 40.5), "ten or twelve years" (40.9 – 42.4)
      const sign = (x, d, t) => { const g = C4.shell(st.top, x, 420, 1); WG.draw(g.art, [{ d: d, stroke: P.ink, sw: 12 }]); g.place(tl, A(t), { from: "top", dist: 24, dur: 0.25 }); return g; };
      const heap = WG.heap(st, { x: 735, y: 500, size: 330 }); heap.place(tl, A(37.6), { from: "bottom" });
      const hl = C4.lab(st, [735, 578], "GUANO LEFT"); Kit.enter(tl, hl.el, A(37.85), "fadeUp");
      const div = sign(940, "M-30,0 L30,0 M0,-29 L0,-28 M0,29 L0,28", 38.1);
      const ship = WG.ship(st, { x: 1130, y: 500, size: 270, load: true, seed: 4 }); ship.place(tl, A(38.3), { from: "right" }); ship.bob(tl, A(38.6), 7);
      const sl = C4.lab(st, [1130, 578], "SHIPPED A YEAR"); Kit.enter(tl, sl.el, A(38.55), "fadeUp");
      heap.gleam(tl, A(39.15), 1.4);
      const eq = sign(1325, "M-28,-13 L28,-13 M-28,13 L28,13", 40.1);
      const hc = C4.hourglassCard(st, { x: 1560, y: 400, w: 330, h: 420, text: "10–12 YEARS", hgSize: 230, level: 1 });
      hc.place(tl, A(40.25), { from: "right" });
      const yrs = [...hc.el.querySelectorAll("text")].find((t) => t.textContent.includes("YEARS"));
      yrs.setAttribute("font-size", 44); yrs.style.fontSize = "44px";
      tl.fromTo(yrs, { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "power2.out", immediateRender: true }, A(40.88));
      hc.hg.run(tl, A(40.6), 6.6, { to: 0.5 });

      // "This cannot be eternal," he wrote (43.07 – 45.6)
      const q = WG.quote(st, { x: 420, y: 680, w: 1100, text: "This cannot be eternal.", source: "— Manuel Pardo, 1860 (English: P. Gootenberg)", size: 76 });
      q.in(tl, A(43.0), "place");
      Kit.exit(tl, A(45.95), [heap, hl.el, div, ship, sl.el, eq, hc], { style: "lift", stagger: 0.02 });
      Kit.exit(tl, A(46.0), q.el, { style: "lift" });

      // "His advice: turn it into something lasting, before it ran out" (45.95 – 50.6): layer by layer the heap goes, arch by arch the viaduct stands
      const h2 = WG.heap(st, { x: 420, y: 905, size: 520 }); h2.place(tl, A(46.45), { from: "left" });
      const BY = 905, VX = 860, VW = 146, stone = ["#BDB29B", "#B0A58D"], arches = [];
      const ground = C4.shell(st.top, 1230, BY, 1); WG.draw(ground.art, [{ rect: [-470, 0, 940, 26, 4], fill: P.sandDark }]); ground.place(tl, A(46.9), { from: "bottom", dur: 0.35 });
      for (let i = 0; i < 6; i++) {
        const a = C4.shell(st.top, VX + i * VW, BY, 1), t = 47.45 + i * 0.22;
        WG.draw(a.art, [{ d: "M-74,2 L-74,-270 L74,-270 L74,2 L50,2 L50,-130 C50,-200 -50,-200 -50,-130 L-50,2Z", fill: stone[i % 2] },
          { d: "M-50,-128 L-72,-128 M50,-128 L72,-128 M-34,-172 L-52,-190 M34,-172 L52,-190 M0,-184 L0,-208", stroke: "#8F846D", sw: 4, flat: true }, { rect: [-76, -292, 152, 24, 2], fill: "#8D826B" }, { d: "M-76,-298 L76,-298", stroke: P.ink, sw: 6, flat: true }]);
        const b = C4.shell(st.top, 0, 0, 1), px = { v: 0 }; WG.draw(b.art, [{ rect: [-46, -20, 92, 40, 5], fill: P.chalk }, { d: "M-42,-17 L42,-17", stroke: P.gold, sw: 3, flat: true }]); gsap.set(b.wob, { opacity: 0 });
        tl.set(b.wob, { opacity: 1 }, A(t - 0.3)); tl.set(b.wob, { opacity: 0 }, A(t + 0.1));
        tl.fromTo(px, { v: 0 }, { v: 1, duration: 0.4, ease: "power1.inOut", immediateRender: false, onUpdate: () => b.el.setAttribute("transform", `translate(${(480 + (VX + i * VW - 480) * px.v).toFixed(1)},${(700 + 80 * px.v - Math.sin(px.v * Math.PI) * 150).toFixed(1)}) rotate(${(px.v * 180).toFixed(1)})`) }, A(t - 0.3));
        tl.fromTo(a.wob, { opacity: 0 }, { opacity: 1, duration: 0.05, ease: "none" }, A(t));
        tl.fromTo(a.wob, { scaleY: 0.05, svgOrigin: "0 0" }, { scaleY: 1, svgOrigin: "0 0", duration: 0.32, ease: "back.out(1.3)" }, A(t)); arches.push(a);
      }
      h2.shrink(tl, A(47.2), 1.5, { to: 4 });
      h2.shrink(tl, A(49.0), 1.1, { to: 1 });                                                           // "before it ran out"
      const train = C4.shell(st.top, 0, 0, 1), tx = { v: 0 };
      [0, 118, 214].forEach((dx, k) => { const c = C4.S("g", { transform: `translate(${-dx},0) scale(${k ? 1.5 : -1.7},${k ? 1.5 : 1.7})` }, train.art);
        WG.draw(c, k ? [{ rect: [-28, -34, 56, 24, 3], fill: "#5B6B72" }, { rect: [-20, -29, 12, 10, 1], fill: P.ivory, flat: true }, { rect: [6, -29, 12, 10, 1], fill: P.ivory, flat: true }, { circle: [-17, -7, 7], fill: P.ink }, { circle: [17, -7, 7], fill: P.ink }] : ''' + ENGINE + '''); });
      train.el.setAttribute("opacity", 0); tl.set(train.el, { attr: { opacity: 1 } }, A(48.6));
      const cp = C4.S("clipPath", { id: "c4bdeck" }, st.top); C4.S("rect", { x: VX - 76, y: 400, width: 6 * VW + 6, height: 300 }, cp);
      const cw = C4.S("g", { "clip-path": "url(#c4bdeck)" }, st.top); cw.appendChild(train.el);
      tl.fromTo(tx, { v: 0 }, { v: 1, duration: 3.3, ease: "power1.out", immediateRender: false, onUpdate: () => train.el.setAttribute("transform", `translate(${(VX - 90 + 780 * tx.v).toFixed(1)},${BY - 300})`) }, A(48.6));
      const adv = C4.lab(st, [1222, 974], "SOMETHING LASTING", { size: 40, weight: 700 }); Kit.enter(tl, adv.el, A(48.05), "fadeUp");''')

# ---------------------------------------------------------------- 4b, paragraph 22
scene('c4c-loans', 51.7, 16.9, '''      // 4b, paragraph 22 (v9, simplified on the owner's note): borrowed money, two London loans, pledged against the guano, into railways,
      // and the one over the Andes stops partway up. No Meiggs, no Mont Blanc, no fifth of the profits.
      const st = Kit.stage(root, { theme: "cream", date: "PERU, 1870", reasons: WG.reasons, active: 2, channel: "STORY OF EVERYTHING" });
      st.fadeIn(tl, 0, 0.5);
      const stone = "#A9B0B3", dark = "#5F6B72", BXX = 410, HX = 1370;

      // "Peru tried, on borrowed money" (52.2 – 54.5): London's bank pays in
      const heap = WG.heap(st, { x: HX, y: 905, size: 600 }); heap.place(tl, A(51.95), { from: "bottom" });
      const bank = C4.shell(st.top, BXX, 905, 1);
      WG.draw(bank.art, [
        { rect: [-235, -24, 470, 24, 2], fill: dark }, { rect: [-210, -48, 420, 24, 2], fill: stone },
        { rect: [-190, -230, 380, 184, 2], fill: dark }].concat([-160, -80, 0, 80, 160].map((x) => ({ rect: [x - 20, -230, 40, 182, 2], fill: P.ivory })), [
        { rect: [-215, -296, 430, 68, 2], fill: stone }, { d: "M-230,-296 L0,-395 L230,-296Z", fill: dark },
        { text: "BANK", y: -248, size: 44, font: "mono", weight: 700, fill: P.ink, tracking: "0.06em", flat: true }]));
      bank.place(tl, A(52.7), { from: "left" });
      const bankLab = C4.lab(st, [BXX, 972], "LONDON LENDERS"); Kit.enter(tl, bankLab.el, A(53.0), "fadeUp");
      C4.coinRun(tl, st.top, A(53.45), [630, 715], [1240, 735], 10, { gap: 0.13, dur: 0.75, lift: 190 });

      // "two loans in London worth more than thirty million pounds" (56.5 – 60.0)
      const frame = (c) => { const d = document.createElement("div"); Object.assign(d.style, { position: "absolute", inset: "10px", border: "3px double #625949", borderRadius: "4px", pointerEvents: "none" }); c.el.appendChild(d); return c; };
      const c1 = frame(WG.card(st, { x: 130, y: 150, w: 560, eyebrow: "LONDON, 1870", big: "£11.9 million", bigSize: 62, seed: 2 }));
      const c2 = frame(WG.card(st, { x: 130, y: 330, w: 560, eyebrow: "LONDON, 1872", big: "£21.5 million", bigSize: 62, seed: 5 }));
      c1.in(tl, A(56.6), "place"); c2.in(tl, A(56.98), "place");
      const tot = WG.card(st, { x: HX - 330, y: 210, w: 660, eyebrow: "TWO LOANS", big: "Over £30 million", bigSize: 78, bigColor: "red", seed: 9 });
      tot.in(tl, A(58.5), "place");
      C4.coinRun(tl, st.top, A(57.6), [630, 715], [1240, 735], 9, { gap: 0.15, dur: 0.75, lift: 190 });

      // "pledged against guano still on the rocks" (60.2 – 62.4): the heap is chained up as security
      const lock = C4.shell(st.top, HX, 790, 1.08), links = [];
      for (let k = 0; k < 13; k++) { const u = (k - 6) / 6; links.push({ ellipse: [u * 200, 32 * (1 - u * u), k % 2 ? 10 : 20, k % 2 ? 6 : 11], stroke: dark, sw: 7 }); }
      WG.draw(lock.art, links);
      const pad = C4.shell(lock.art, 0, 36, 1);
      WG.draw(pad.art, [{ d: "M-24,0 L-24,-24 C-24,-56 24,-56 24,-24 L24,0", stroke: dark, sw: 11 }, { rect: [-42, -4, 84, 66, 6], fill: P.gold }, { circle: [0, 22, 9], fill: P.ink }, { d: "M0,24 L0,44", stroke: P.ink, sw: 7, flat: true }]);
      Kit.place(tl, lock, A(60.15), { from: "top", dist: 60, seed: 4, dur: 0.35 });
      Kit.place(tl, pad, A(60.95), { from: "top", dist: 40, seed: 6, dur: 0.25 });
      lock.wobble(tl, A(61.3), 0.7, { px: 2.5, deg: 0.8, fps: 10 });
      const lockLab = C4.lab(st, [HX, 972], "PLEDGED: THE GUANO"); Kit.enter(tl, lockLab.el, A(60.95), "fadeUp");
      Kit.exit(tl, A(62.4), [c1.el, c2.el, tot.el, bank, bankLab.el, heap, lock, lockLab.el], { style: "lift", stagger: 0.015, dur: 0.4 });

      // "The money went into railways" (62.8 – 64.4): coins fall in at the coast and become track
      const RX = 280, RY = 215, RW = 1000, RH = 760, an = WG.group(st);
      const route = [[0.04, 0.95], [0.3, 0.86], [0.16, 0.74], [0.4, 0.62], [0.26, 0.5], [0.5, 0.38]];
      const rw = WG.railway(st, { x: RX, y: RY, w: RW, h: RH, parent: an, route: route, extension: [[0.5, 0.38], [0.6, 0.08]] });
      const fold = [...rw.el.querySelectorAll("path")].find((e) => e.getAttribute("stroke") === "#8C836F"); if (fold) fold.remove();
      const capAt = (p) => (RX + p[0] * RW).toFixed(1) + "," + (RY + p[1] * RH).toFixed(1);
      WG.draw(an, [{ d: "M" + [[0.6, 0.06], [0.65, 0.135], [0.625, 0.12], [0.6, 0.165], [0.575, 0.125], [0.55, 0.16], [0.522, 0.151]].map(capAt).join(" L") + "Z", fill: P.ivory }]);
      tl.fromTo(an, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, A(62.65));
      tl.fromTo(an, { y: 36 }, { y: 0, duration: 0.45, ease: "back.out(1.2)" }, A(62.65));
      Kit.setDate(tl, A(62.8), "THE ANDES", st);
      C4.coinRun(tl, st.top, A(62.95), [110, 430], [RX + 0.05 * RW, RY + 0.93 * RH], 9, { gap: 0.1, dur: 0.6, lift: 120 });
      rw.draw(tl, A(63.55), 2.5, { to: 1 });                                                            // ends on "stopped" (66.06)
      const eng = C4.shell(an, 0, 0, 1); WG.draw(eng.art, ''' + ENGINE + ''');
      const tr = rw.parts.track, px = { v: 0.02 }, at = (v) => { const L = Math.max(1, tr.L * v), q = tr.paths[1].getPointAtLength(L), b = tr.paths[1].getPointAtLength(Math.max(0, L - 14)), r = q.x >= b.x, g = Math.atan2(q.y - b.y, Math.abs(q.x - b.x)) * 180 / Math.PI;
        eng.el.setAttribute("transform", `translate(${(RX + q.x).toFixed(1)},${(RY + q.y - 6).toFixed(1)}) scale(${r ? -1.25 : 1.25},1.25) rotate(${(-g).toFixed(1)})`); };
      at(0.02); gsap.set(eng.el, { opacity: 0 }); tl.fromTo(eng.el, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, A(63.75));
      tl.fromTo(px, { v: 0.02 }, { v: 0.93, duration: 2.35, ease: "power1.inOut", immediateRender: false, onUpdate: () => at(px.v) }, A(63.75));
      // "the one over the Andes stopped partway up" (65.3 – 67.3)
      const S0 = [RX + 0.5 * RW, RY + 0.38 * RH], stopper = C4.S("g", { opacity: 0 }, an);
      WG.draw(stopper, [{ rect: [S0[0] - 34, S0[1] - 34, 68, 20, 3], fill: P.red }, { d: `M${S0[0] - 24},${S0[1] - 14} L${S0[0] - 24},${S0[1] + 12} M${S0[0] + 24},${S0[1] - 14} L${S0[0] + 24},${S0[1] + 12}`, stroke: P.red, sw: 7 }]);
      tl.fromTo(stopper, { opacity: 0, y: -34 }, { opacity: 1, y: 0, duration: 0.3, ease: "bounce.out", immediateRender: false }, A(65.95));
      eng.wobble(tl, A(66.1), 0.6, { px: 3, deg: 2, fps: 12 });
      const over = C4.S("path", { d: `M${S0[0] + 14},${S0[1] - 50} L${RX + 0.6 * RW},${RY + 0.06 * RH} L${RX + 0.82 * RW},${RY + 0.4 * RH}`, fill: "none", stroke: P.ink2, "stroke-width": 6, "stroke-dasharray": "4 17", "stroke-linecap": "round", opacity: 0 }, an);
      tl.fromTo(over, { opacity: 0 }, { opacity: 0.8, duration: 0.3, ease: "none" }, A(65.35));          // the way over that was never finished
      const stop = Kit.stamp(st, "STOPPED PARTWAY", { x: 1590, y: 470, size: 50, rotate: -5, color: "#C03F27" }); stop.in(tl, A(66.3));
      WG.push(tl, an, A(63.2), 5.0, { scale: 1.035, svgOrigin: `${S0[0]} ${S0[1]}`, ease: "sine.inOut" });''')

# ---------------------------------------------------------------- 4b, paragraph 23
scene('c4e-fall', 68.1, 7.6, '''      // 4b, paragraph 23 (v9): the white mountain shrinks; exports fall from about 575,000 to under 350,000 tons in four years (1869–1873).
      const st = Kit.stage(root, { theme: "navy", date: "PERU, 1869", reasons: WG.reasons, active: 2, channel: "STORY OF EVERYTHING" });
      st.fadeIn(tl, 0, 0.5);
      const N = { color: P.inkLight, halo: false, anchor: "middle", weight: 700 };
      const isl = WG.islands(st, { x: 600, y: 850, size: 1060, state: "revealed", flyColor: "flyer" });
      Kit.enter(tl, C4.lab(st, [600, 960], "THE CHINCHA ISLANDS", N).el, A(68.6), "fadeUp");
      isl.fly(tl, A(69.0), 6.6);
      isl.strip(tl, A(69.3), 0.7, { to: 4 }); isl.strip(tl, A(70.0), 0.7, { to: 3 }); isl.strip(tl, A(72.95), 0.9, { to: 2 });
      // two bars on one scale: 575 and 350 thousand tons
      const BY = 850, H = (k) => k * 0.92, xs = [1345, 1645];
      const base = C4.shell(st.top, 1495, BY, 1); WG.draw(base.art, [{ rect: [-310, 0, 620, 12, 2], fill: P.ivory }]); base.place(tl, A(70.6), { from: "right", dur: 0.35 });
      Kit.enter(tl, C4.lab(st, [1495, 215], "GUANO EXPORTS, TONS", Object.assign({}, N, { size: 38 })).el, A(70.7), "fadeUp");
      const col = (x, h, t) => { const b = C4.shell(st.top, x, BY, 1); WG.draw(b.art, [{ rect: [-115, -h, 230, h, 3], fill: P.chalk }, { d: [0.2, 0.4, 0.6, 0.8].map((q, i) => `M-110,${-h * q} C-40,${-h * q - 8} 40,${-h * q + 8} 110,${-h * q}`).join(" "), stroke: P.gold, sw: 2.5, flat: true, opacity: 0.6 }]);
        tl.fromTo(b.wob, { scaleY: 0, svgOrigin: "0 0" }, { scaleY: 1, svgOrigin: "0 0", duration: 0.45, ease: "power2.out", immediateRender: true }, t); return b; };
      col(xs[0], H(575), A(70.95)); Kit.enter(tl, C4.lab(st, [xs[0], 930], "1869", Object.assign({}, N, { size: 44 })).el, A(70.95), "fadeUp");
      Kit.enter(tl, C4.lab(st, [xs[0], BY - H(575) - 26], "≈575,000", Object.assign({}, N, { size: 40 })).el, A(71.3), "fadeUp");
      Kit.enter(tl, C4.lab(st, [xs[1], 930], "1873", Object.assign({}, N, { size: 44 })).el, A(71.45), "fadeUp");
      Kit.setDate(tl, A(71.45), "PERU, 1869–1873", st);
      // the second bar starts as tall as the first and falls on "fell" (72.95); what is gone stays as a red outline
      const cid = "c4efall", cp = C4.S("clipPath", { id: cid }, st.top), cr = C4.S("rect", { x: xs[1] - 130, y: BY - H(575) - 10, width: 260, height: H(575) + 14 }, cp);
      const wrap = C4.S("g", { "clip-path": `url(#${cid})` }, st.top), b2 = C4.shell(wrap, xs[1], BY, 1), px = { h: H(575) };
      WG.draw(b2.art, [{ rect: [-115, -H(575), 230, H(575), 3], fill: P.chalk }]);
      tl.fromTo(b2.wob, { scaleY: 0, svgOrigin: "0 0" }, { scaleY: 1, svgOrigin: "0 0", duration: 0.45, ease: "power2.out", immediateRender: true }, A(71.6));
      tl.fromTo(px, { h: H(575) }, { h: H(350), duration: 0.8, ease: "power2.inOut", immediateRender: false, onUpdate: () => { cr.setAttribute("y", (BY - px.h).toFixed(1)); cr.setAttribute("height", (px.h + 4).toFixed(1)); } }, A(72.85));
      const lost = C4.S("rect", { x: xs[1] - 113, y: BY - H(575), width: 226, height: H(225) - 6, rx: 3, fill: "none", stroke: P.coral, "stroke-width": 5, "stroke-dasharray": "14 10", opacity: 0 }, st.top);
      tl.fromTo(lost, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "none" }, A(73.0));
      Kit.enter(tl, C4.lab(st, [xs[1], BY - H(350) + 60], "<350,000", { color: P.ink, halo: false, anchor: "middle", weight: 700, size: 36 }).el, A(73.5), "fadeUp");
      const third = Kit.label(st.top, [xs[1], BY - H(462) + 14], "over ⅓", { font: "serif", size: 50, weight: 700, color: P.coral, halo: false, anchor: "middle" });
      Kit.enter(tl, third.el, A(73.95), "pop");''')

# ---------------------------------------------------------------- 4c, paragraph 24
scene('c4f-president', 75.2667, 16.7, '''      // 4c, paragraph 24 (v9): 1872, the income goes on interest; Pardo becomes president; he cuts and taxes; too late; default.
      const st = Kit.stage(root, { theme: "navy", date: "PERU, 1872", reasons: WG.reasons, active: 2, channel: "STORY OF EVERYTHING" });
      WG.backdrop(st, "slate");
      st.fadeIn(tl, 0, 0.5);
      const D = { color: P.inkLight, halo: false };
      const g = WG.gauge(st, { x: 420, y: 600, value: 0.8, text: "≈80%", sub: "1872", onDark: true });
      g.place(tl, 0.1, { from: "left" });
      g.parts.interest.textContent = "";
      // "nearly all the guano income went on interest" (77.4 – 80.1)
      const ghost = WG.heap(st, { x: 1000, y: 850, size: 500 }); ghost.el.setAttribute("opacity", 0.2);
      const heap = WG.heap(st, { x: 1000, y: 850, size: 500 });
      [ghost, heap].forEach((o) => o.place(tl, A(75.8), { from: "bottom" }));
      const hLab = C4.lab(st, [1000, 920], "GUANO INCOME", D); Kit.enter(tl, hLab.el, A(76.2), "fadeUp");
      const con = C4.shell(st.top, 1570, 480, 1.1);
      WG.draw(con.art, [
        { rect: [-180, -215, 360, 430, 4], fill: P.ivory, filter: "cut" },
        { text: "LONDON LOANS", y: -150, size: 36, font: "mono", weight: 700, fill: P.ink, tracking: "0.06em" }, { text: "1870 · 1872", y: -98, size: 34, weight: 700, fill: P.ink },
        { d: "M-140,-62 L140,-62 M-140,-26 L140,-26 M-140,10 L70,10", stroke: P.ink2, sw: 5, flat: true, opacity: 0.45 },
        { d: "M-140,160 L10,160", stroke: P.ink, sw: 3, flat: true }, { circle: [105, 145, 40], fill: P.red }, { circle: [105, 145, 27], stroke: P.ivory, sw: 3, flat: true }]);
      con.place(tl, A(76.7), { from: "right", seed: 3 });
      const due = C4.shell(con.art, -10, 70, 1, -5);
      WG.draw(due.art, [{ rect: [-150, -32, 300, 64, 4], stroke: P.red, sw: 6, flat: true }, { text: "INTEREST DUE", y: 12, size: 34, font: "mono", weight: 700, fill: P.red, flat: true }]);
      Kit.place(tl, due, A(79.55), { from: "top", dist: 20, dur: 0.2 });
      heap.shrink(tl, A(77.5), 2.4, { to: 1 });
      C4.coinRun(tl, st.top, A(77.6), [1060, 640], [1490, 520], 15, { gap: 0.14, dur: 0.7, lift: 90 });
      g.fill(tl, A(79.0), 0.8, 0.05); g.toInterest(tl, A(79.0), 1.3);   // fill first: it pins the level at 80 %, so the gold turns grey instead of vanishing
      g.setText(tl, A(79.55), "→ INTEREST");
      tl.set(g.parts.value, { attr: { "font-size": 54, fill: P.coral } }, A(79.55));
      con.wobble(tl, A(79.8), 0.6, { px: 1.5, deg: 0.5 });
      Kit.exit(tl, A(80.6), [ghost, heap, hLab.el, con], { style: "lift", stagger: 0.02, dur: 0.4 });

      // "Pardo himself became president" (81.4 – 83.0)
      const pardo = WG.person(st, { x: 890, y: 420, size: 320, tone: "light" }), sash = C4.S("g", { opacity: 0 }, pardo.inner);
      WG.draw(sash, [{ d: "M-22,-84 L-10,-88 L26,-34 L22,-24Z", fill: P.red }, { circle: [20, -32, 6], fill: P.gold }]);
      pardo.place(tl, A(81.2), { from: "bottom" });
      tl.fromTo(sash, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, A(82.05));
      const pc = WG.card(st, { x: 640, y: 620, w: 500, eyebrow: "PRESIDENT, 1872–1876", big: "Manuel Pardo", bigSize: 58, bigColor: "ink" });
      pc.in(tl, A(82.45), "place");
      // "He cut spending and raised taxes" (83.2 – 85.5)
      const kard = (x) => C4.sheet(st, { parent: st.svg, x: x, y: 235, w: 310, h: 400, rules: false }), k1 = kard(1215), k2 = kard(1555);
      const cap = (k, a, b, fill) => WG.draw(k.art, [{ text: a, y: 126, size: 34, font: "mono", weight: 700, fill: P.ink, tracking: "0.05em" }, { text: b, y: 168, size: 34, font: "mono", weight: 700, fill: fill, tracking: "0.05em" }]);
      cap(k1, "SPENDING", "CUT", P.red); cap(k2, "TAXES", "RAISED", P.red);
      const m = C4.ministry(st, { parent: k1.art, x: 0, y: 70, scale: 0.56, floors: 8, shown: 8 });
      k1.place(tl, A(83.45), { from: "top", seed: 2 }); m.trim(tl, A(83.8), 3, 0.7);
      const pile = [2, 3, 4, 5].map((n, i) => { const o = C4.shell(k2.art, -99 + i * 66, 70, 1); for (let j = 0; j < n; j++) WG.draw(o.art, [{ rect: [-28, -22 - j * 24, 56, 22, 7], fill: j % 2 ? P.goldBright : P.gold }]); return o; });
      k2.place(tl, A(84.4), { from: "top", seed: 3 }); pile.forEach((o, i) => Kit.place(tl, o, A(84.62 + i * 0.13), { from: "top", dist: 40, dur: 0.22, seed: 5 + i }));
      // "It was too late" (85.9 – 87.1): the hourglass of 1860 drops its last grains
      Kit.exit(tl, A(85.75), [k1, k2], { style: "lift", stagger: 0.04, dur: 0.35 });
      const hc = C4.hourglassCard(st, { x: 1470, y: 440, w: 330, h: 420, text: "TOO LATE", hgSize: 240, level: 0.22 }); hc.place(tl, A(85.85), { from: "right", dur: 0.35 });
      const tx = [...hc.el.querySelectorAll("text")].find((t) => t.textContent.includes("LATE")); tl.fromTo(tx, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none" }, A(86.5));
      hc.hg.run(tl, A(85.9), 0.85, { to: 0 });
      // "In 1876, Peru defaulted" (87.3 – 90.0)
      Kit.exit(tl, A(87.15), [pardo, pc.el, hc], { style: "lift", stagger: 0.03, dur: 0.4 });
      Kit.setDate(tl, A(87.6), "PERU, 1876", st);
      g.moveTo(tl, A(87.2), { x: 960 }, 0.8, "power2.inOut");
      g.drain(tl, A(88.05), 1.0, { text: "0%", sub: "1876" });
      tl.set(g.parts.value, { attr: { "font-size": 76, fill: P.inkLight } }, A(88.8));
      g.stamp(tl, A(89.15));
      g.moveTo(tl, A(89.5), { scale: 1.04 }, 1.8, "sine.inOut");''')

# ---------------------------------------------------------------- 4c, paragraph 25
scene('c4i-bare', 91.4, 7.1, '''      // 4c, paragraph 25 (v9): centuries to pile up, about thirty years to dig out. The hourglass fills with centuries, flips, and empties fast.
      const st = Kit.stage(root, { theme: "navy", date: "THE CHINCHA ISLANDS", reasons: WG.reasons, active: 2, channel: "STORY OF EVERYTHING" });
      st.fadeIn(tl, 0, 0.5);
      const isl = WG.islands(st, { x: 960, y: 930, size: 1420, state: "revealed", flyColor: "flyer" });
      isl.gleam(tl, A(91.9), 2.4);
      const hc = C4.hourglassCard(st, { x: 960, y: 330, w: 250, h: 330, hgSize: 236, level: 0 }); hc.place(tl, A(92.2), { from: "top" });
      const a = C4.lab(st, [790, 344], "CENTURIES TO PILE UP", { size: 42, color: P.inkLight, halo: false, anchor: "end", weight: 700 }); Kit.enter(tl, a.el, A(92.85), "fadeUp");
      tl.fromTo(hc.wob, { rotation: 0 }, { rotation: 180, svgOrigin: "0 0", duration: 0.5, ease: "power2.inOut", immediateRender: false }, A(94.35));
      tl.fromTo(hc.wob, { rotation: 180 }, { rotation: 0, svgOrigin: "0 0", duration: 0.01, ease: "none", immediateRender: false }, A(94.87));
      hc.hg.run(tl, A(94.86), 0.01, { to: 1 }); hc.hg.run(tl, A(94.95), 1.9, { to: 0 });
      isl.fly(tl, A(94.6), 3.0); tl.fromTo(isl.parts.flyers, { y: 0, opacity: 1 }, { y: -330, opacity: 0, duration: 1.3, ease: "power1.in", immediateRender: false }, A(95.1));   // the birds leave for good
      isl.strip(tl, A(94.95), 1.9, { to: 0 });
      const b = C4.lab(st, [1130, 344], "≈30 YEARS TO DIG OUT", { size: 42, color: P.goldBright, halo: false, anchor: "start", weight: 700 }); Kit.enter(tl, b.el, A(96.25), "fadeUp");''')

# ---------------------------------------------------------------- 4c, paragraph 26: the Atacama part of the old crash scene, unchanged in time
s = RD(SRC + 'c4h-crash.html')
a = s.index("      // ---------------------------------------------------------------- 1. \"It was too late\""); b = s.index("      // ---------------------------------------------------------------- 4. the Atacama")
s = s[:a] + s[b:]
s = sub(s, [('const T0 = 155.9;', 'const T0 = 188.3;   // v9: only the Atacama part is left; the host starts at 98.0 (all times below − 90.3)'), ('const LEN = 53.05;', 'const LEN = 20.65;'),
 ('date: "PERU, 1875"', 'date: "EUROPE"'), ('st.fadeIn(tl, 0, 0.25);', 'st.fadeIn(tl, 0, 0.45);'),
 ('      tl.fromTo(andes, { opacity: 1 }, { opacity: 0, duration: 0.4, ease: "power2.inOut", immediateRender: false }, A(188.65));\n', ''),
 ('      tl.fromTo(chip.el, { opacity: 1 }, { opacity: 0, duration: 0.4, ease: "power2.inOut", immediateRender: false }, A(188.65));\n', ''),
 ('      Kit.setDate(tl, A(189.1), "EUROPE", st);\n', '')], 'c4h')
s = re.sub(r"      // 4c, paragraphs 33–35:.*?\n      // the white treasure borrowed away, then ", "      // 4c, paragraph 26 (v9): ", s, flags=re.S)
OUT['c4h-crash'] = s

# ---------------------------------------------------------------- mounts
i = RD(SRC + '../index.html')
m = [('c4a-spend', 0, 34.8), ('c4b-pardo', 34.3, 17.9), ('c4c-loans', 51.7, 16.9), ('c4e-fall', 68.1, 7.6), ('c4f-president', 75.2667, 16.7), ('c4i-bare', 91.4, 7.1), ('c4h-crash', 98.0, 20.65)]
rows = ''.join(f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {k+1}"></div>\n' for k, (n, a, d) in enumerate(m))
i, c = re.subn(r'(      <div id="c4\w-[^\n]*\n)+', lambda _: rows, i); assert c == 1, c
i, c = re.subn(r'data-duration="208\.9500"', 'data-duration="118.65"', i); assert c == 1, ('root', c)
i, c = re.subn(r'<!-- White Gold v7.*?-->', '<!-- White Gold v9, chapter c4 "The warning" (4a spending, 4b borrowing, 4c crash). 3560 frames at 30 fps. -->', i); print('comment replaced:', c)

# everything matched: write
for n, t in OUT.items(): WR(f'compositions/{n}.html', t)
WR('index.html', i)
os.makedirs('../dropped', exist_ok=True)
for f in ('c4d-andes', 'c4e-split', 'c4g-reform'):
    if os.path.exists(f'compositions/{f}.html'): os.replace(f'compositions/{f}.html', f'../dropped/{f}.html')
print(sorted(os.listdir('compositions')))
