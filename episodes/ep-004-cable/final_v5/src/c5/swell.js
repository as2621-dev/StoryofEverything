// c5 "swell" (new times 51.6-62.5): the ocean picture of chapter 3 again. In the old cable a sharp tap comes out as a slow swell; then the cable is a thread of
// glass, a flash comes out as the same flash, and flash after flash crosses the whole ocean in a blink.
const { C, E, S, f2, seg, win, track, spline, mix, clamp, land } = V4;
const T0 = 51.6, LEN = 10.9, sc = V4.scene("swell", LEN, { t0: T0, date: " ", active: 3 }), st = sc.st;
const paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c) => S("rect", { x, y, width: w, height: h, fill: paper(c) }, p);
V4.wipe(sc);
const O = sc.world(T0, T0 + LEN + 0.1), hS = S("g", null, O), hC = S("g", null, O), hW = S("g", null, O), UI = S("g", null, O); rect(hS, -600, -900, 3120, 3000, "#E9DEC2"); S("circle", { cx: 1330, cy: 250, r: 150, fill: paper("#F3D98F") }, hS);
const cl = V4.clouds(hC, [[1, -700, -10, 620, -9], [2, 100, -110, 560, -8], [3, 900, 20, 540, -7], [4, 1700, -60, 420, -8], [1, 2400, 30, 600, -9]]), A = ATL(st, hW), R = A.cable, cam = V4.cam([[hS, 0.02, 0.04], [hC, 0.12, 0.4, 0.2], [hW, 1]]);
V4.wire(hW, R, [["#1F2A33", 31], ["#8B9196", 21], ["#C3C9CC", 6.2]]); const glass = V4.wire(hW, R, [["#12343A", 46], ["#4FC3B1", 33], ["#E4FFFA", 13]]), gh = V4.glow(hW, "teal", 330);
const bul = [["#FFB46E", 2.1, 0.34], ["#F0954A", 1.15, 1], ["#FFE9C6", 0.5, 1]].map(([c, k, o]) => { const p = S("path", { fill: c }, hW); p.__k = k; p.__o = o; return p; }), hg = V4.glow(hW, "copper", 300), tapR = V4.rings(hW, C.copper, 3), flR = V4.rings(hW, "#2FB3A0", 3), inR = V4.rings(hW, "#2FB3A0", 3);
const FL = [0, 1, 2, 3, 4, 5].map(() => [V4.glow(hW, "teal", 520), V4.wire(hW, R, [["#8FF0DE", 96, 0.6], ["#FFFFFF", 50]]), V4.glow(hW, "white", 210)]);
const card = (x, title) => { const g = S("g", null, UI); S("rect", { x: -176, y: -182, width: 352, height: 364, rx: 6, fill: paper("#F6F1E3"), filter: Kit.filter(st.svg, "lift") }, g); S("path", { d: "M-140,96 H142 M-140,96 V-96", stroke: "#8D8778", "stroke-width": 5, fill: "none", "stroke-linecap": "round" }, g); V4.txt(g, title, { y: 156, size: title.length > 9 ? 42 : 48 }); V4.xf(g, x, 712, {}); return g; };
const line = (g, col, fill) => { const area = S("path", { fill, opacity: 0.4 }, g), ln = S("path", { fill: "none", stroke: col, "stroke-width": 10, "stroke-linejoin": "round", "stroke-linecap": "round" }, g); return (f, u, o) => { let d = "", x = -136; const xe = mix(-136, 136, u); if (u > 0) for (; x <= xe; x += 4) d += (d ? "L" : "M") + f2(x) + "," + f2(96 - 176 * f((x + 136) / 272)); ln.setAttribute("d", d || "M0,0"); V4.op(ln, d ? o : 0); area.setAttribute("d", d ? d + " L" + f2(x - 4) + ",96 L-136,96 Z" : "M0,0"); V4.op(area, d ? 0.4 * o : 0); }; };
const cI = card(1712, "Ireland"), cN = card(208, "Newfoundland"), i1 = line(cI, C.copper, "#F0A45C"), n1 = line(cN, C.copper, "#F0A45C"), i2 = line(cI, "#1F9C8B", "#5FD3C2"), n2 = line(cN, "#1F9C8B", "#5FD3C2"), sharp = (u) => Math.exp(-Math.pow((u - 0.3) / 0.045, 2)), swell = (u) => 0.27 * Math.exp(-Math.pow((u - 0.62) / 0.24, 2));
const tO = V4.tag(UI, "The old cable", { size: 84 }), tG = V4.tag(UI, "A thread of glass", { size: 84, color: "#0E6B60" }), tS = V4.tag(UI, "Speed of light", { size: 104, color: "#0E6B60" });
sc.on((t) => {
  cam({ x: 0, y: 1006, s: 0.306 * (1 + 0.0035 * (t - T0)) }); cl(t); A.paint(t);
  // the old cable: the bulge is short and fat in Ireland, long and flat in Newfoundland
  i1(sharp, seg(t, 53.32, 53.66, E.lin), 1 - 0.78 * seg(t, 55.95, 56.25)); n1(swell, seg(t, 54.35, 55.5, E.lin), 1 - 0.68 * seg(t, 55.95, 56.25)); tapR(t, 53.4, A.pI[0], A.pI[1], 420);
  const go = seg(t, 53.42, 55.4), s0 = mix(R.L, -500, go), wd = E.out2(go), w = mix(75, 1050, wd), h = mix(92, 27, wd), Q = []; for (let i = 0; i <= 96; i++) { const s = clamp(s0 + (i / 48 - 1) * w * 2.4, 0, R.L), p = R.atL(s), q = R.atL(Math.min(R.L, s + 7)), o = R.atL(Math.max(0, s - 7)), dx = q[0] - o[0], dy = q[1] - o[1], l = Math.hypot(dx, dy) || 1; Q.push([p, dy / l, -dx / l, h * Math.exp(-Math.pow((s - s0) / w, 2))]); }
  const lit = seg(t, 53.4, 53.54) * (1 - seg(t, 55.45, 55.85)); bul.forEach((q) => { const L = Q.map(([p, nx, ny, k]) => [p[0] + nx * k * q.__k, p[1] + ny * k * q.__k]), M = Q.map(([p, nx, ny, k]) => [p[0] - nx * k * q.__k, p[1] - ny * k * q.__k]).reverse(); q.setAttribute("d", V4.toD(L.concat(M)) + " Z"); V4.op(q, q.__o * lit); }); const p = R.atL(clamp(s0, 0, R.L)); hg.at(p[0], p[1], lit * (1 - seg(go, 0.12, 0.62)), 0.85);
  // the thread of glass takes its place
  const g = seg(t, 55.62, 56.2, E.io2), a = R.L * (1 - g), e = R.atL(a); glass.draw(a, R.L); glass.o(g > 0 ? 1 : 0); gh.at(e[0], e[1], g > 0 && g < 1 ? 0.9 : 0);
  // one flash, then one after the other
  i2(sharp, seg(t, 56.34, 56.56, E.lin), 1); n2(sharp, seg(t, 57.36, 57.62, E.lin), 1); flR(t, 56.36, A.pI[0], A.pI[1], 420);
  const T = [57.1, 59.05, 59.5, 59.95, 60.4, 60.85]; FL.forEach(([g1, w1, g2], i) => { const t0 = T[i], u = i ? ((t - t0) % 2.25 + 2.25) % 2.25 : t - t0, on = i ? t >= t0 : t >= t0 && u < 0.4, v = clamp(u / 0.26, 0, 1), s = R.L * (1 - v), q = R.atL(s), k = on && u >= 0 && u < 0.26 ? 1 : 0; g1.at(q[0], q[1], k, 1); g2.at(q[0], q[1], k, 1); w1.draw(s - 130, s + 130); w1.o(k); });
  { const u = (t - 56.36) / 0.75, k = t > 56.36 && t < 57.1 ? 0.75 + 0.25 * Math.sin(t * 26) : 0; if (k > 0) { FL[0][0].at(A.pI[0], A.pI[1], k, 0.8); FL[0][2].at(A.pI[0], A.pI[1], k, 1); } }
  inR(t, 57.36, A.pN[0], A.pN[1], 420);
  const l1 = land(t, 52.16), l2 = land(t, 55.98), l3 = land(t, 60.46), o1 = 1 - seg(t, 55.6, 55.85); tO.at(960, 236, { s: l1.s, o: l1.o * o1 }); tG.at(960, 236, { s: l2.s, o: l2.o * (1 - seg(t, 60.2, 60.42)) }); tS.at(960, 236, { s: l3.s, o: l3.o });
}, T0, T0 + LEN + 0.1);
sc.done();
