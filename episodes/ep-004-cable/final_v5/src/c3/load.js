// c3 "load" (paragraph 20, its question): two thousand miles of cable on the quay, and one ship. New times.
const { C, E, S, f2, seg, win, track, mix, clamp, land } = V4;
const T0 = 49.62, LEN = 3.48, sc = V4.scene("load", LEN, { t0: T0, date: "", active: 2 }), st = sc.st, top = sc.top;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
const W = S("g", null, top); rect(W, -300, -300, 2520, 1700, "#E7DEC8"); S("circle", { cx: 1060, cy: 250, r: 140, fill: paper("#F1DCA2"), opacity: 0.9 }, W);
const blow = V4.clouds(W, [[1, 60, 60, 600, 12], [2, 1240, 110, 520, 10], [4, 820, 330, 330, 9]]);
const back = V4.sea(W, { x0: -200, x1: 2120, y: 716, rows: 1, wl: 130, amp: 8, to: 900, colors: [C.sea[0]] }), ship = V4.pic(W, "steamer", { w: 640, ay: 0.95 }), front = V4.sea(W, { x0: -200, x1: 2120, y: 752, rows: 4, step: 78, wl: 150, amp: 10, to: 1400, colors: [C.sea[1], C.sea[2], C.sea[3], C.sea[4]] });
// the quay
const QY = 868, QX = 1090; V4.draw(W, [{ d: "M-200," + QY + " H" + QX + " V1300 H-200 Z", fill: "#A89C85" }, { d: "M-200," + (QY + 96) + " H" + QX + " M-200," + (QY + 172) + " H" + QX, stroke: "#8D8069", sw: 5, flat: true }, { d: [0, 1, 2, 3, 4, 5].map((i) => "M" + (60 + i * 190) + "," + (QY + 34) + " V" + (QY + 96) + " M" + (-30 + i * 190) + "," + (QY + 96) + " V" + (QY + 172)).join(" "), stroke: "#8D8069", sw: 5, flat: true }, { d: "M-200," + (QY - 6) + " H" + (QX + 18) + " V" + (QY + 34) + " H-200 Z", fill: "#C6BCA5" }, { d: "M" + (QX - 92) + "," + (QY - 6) + " v-44 h-14 v-20 h56 v20 h-14 v44 Z", fill: "#4A4F54" }]);
// the drum: cable wound round a wooden hub, held by wooden spokes
const R = 312, D = S("g", null, W), P = [{ circle: [0, 0, R - 14], fill: "#7D848A" }]; for (let r = R - 34; r > 128; r -= 19) P.push({ circle: [0, 0, r], stroke: r % 2 ? "#5B6268" : "#A9B0B4", sw: 6, flat: true }); V4.draw(D, P);
for (let i = 0; i < 6; i++) { const g = S("g", { transform: "rotate(" + i * 30 + ")" }, D); V4.draw(g, [{ d: V4.rr(-19, -R, 38, 2 * R, 9), fill: i % 2 ? "#A2774A" : "#94693E" }]); } V4.draw(D, [{ circle: [0, 0, R], stroke: "#8A6238", sw: 26 }, { circle: [0, 0, 118], fill: "#A2774A" }, { circle: [0, 0, 34], fill: "#5E656B" }, { circle: [0, 0, 14], fill: "#2B2620", flat: true }]);
const t2 = V4.tag(top, "2,000 miles", { size: 84, color: C.red }), q = V4.txt(top, "?", { size: 330, fill: C.red, halo: "#FFF9EA", hw: 16 });
sc.on((t) => {
  blow(t); back.paint(t); front.paint(t); ship.at(1500, 760 + 5 * Math.sin(t * 1.5), { r: 0.9 * Math.sin(t * 1.2 + 0.6) });
  const u = E.out2(clamp((t - 49.72) / 1.0, 0, 1)), x = mix(-160, 700, u) - 12 * Math.sin(Math.PI * clamp((t - 50.72) / 0.36, 0, 1)); D.setAttribute("transform", "translate(" + f2(x) + "," + (QY - 6 - R) + ") rotate(" + f2((x - 700) / R * 57.3 + 9) + ")");
  const a = land(t, 50.78), b = land(t, 51.2); t2.at(700, QY - R - 6, { s: a.s, o: a.o }); q.at(1500, 398, { s: b.s, o: b.o });
});
V4.wipe(sc);
sc.done();
