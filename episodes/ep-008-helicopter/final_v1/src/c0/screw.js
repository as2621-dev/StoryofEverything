// p0: "What if something tilted went round and round": the tilted strip goes round and leaves its way behind it, and that is a screw. Beside it a screw goes into wood
const sc = COLD.open(PART), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.plain(st, G0, { c: "#EBDDBE" }); S("rect", { x: -200, y: 868, width: 2320, height: 400, fill: H8.paper(G0, "#A9774C") }, G0); S("rect", { x: -200, y: 868, width: 2320, height: 14, fill: "#BE8B5C" }, G0);
const t1 = W(0, "something tilted"), t2 = W(0, "went round"), t3 = W(0, "and round"), t4 = W(0, "like a screw"), t5 = W(0, "into wood"), X = 610, sh = H8.shade(G0), sw = H8.screw(G0, { R: 330, y0: 178, y1: -470, w: 13, N: 1.9 }), ar = H8.bow(G0, H8.arc(X, 775, 330, 168, 24, 0.24), { w: 16 }), sm = H8.shade(G0), wd = H8.woodscrew(G0, 400, { w: 640, d: 330 });
const tn = H8.turns([[t4 - 0.3, 0], [t4 + 0.5, 0.5], [B, 0.55]]), tw = H8.turns([[t4 - 0.1, 0], [t4 + 0.3, 1.5], [B, 1.6]]);
sc.on((t) => {
  const u = track(t, [[t2 - 0.15, 0.004], [t3, 0.3, E.in2], [t4 + 0.05, 1, E.out2]]), l = land(t, t1 - 0.25), d = seg(t, t4 - 0.5, t4 - 0.05, E.out3); sh.at(X, 880, 200, 0.2, 22);
  sw.at(X, 690, { o: seg(t, A, A + 0.1) }).paint(tn(t), { upto: u * l.o, head: u < 0.985 && l.o > 0 }); ar.draw(seg(t, t2 - 0.1, t2 + 0.7, E.io2), 1 - 0 * t);
  sm.at(mix(2500, 1400, d), 872, 350, 0.2, 24); wd.at(mix(2500, 1400, d), 545).paint(tw(t));
}, -1, B + 1);
sc.done();
