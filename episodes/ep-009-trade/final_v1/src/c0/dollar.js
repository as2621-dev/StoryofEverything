// p1: NASA has ordered dust from the Moon, for one dollar. The jar is still empty
const sc = COLD.open(PART, { date: "TODAY", theme: "navy" }), CAM = sc.world(-1, B + 1); S("rect", { x: -200, y: -200, width: 2400, height: 1500, fill: TR.paper(CAM, "#101B2A") }, CAM); const s1 = V4.stars(CAM, "do1", 190, [0, 0, 1920, 760]), gl = V4.globe(CAM, { r: 130, x: 1470, y: 640 }), ML = TR.moonland(CAM, 720, { free: [960, 330], seed: "do" });
const tD = W(1, "one dollar"), tN = W(1, "but so far"), J = S("g", null, CAM), jar = COLD.jar(J, 300, 420, "#B9D3DC"), tg = V4.tag(CAM, "1 little heap of Moon dust", { size: 66 }), T2 = S("g", null, CAM), d1 = V4.tag(T2, "$1.00", { size: 150, color: C.red }), hp = S("path", { d: "M-150,0 Q-90,-54 -30,-66 Q10,-96 50,-64 Q110,-48 150,0 Z", fill: TR.paper(CAM, "#8F8E89"), filter: TR.lift(CAM) }, CAM);
const HE = S("g", null, CAM); HE.appendChild(hp);
sc.on((t) => {
  TR.push(CAM, t, A, B, 1, 1.05, 960, 760); s1(t); gl.look(20 + 5 * (t - A), 12, 130, 1470, 640 - 330 * seg(t, A, B + 1, E.sine)); const a = land(t, W(1, "ordered") - 0.05), b = land(t, tD - 0.05), u = seg(t, tN - 0.1, tN + 0.5, E.io2);
  tg.at(960, 300 - 40 * u, { s: a.s, o: a.o * (1 - u) }); d1.at(0, 0); V4.xf(T2, 960, 480 - 40 * u, { s: b.s, o: b.o * (1 - u), r: -4 }); const c = land(t, W(1, "dust") - 0.05); V4.xf(HE, 960, 900, { s: c.s, o: c.o * (1 - u) }); jar.fill && jar.fill(0, t); V4.xf(J, 960, 940, { s: 0.6 + 0.4 * E.back(clamp((t - tN) / 0.45, 0, 1)), o: t > tN ? 1 : 0 });
}, -1, B + 1);
sc.done();
