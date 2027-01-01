const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.dunes(st, G0);
const sw = H8.screw(G0, { R: 230, y0: 70 }), ft = H8.foot(G0, 170), sm = H8.screw(G0, { R: 120, y0: 40, w: 5 }), ty = H8.toy(G0, 420), tb = H8.toy(G0, 200);
const bx = H8.box(G0, 260, 260, 24, { seed: "b1" }), ar = H8.air(G0, { x: 1760, w: 190, y0: 1010, y1: 90, n: 120, r: 7 });
const rg = H8.ring(G0, 70).at(1220, 200), tk = H8.tick(G0, 50).at(1220, 200), dst = H8.dust(G0, {}), ws = H8.wash(G0, {}), bw = H8.bow(G0, H8.arc(1240, 780, 130, -200, 60, 0.4));
sc.on((t) => { const tt = (t - A) * 0.5; ft.at(420, 640); sw.at(420, 640 - 90).paint(tt); sm.at(900, 480).paint(tt * 1.3); ty.at(780, 780, { r: 8 }).paint(tt, { v: 1 }); tb.at(1020, 800, { r: -6 }).paint(tt * 3, { v: 2.6 }); bx.at(1420, 330).paint(t, 6 + 3 * (t - A)); ar.paint(t, 1); rg.draw(seg(t, A, A + 2)); tk.draw(seg(t, A + 2, A + 3)); dst.paint(t, 1420, 900, 260, 0.9); ws.paint(t, 1420, 560, 160, 220, 0.8); bw.draw(seg(t, A, A + 2)); }, -1, B + 1);
sc.done();
