// p27, cut v3 (note of 2026-12-28), shot 40. "In October 1957": a rocket stands ready on the steppe in the evening. "the Soviet Union": its flag goes up. "put the first satellite": the rocket lifts off, a round window shows what it carries.
// "into space": the sky turns dark and the edge of the Earth comes into view. "It was called Sputnik": the small ball flies free, its four antennas open, the name lands beside a small flag. "beeped": beep, beep
const sc = GPS.open(PART, { date: "", active: 3, theme: "navy" }), st = sc.st, G0 = sc.world(-1, B + 1), pap = (c) => Kit.paperFill(st.svg, c), lift = Kit.filter(st.svg, "lift"), D2 = Math.PI / 180;
const tO = W(28, "october"), tU = W(28, "soviet"), tP = W(28, "put the"), tF = W(28, "the first"), tS = W(28, "into space"), tI = W(28, "it was"), tN = W(28, "sputnik"), tB = W(28, "beeped"), tL = tP - 0.02, tC = tS + 0.85;
// ---- the sky: the evening, then space
GPS.sky(G0, "dusk"); const SP = S("g", null, G0); GPS.sky(SP, "space"); const s1 = V4.stars(SP, "sp-a", 340, [0, 0, 1920, 1080]), s2 = SPACE.bigStars(SP, "sp-b", 14, [60, 150, 1860, 520]);
const CL = [[1, 330, 190, 430], [3, 930, 120, 330], [2, 1640, 330, 460], [4, 820, -210, 380], [1, 1560, -330, 480]].map(([n, x, y, w]) => [V4.pic(G0, "cloud" + n, { w }), x, y]);
// ---- the steppe with the pad and the flag; it sinks out of the picture as the rocket climbs
const GR = S("g", null, G0); [["M-100,790 C180,752 420,772 700,784 S1200,744 1500,772 S1900,752 2020,780 V2000 H-100 Z", "#7D6B58"], ["M-100,838 Q500,812 1000,828 T2020,822 V2000 H-100 Z", "#8D7A50"], ["M-100,902 Q600,876 1100,888 T2020,886 V2000 H-100 Z", "#6E6540"], ["M-100,1010 Q500,976 1000,990 T2020,984 V2000 H-100 Z", "#575335"]].forEach(([d, f]) => S("path", { d, fill: pap(f), filter: lift }, GR));
const rg = Kit.rng("steppe"); let tuf = ""; for (let i = 0; i < 90; i++) { const x = rg() * 1960 - 20, y = 850 + 220 * rg(), h = 9 + (y - 850) * 0.07; if (Math.abs(x - 1290) < 330 && y < 950) continue; tuf += `M${f2(x)},${f2(y)} l${f2(-h * 0.5)},${f2(-h)} M${f2(x)},${f2(y)} l${f2(h * 0.1)},${f2(-h * 1.3)} M${f2(x)},${f2(y)} l${f2(h * 0.6)},${f2(-h * 0.9)} `; } S("path", { d: tuf, stroke: "#B7A56A", "stroke-width": 3, "stroke-linecap": "round", fill: "none", opacity: 0.6 }, GR);
const XR = 1290, YP = 880; V4.draw(GR, [{ d: V4.rr(XR - 250, YP - 4, 500, 46, 6), fill: "#8A9296" }, { d: V4.rr(XR - 96, YP - 4, 192, 46, 0), fill: "#3B4247", flat: true }, { d: V4.rr(XR - 262, YP - 12, 524, 18, 5), fill: "#A9B0B2" }]);
const arm = (s) => { const g = S("g", null, GR), n = 6, L = 268; let d = `M0,0 L${s * 34},${-L} M${s * -46},0 L${s * 8},${-L} `; for (let i = 0; i < n; i++) { const u = i / n, v = (i + 1) / n; d += `M${f2(s * mix(0, 34, u))},${f2(-L * u)} L${f2(s * mix(-46, 8, v))},${f2(-L * v)} `; } S("path", { d, stroke: "#59666C", "stroke-width": 9, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none", filter: lift }, g); return g; }, AR = [arm(1), arm(-1)];
const FG = S("g", null, GR), fg = GPS.flag(FG, 470, 640, { kind: "soviet" }), tSU = V4.tag(GR, "Soviet Union", { size: 76, color: "#B3271E" });
// ---- smoke, fire, rocket
const PF = Array.from({ length: 22 }, (_, i) => ({ c: S("circle", { fill: pap(i % 3 ? "#E6DCCB" : "#D3C7B2") }, G0), d: i % 2 ? 1 : -1, t0: tL - 0.28 + 0.034 * i, a: rg(), b: rg() })), TR = Array.from({ length: 34 }, (_, i) => ({ c: S("circle", { fill: pap(i % 3 ? "#EFE6D6" : "#DDD1BD") }, G0), t0: tL + 0.05 + i * 0.042, a: rg() - 0.5 }));
// ---- the edge of the Earth
const RW = 1750, CY = 690 + RW, RO = RW + 330, pos = (a) => [960 + RO * Math.sin(a * D2), CY - RO * Math.cos(a * D2)], GE = S("g", null, G0), G = V4.globe(GE, { r: RW, x: 960, y: CY, sea: "#3E7288", land: "#C6C694", res: "50m" }), orb = S("path", { fill: "none", stroke: GPS.GOLD, "stroke-width": 6, "stroke-dasharray": "3 17", "stroke-linecap": "round" }, G0);
const RK = S("g", null, G0), gw = V4.glow(RK, "warm", 210), FL = [-60, 60, 0].map((x) => ({ x, p: ["#E3702A", "#F8AE3A", "#FFEFB5"].map((f) => S("path", { fill: f }, RK)) })), rk = V4.pic(RK, "soviet-rocket", { h: 560, ax: 0.5, ay: 0.5, shadow: true }); rk.at(0, 0);
const tear = (w, L) => `M${f2(-w)},0 C${f2(-w * 1.15)},${f2(L * 0.42)} ${f2(-w * 0.3)},${f2(L * 0.8)} 0,${f2(L)} C${f2(w * 0.3)},${f2(L * 0.8)} ${f2(w * 1.15)},${f2(L * 0.42)} ${f2(w)},0 Z`;
// ---- the window with the first satellite
const ln = S("path", { fill: "none", stroke: "#F4EFE2", "stroke-width": 6, "stroke-linecap": "round", "stroke-dasharray": "2 14" }, G0), WD = S("g", null, G0); V4.draw(WD, [{ circle: [0, 0, 142], fill: "#FBF6EA" }]); S("circle", { r: 126, fill: pap("#28506B") }, WD); const wb = GPS.sputnik(S("g", { transform: "translate(8,-26) rotate(24)" }, WD), 52); wb.open(0.44); const t1 = V4.tag(G0, "the first satellite", { size: 50 });
// ---- Sputnik, its name and its beep
const pu = [0, 1, 2, 3, 4, 5].map(() => S("circle", { fill: "none", stroke: C.tealLight, "stroke-width": 9 }, G0)), sp = GPS.sputnik(G0, 78), tg = V4.tag(G0, "Sputnik", { size: 88 }), f2g = S("g", null, G0), fs = GPS.flag(f2g, 128, 150, { kind: "soviet" }), bp = V4.txt(G0, "beep!", { size: 132, fill: "#BFF3E3", halo: "#17303F", hw: 16 }), dtx = V4.txt(G0, "October 1957", { size: 156, fill: "#FFF7E6", halo: "#3A3148", hw: 18 });
sc.date(6.78, "October 1957");
const alt = (t) => t > tL ? 600 * Math.pow(t - tL, 2.4) : 0;
sc.on((t) => {
  // where the rocket is on the screen, and how far the ground has sunk
  const yR = track(t, [[tL, YP - 292], [tL + 0.7, 480, E.io2], [tS + 0.05, 500, E.sine]]), cam = Math.max(0, alt(t) - (YP - 292 - yR)), k = seg(t, tS - 0.1, tC, E.io2), sky = seg(t, tL + 0.55, tS + 0.12, E.io2), aR = track(t, [[tC, -3.3], [tC + 0.06, -3.3], [tC + 0.86, -13.5, E.in2]]), q = pos(aR);
  s1(t); s2(t); V4.op(SP, sky); CL.forEach(([p, x, y], i) => p.at(x + 7 * t, y + cam * 0.5, { o: 0.92 * (1 - seg(t, tL + 0.62, tS - 0.02)) })); GR.setAttribute("transform", `translate(0,${f2(cam)})`); V4.op(GR, cam > 420 ? 0 : 1);
  const op = seg(t, tL - 0.1, tL + 0.42, E.io2); AR[0].setAttribute("transform", `translate(${XR - 158},${YP - 10}) rotate(${f2(-36 * op)})`); AR[1].setAttribute("transform", `translate(${XR + 158},${YP - 10}) rotate(${f2(36 * op)})`);
  // the flag goes up on "the Soviet Union"
  const h = seg(t, tU - 0.62, tU + 0.12, E.io2); fg.at(170, 912); fg.paint(t, seg(t, tU - 0.66, tU - 0.3), 330 * (1 - h)); const u1 = land(t, tU); tSU.at(430, 648, { s: u1.s, o: u1.o });
  // smoke: over the pad to both sides, then a trail
  PF.forEach((e) => { const u = clamp((t - e.t0) / 1.5, 0, 1), x = XR + e.d * (30 + (330 + 260 * e.a) * E.out2(u)), y = YP + 6 - (30 + 90 * e.b) * u, r = 26 + (88 + 40 * e.b) * E.out2(u); e.c.setAttribute("cx", f2(x)); e.c.setAttribute("cy", f2(y + cam)); e.c.setAttribute("r", f2(r)); V4.op(e.c, u > 0 && u < 1 && cam < 700 ? Math.min(1, u * 8) * Math.pow(1 - u, 0.5) : 0); });
  TR.forEach((e) => { const u = clamp((t - e.t0) / 1.0, 0, 1), y = YP - alt(e.t0) + 70 + 60 * u + cam; e.c.setAttribute("cx", f2(XR + e.a * (30 + 90 * u))); e.c.setAttribute("cy", f2(y)); e.c.setAttribute("r", f2(24 + 74 * E.out2(u))); V4.op(e.c, u > 0 && u < 1 && y < 1250 ? Math.min(1, u * 9) * Math.pow(1 - u, 0.6) * (1 - k) : 0); });
  // the Earth
  const e = seg(t, tS - 0.12, tC, E.out3); V4.op(GE, e > 0 ? 1 : 0); G.look(58 + 1.6 * (t - A), -26, RW, 960, CY + 620 * (1 - e));
  // the rocket: up, then over into its path round the Earth; its engines stop, it falls behind
  const x = mix(XR, q[0], k), y = mix(yR, q[1], k), s = mix(1, 0.4, k), rot = mix(0, 90 + aR, E.io2(clamp(k * 1.05, 0, 1))), fo = seg(t, tL - 0.3, tL + 0.02) * (1 - seg(t, tC - 0.22, tC)), gone = 1 - seg(t, tC + 0.5, tC + 0.82); V4.xf(RK, x, y, { s, r: rot, o: gone }); gw.at(0, 330, 0.8 * fo, 1);
  FL.forEach((f, i) => { const j = 1 + 0.1 * Math.sin(t * 24 + i * 2.1) + 0.05 * Math.sin(t * 37 + i), Lf = (f.x ? 170 : 210) * j * fo; [[f.x ? 24 : 30, 1], [f.x ? 16 : 20, 0.72], [f.x ? 8 : 10, 0.42]].forEach(([w, l], n) => { f.p[n].setAttribute("d", fo > 0.02 ? tear(w * (0.7 + 0.3 * fo), Lf * l) : "M0,0"); f.p[n].setAttribute("transform", `translate(${f.x},${f.x ? 268 : 270})`); }); });
  // what it carries
  const w = land(t, tF - 0.02), wo = 1 - seg(t, tS - 0.04, tS + 0.18), wx = XR - 352, wy = yR - 118; V4.xf(WD, wx, wy, { s: w.s, o: w.o * wo }); t1.at(wx, wy + 194, { s: w.s, o: w.o * wo }); const lk = seg(t, tF + 0.06, tF + 0.3, E.out2); ln.setAttribute("d", `M${f2(XR - 34)},${f2(yR - 210)} L${f2(mix(XR - 34, wx + 150, lk))},${f2(mix(yR - 210, wy - 16, lk))}`); V4.op(ln, lk > 0.02 ? 0.95 * wo * (1 - k) : 0);
  // Sputnik flies free, opens its antennas, goes on round the Earth
  const a = track(t, [[tC, -0.4], [tN - 0.1, 0.9, E.out2], [B + 0.6, 2.7, E.lin]]), p = pos(a), z = seg(t, tC + 0.02, tN - 0.12, E.io2), un = seg(t, tI + 0.2, tN - 0.02, E.back); sp.at(p[0], p[1], { s: mix(0.2, 1, z), r: 90 + a, o: seg(t, tC, tC + 0.08) }); sp.open(mix(0.12, 1, un));
  let d = ""; for (let i = -30; i <= a; i += 0.4) { const v = pos(i); d += (d ? " L" : "M") + f2(v[0]) + "," + f2(v[1]); } orb.setAttribute("d", d); V4.op(orb, 0.75 * seg(t, tC - 0.1, tC + 0.3));
  const n = land(t, tN); tg.at(1196, 168, { s: n.s, o: n.o }); V4.xf(f2g, 862, 236, { s: Math.max(0.01, n.s), o: seg(t, tN - 0.02, tN + 0.12) }); fs.paint(t, seg(t, tN, tN + 0.35, E.out2));
  // the beep
  pu.forEach((c, i) => { const t0 = tB + [0, 0.11, 0.22, 0.6, 0.71, 0.82][i], // the tone of the sound: 0.3 s on, 0.3 s off
      u = clamp((t - t0) / 1.0, 0, 1), v = pos(track(t0, [[tC, -0.4], [tN - 0.1, 0.9, E.out2], [B + 0.6, 2.7, E.lin]])); c.setAttribute("cx", f2(v[0])); c.setAttribute("cy", f2(v[1])); c.setAttribute("r", f2(84 + 560 * E.out2(u))); V4.op(c, u > 0 && u < 1 ? 0.95 * (1 - u) : 0); });
  const m = land(t, tB + 0.02); bp.at(1390, 452, { s: m.s, o: m.o });
  const f = seg(t, 6.24, 6.78, E.io2), l = land(t, tO); dtx.at(mix(650, 160, f), mix(410, 60, f), { s: l.s * mix(1, 0.21, f), o: l.o * (1 - seg(f, 0.8, 1)) });
}, -1, B + 1);
GPS.lit(sc, 3); // cut v3: the chapter's own icon stays lit
sc.done();
