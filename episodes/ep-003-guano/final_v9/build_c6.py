# White Gold v9 chapter 6: the cost scene cut to eight seconds; guards and dusk move 307 frames earlier. Run from build_v9/c6/proj; reads the untouched v8 project.
import re
SRC='../../../build_v8/c6/proj/'
RD=lambda p:open(p,encoding='utf8').read()
def WR(p,s): open(p,'w',encoding='utf8',newline='\n').write(s)
head=RD(SRC+'compositions/c6c-cost.html').partition('  <script>\n    (function () {\n')[0]
body='''  <script>
    (function () {
      const ID = "c6c-cost", S0 = 81.6, DUR = 8.8;
      // 6c, paragraph 40 (82.13 – 89.33, v9): the cost, on the same ledger page the last scene ended on. A full treasure chest and the white heap;
      // the chest empties on "empty treasury", the heap is scraped to rock on "scraped to bare stone". No diggers, no railway (owner's cuts).
      const sc = C6.scene(ID, S0, { theme: "cream", date: "PERU, 1876", active: 4 });
      const { tl, st, T } = sc; const P = WG.P;
      WG.backdrop(st, "ledger");
      st.fadeIn(tl, 0, 0.5);
      Kit.setReason(tl, T(81.75), -1);
      const L = (x, y, t, o) => WG.label(st.top, [x, y], t, Object.assign({ anchor: "middle", size: 44, weight: 700, haloColor: "bg" }, o || {}));
      const CX = 560, HX = 1330, BY = 800;

      // the treasury, full at first
      const chest = C6.cut(st, { x: CX, y: BY }, [
        { d: "M-224,-196 L-196,-338 L196,-338 L224,-196Z", fill: "#6B4426" }, { d: "M-190,-214 L-168,-318 L168,-318 L190,-214Z", fill: "#4A2E1A", flat: true },
        { d: "M-120,-338 L-134,-196 M120,-338 L134,-196", stroke: P.gold, sw: 14, flat: true }, { rect: [-222, -232, 444, 70, 4], fill: "#2A1C12" }]);
      const gold = C6.S ? C6.S("g", null, chest.art) : document.createElementNS("http://www.w3.org/2000/svg", "g"); if (!gold.parentNode) chest.art.appendChild(gold);
      const pile = [{ d: "M-206,-150 L-206,-206 C-150,-262 -70,-292 0,-290 C80,-292 156,-256 206,-206 L206,-150Z", fill: P.goldDeep || "#B9862F" }];
      for (let i = 0; i < 34; i++) { const u = Kit.hash2(7, i) * 2 - 1, v = Kit.hash2(19, i), top = -286 + 84 * u * u; pile.push({ circle: [u * 184, top + 16 + v * (-196 - top), 19], fill: i % 3 ? P.gold : (P.goldBright || P.gold), stroke: "#8C6520", sw: 2 }); }
      WG.draw(gold, pile);
      const front = C6.S ? C6.S("g", null, chest.art) : document.createElementNS("http://www.w3.org/2000/svg", "g"); if (!front.parentNode) chest.art.appendChild(front);
      WG.draw(front, [{ rect: [-232, -194, 464, 194, 6], fill: "#8A5A33" }, { d: "M-226,-130 L226,-130 M-226,-66 L226,-66", stroke: "#6B4426", sw: 4, flat: true },
        { rect: [-150, -194, 30, 194, 1], fill: P.gold }, { rect: [120, -194, 30, 194, 1], fill: P.gold }, { rect: [-30, -176, 60, 70, 5], fill: P.gold }, { circle: [0, -148, 9], fill: P.ink, flat: true }, { d: "M0,-146 L0,-122", stroke: P.ink, sw: 7, flat: true }]);
      const heap = WG.heap(st, { x: HX, y: BY, size: 660 });
      chest.place(tl, T(81.95), { from: "left", dist: 40 });
      heap.place(tl, T(82.2), { from: "right", dist: 40 });

      // "Count what Peru's white gold cost" (82.13 – 83.9)
      const lw = L(HX, BY + 74, "WHITE GOLD"); lw.in(tl, T(82.95)); heap.gleam(tl, T(82.95), 1.5);
      const lt = L(CX, BY + 74, "PERU'S TREASURY"); lt.in(tl, T(82.6));
      const lc = L(960, 250, "THE COST", { font: "serif", size: 84, color: P.red }); lc.in(tl, T(83.35), "pop");

      // "It left Peru an empty treasury" (84.6 – 86.6)
      tl.fromTo(gold, { y: 0 }, { y: 142, duration: 1.15, ease: "power1.in", immediateRender: false }, T(84.9));
      for (let i = 0; i < 14; i++) {
        const c = C6.cut(st, { x: 0, y: 0, paper: false }, [{ circle: [0, 0, 20], fill: i % 2 ? P.gold : (P.goldBright || P.gold), stroke: "#8C6520", sw: 2 }]), px = { v: 0 }, x0 = CX - 130 + 20 * i, t = 84.85 + i * 0.08, dx = -330 - 40 * Kit.hash2(3, i) * i / 6, up = 330 + 140 * Kit.hash2(5, i);
        c.el.setAttribute("opacity", 0); tl.set(c.el, { attr: { opacity: 1 } }, T(t)); tl.set(c.el, { attr: { opacity: 0 } }, T(t + 0.75));
        tl.fromTo(px, { v: 0 }, { v: 1, duration: 0.75, ease: "power1.out", immediateRender: false, onUpdate: () => c.el.setAttribute("transform", `translate(${(x0 + dx * px.v).toFixed(1)},${(BY - 270 - up * Math.sin(px.v * 1.9)).toFixed(1)}) scale(${(1 - 0.75 * px.v).toFixed(3)})`) }, T(t));
      }
      const le = L(CX, BY + 74, "EMPTY", { color: P.red }); Kit.exit(tl, T(85.5), [lt.el], { style: "lift", dur: 0.25 }); le.in(tl, T(85.75), "pop");

      // "and a mountain scraped to bare stone" (87.2 – 89.3)
      const rock = C6.cut(st, { x: HX, y: BY }, [{ d: "M-300,4 L-246,-46 L-158,-62 L-92,-106 L12,-90 L78,-118 L168,-68 L246,-54 L300,4Z", fill: P.rockDark }, { d: "M-92,-106 L-54,-48 L12,-90 M78,-118 L102,-56 L168,-68", stroke: P.ink2, sw: 3, flat: true }]);
      heap.el.parentNode.insertBefore(rock.el, heap.el);
      tl.fromTo(rock.el, { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: true }, T(87.6));
      heap.shrink(tl, T(87.5), 1.0, { to: 0 });
      Kit.exit(tl, T(88.05), [lw.el], { style: "lift", dur: 0.25 });
      const lb = L(HX, BY + 74, "BARE STONE", { color: P.red }); lb.in(tl, T(88.35), "pop");
      WG.push(tl, WG.world(st), T(82.3), 7.4, { scale: 1.03 });
      C6.finish(sc, ID, DUR);
    })();
  </script>
</template>
'''
WR('compositions/c6c-cost.html',head+body)
i=RD(SRC+'index.html')
def r(a,b):
    global i
    assert i.count(a)==1,(a,i.count(a)); i=i.replace(a,b)
r('data-start="81.6" data-duration="19.0"','data-start="81.6" data-duration="8.8"')
r('data-start="100.1" data-duration="20.0"','data-start="89.8667" data-duration="20.0"')
r('data-start="119.6" data-duration="29.45"','data-start="109.3667" data-duration="29.45"')
r('data-start="0" data-duration="149.0500"','data-start="0" data-duration="138.8167"')
i=re.sub(r'<!-- White Gold v7.*?-->','<!-- White Gold v9, chapter c6 "The other treasure" (4165 frames). c6c-guards and c6c-dusk keep their v8 clocks; their hosts start 307 frames earlier. -->',i)
WR('index.html',i)
