// p53: the first picture comes in, line by line: the ground of Mars and on it a small shadow
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); V4.pic(G, "pl-waiting", { w: 1920 }).at(960, 540);
const t1 = W(53, "the first picture"), t2 = W(53, "came in"), te = WE(53, "came in"), t3 = W(53, "it showed"), t4 = W(53, "small shadow"), PW = 658, PH = 440, PX = 1454, PY = 344, gl = V4.glow(G, "teal", 420), id = "fp-" + st.ctx.id, rc = S("rect", { x: PX - PW / 2, y: PY - PH / 2, width: PW, height: 1 }, S("clipPath", { id }, st.ctx.defs)), im = V4.pic(S("g", { "clip-path": `url(#${id})` }, G), "firstshot", { w: PW }), ln = S("rect", { x: PX - PW / 2, width: PW, height: 5, fill: "#EAF6F8" }, G), rg = H8.ring(G, 142, { w: 9 }), g1 = V4.tag(G, "a shadow", { size: 38, color: C.red });
im.at(PX, PY);
sc.on((t) => {
  const c = track(t, [[A, [1180, 460, 1.3]], [t1 + 0.1, [1440, 372, 1.62], E.io2], [te + 0.5, [1454, 360, 1.7], E.lin], [t4 - 0.5, [1454, 350, 1.76], E.lin], [t4 + 0.35, [1448, 334, 2.25], E.io2], [B, [1448, 334, 2.3], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); const N = 26, u = seg(t, t1, te + 0.35, E.lin), h = PH * Math.floor(u * N) / N; rc.setAttribute("height", f2(Math.max(0.01, h))); ln.setAttribute("y", f2(PY - PH / 2 + h - 3)); V4.op(ln, u > 0.01 && u < 0.99 ? 0.9 : 0); gl.at(PX, PY, 0.25 * u, 1);
  rg.draw(seg(t, t4 - 0.05, t4 + 0.45, E.io2)).at(1446, 322); const l = land(t, t4 + 0.2); g1.at(1600, 480, { s: l.s, o: l.o });
}, -1, B + 1);
sc.done();
