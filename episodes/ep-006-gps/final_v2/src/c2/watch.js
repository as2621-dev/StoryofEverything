// p18: from the first sea clock to the fourth, drawn to the same scale; it looks like a big pocket watch
const sc = GPS.open(PART, { date: "1735", theme: "navy" }), G0 = sc.world(-1, B + 1), t4 = W(18, "fourth"), t59 = W(18, "1759"), tB = W(18, "a big pocket"), CB = GPS.cabin(G0, { wx: -4000, floor: 1010 }), R = S("g", null, G0), pap = (c) => Kit.paperFill(sc.st.svg, c);
S("rect", { x: -400, y: 850, width: 2800, height: 44, fill: pap("#8E6540"), filter: Kit.filter(sc.st.svg, "lift") }, R); S("rect", { x: -400, y: 894, width: 2800, height: 500, fill: pap("#6F4C2F") }, R); S("path", { d: "M-400,960 H2400 M-400,1030 H2400", stroke: "#54391F", "stroke-width": 5 }, R);
const h1 = GPS.h1(R, 900), CU = S("g", null, R); V4.draw(CU, [{ d: "M-128,0 C-150,-26 -140,-52 -112,-54 H112 C140,-52 150,-26 128,0 Z", fill: "#A5392B" }, { d: "M-112,-54 C-60,-38 60,-38 112,-54 C60,-62 -60,-62 -112,-54 Z", fill: "#C2543F", flat: true }]); const wa = GPS.watch(CU, 78), cam = V4.cam([[CB.g, 0.35], [R, 1]]), wrap = S("g", null, G0); G0.insertBefore(wrap, CB.g); wrap.appendChild(CB.g);
sc.date(t59, "1759");
sc.on((t) => {
  CB.roll(0, t); const l = land(t, t4 - 0.05, 0.5), z = seg(t, tB - 0.9, tB + 0.6, E.io2), s = mix(1.02, 3.15, z); h1.at(700, 852).paint(t, 640 + t); xf_(CU, 1440, 852, l); wa.at(0, -50 - 78 * 1.02).set(608 + t / 4, t); const c = { x: mix(mix(730, 960, seg(t, t4 - 1.1, t4 + 0.1, E.io2)), 1440, z), y: mix(540, 722, z), s: s }; R.setAttribute("transform", `translate(960,540) scale(${s.toFixed(4)}) translate(${f2(-c.x)},${f2(-c.y)})`); wrap.setAttribute("transform", `translate(960,540) scale(${(1 + (s - 1) * 0.3).toFixed(4)}) translate(${f2(-960 - (c.x - 960) * 0.35)},${f2(-540 - (c.y - 540) * 0.35)})`);
}, -1, B + 1);
function xf_(g, x, y, l) { V4.xf(g, x, y, { s: l.s, o: l.o }); }
sc.done();
