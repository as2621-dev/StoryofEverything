// p21: a radio signal goes out over the sea. How far has it come?
const sc = GPS.open(PART, { date: "" }), G0 = sc.world(-1, B + 1), tS = W(22, "a radio signal"), tF = W(22, "how far"), tC = W(22, "it has come"); GPS.sky(G0, "dawn"); const cl = V4.clouds(G0, [[3, 900, 250, 620, 6], [2, 1650, 330, 560, 5]]);
const s0 = V4.sea(G0, { x0: -200, x1: 2120, y: 772, rows: 1, wl: 130, amp: 7, to: 1500 }), ship = GPS.steamer(G0, 470), s1 = V4.sea(G0, { x0: -200, x1: 2120, y: 802, rows: 5, wl: 150, amp: 8, step: 48, to: 1500, colors: C.sea.slice(1) }), CO = V4.strip(G0, "coast-newfoundland", { w: 1150, x: -190, y: 400 }), ma = GPS.mastR(G0, 440), rad = V4.radio(G0, { n: 9, w: 10, speed: 430, gap: 150, spread: 0.3, color: "#1F8A86" }), dm = GPS.dim(G0, { w: 9, tick: 24 }), tg = V4.tag(G0, "how far?", { size: 72, color: C.red });
sc.on((t) => {
  cl(t); s0.paint(t); s1.paint(t); const Y = 778 + 3 * Math.sin(t * 1.1); ship.at(1510, Y, { r: 0.7 * Math.sin(t * 0.8) }); ma.at(330, 726); rad.paint(t, 330, 250, 1600, Y - 190, seg(t, tS - 0.1, tS + 0.2), clamp((t - tS + 0.1) / 1.5, 0, 1)); const u = seg(t, tF - 0.15, tC + 0.35, E.io2), l = land(t, tF + 0.1); dm.paint(330, 900, 1510, 900, u); tg.at(920, 900, { s: l.s, o: l.o });
}, -1, B + 1);
CO.g.setAttribute("opacity", 1); sc.done();
