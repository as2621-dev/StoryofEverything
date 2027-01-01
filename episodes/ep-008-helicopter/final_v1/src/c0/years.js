// p3: five hundred years between a sheet of paper and a helicopter on Mars: how do we get from one to the other?
const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), L = GPS.half(G0, -30, 960, "right"), R = GPS.half(G0, 960, 1950, "none"); H8.desk(S("g", { transform: "translate(480,540)" }, L.in)); const sg = S("g", null, L.in); H8.sheet(sg, 640, 800, "years"); V4.pic(sg, "ink-screw", { h: 640 });
PLACE.mars(st, R.in, { x0: 940, x1: 1960, y: 660, seed: "yr" }); const sh = H8.shade(R.in, { color: "#4A1F12" }), m = H8.machine(R.in, "marsheli", { w: 400, ax: 0.518, ay: 0.98 }); G0.appendChild(L.g);
const t5 = W(3, "more than five"), tH = W(3, "how do we"), tP = W(3, "this sheet"), tM = W(3, "helicopter on mars"), P = V4.path((() => { const a = []; for (let i = 0; i <= 40; i++) { const u = i / 40; a.push([mix(610, 1290, u), 800 + 105 * Math.sin(Math.PI * u) + 26 * Math.sin(u * 9)]); } return a; })());
const ln = S("path", { stroke: C.red, "stroke-width": 15, "stroke-dasharray": "2 34", "stroke-linecap": "round", fill: "none" }, G0), qm = V4.txt(G0, "?", { size: 250, fill: C.red, halo: "#F4EFE2", hw: 26 }), tg = V4.tag(G0, "more than 500 years", { size: 76 });
sc.on((t) => {
  const a = 1 + 0.045 * Math.sin(Math.PI * seg(t, tP - 0.1, tP + 0.7, E.lin)), up = 95 * seg(t, tM, tM + 1.1, E.io2); V4.xf(sg, 480, 545, { s: a, r: -2.5 }); const y = 850 - up + 7 * Math.sin(t * 1.5); sh.at(1450, 858, 160 * (1 - up / 330), 0.3, 22); m.at(1450, y, { s: 1.2, r: 0.7 * Math.sin(t * 1.2) }).paint(t * 2.7, { v: 2.7 });
  const l = land(t, t5 - 0.05); tg.at(960, 118, { s: l.s, o: l.o }); const u = seg(t, tH + 0.1, tM + 0.35, E.io2); ln.setAttribute("d", P.part(0, P.L * u) || "M-99,-99"); const q = land(t, tH - 0.02); qm.at(960, 640, { s: q.s, o: q.o, r: 4 * Math.sin(t * 2) });
}, -1, B + 1);
sc.done();
