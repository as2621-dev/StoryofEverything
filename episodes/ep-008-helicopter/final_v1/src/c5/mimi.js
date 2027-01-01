// p48: MiMi Aung leads the team that has to solve this (drawn after the team photo of December 2018)
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1), G = S("g", null, G0), cam = V4.cam([[G, 1]]); PLACE.plain(st, G, { c: "#DDE3DC" }); S("rect", { x: -500, y: 935, width: 2920, height: 700, fill: H8.paper(G, "#B9A88A"), filter: H8.lift(G) }, G); S("path", { d: "M-500,935 H2420", stroke: "#8F8068", "stroke-width": 7 }, G);
// the wall: a window with trees and a picture of Mars
const wi = GPS.frame(G, 330, 380, { b: 16 }); PLACE.sky(st, wi.in, "#EEF0DF", [["#CFE2E4", 10, 0.4], ["#B1D2DC", -90, 1.7]], { x0: -200, x1: 200, top: -230 }); PLACE.hill(wi.in, { x0: -200, x1: 200 }, 90, 26, "#A9BFA6", 1.2); PLACE.hill(wi.in, { x0: -200, x1: 200 }, 140, 14, "#8FA868", 3); wi.at(130, 330);
const t1 = W(48, "mimi aung"), t2 = W(48, "led the"), t3 = W(48, "solve this"), Y = 1006, sh = [0, 1].map(() => H8.shade(G)), fv = V4.pic(G, "mimi-five", { h: 800, ax: 0.5, ay: 0.985, shadow: true }), mm = V4.pic(G, "mimi-lead", { h: 774, ax: 0.5, ay: 0.99, shadow: true }), g1 = V4.tag(G, "MiMi Aung", { size: 76, color: C.red }), pr = FAR.disc(G, 158, "#CFE0E4"), jy = FAR.stick(pr.in, 340), no = GPS.cross(G, 74);
sc.on((t) => {
  const c = track(t, [[A, [600, 412, 1.6]], [t2 - 0.12, [606, 414, 1.64], E.lin], [t2 + 0.55, [960, 540, 1.0], E.io2], [B, [965, 540, 1.04], E.lin]]); cam({ x: c[0], y: c[1], s: c[2] }); sh[0].at(560, Y, 170, 0.22, 16); sh[1].at(1230, Y, 330, 0.2, 18); mm.at(560, Y + 2, { sy: 1 + 0.003 * Math.sin(t * 2.1) }); fv.at(1230, Y - 4, { sy: 1 + 0.003 * Math.sin(t * 1.8 + 1) });
  const l = land(t, t1); g1.at(560, 160, { s: l.s, o: l.o }); const b = land(t, t3 - 0.15); pr.at(1690, 330, { s: b.s, o: b.o }); jy.at(-176, 108).paint(3 * Math.sin(t * 4.4)); no.at(1690, 330, { u: seg(t, t3 + 0.12, t3 + 0.5) });
}, -1, B + 1);
sc.done();
