// p0: a city you have never seen; the phone; the blue dot; then the map fills the frame: sixteen feet, about the length of a car
const sc = GPS.open(PART, { date: "Today" }), st = sc.st, paper = (c) => Kit.paperFill(st.svg, c), rect = (p, x, y, w, h, c, o) => S("rect", Object.assign({ x, y, width: w, height: h, fill: paper(c) }, o), p);
const tPh = W(0, "take out your phone") - 0.1, tDot = W(0, "blue dot"), tZ0 = W(0, "under open sky") - 0.25, tZ1 = W(0, "sixteen feet") - 0.15, t16 = W(0, "sixteen feet"), tCar = W(0, "the length of a car");
// ---------------------------------------------------------------- the station
const A1 = sc.world(-1, tZ0 + 1.4), F = S("g", null, A1), M = S("g", null, A1), N_ = S("g", null, A1); GPS.sky(F, "day"); const cl = V4.clouds(F, [[1, 120, 190, 400, 9], [3, 1240, 150, 380, 7], [4, 760, 90, 230, 6]]);
V4.strip(F, "city-now", { w: 1900, x: -420, y: -190, tiles: [-1, 0, 1] });
rect(M, -400, 772, 2800, 60, "#6E6A60"); const TR = V4.pic(M, "city-train", { w: 3500, ax: 0.5, ay: 1 }), door = S("g", null, M), dw = 3500 / 1917; S("rect", { x: 0, y: 0, width: 72 * dw, height: 100 * dw, rx: 8, fill: "#2C3A45" }, door); S("rect", { x: 6, y: 8, width: 72 * dw - 12, height: 100 * dw - 8, fill: "#F2DDA6" }, door);
const leaf = [0, 1].map((i) => { const g = S("g", null, door); S("rect", { x: i * 36 * dw, y: 0, width: 36 * dw, height: 100 * dw, fill: "#EDE6D2", stroke: "#8E8A7C", "stroke-width": 3 }, g); S("rect", { x: i * 36 * dw + 9 * dw, y: 10 * dw, width: 18 * dw, height: 44 * dw, rx: 8, fill: "#4B6070" }, g); S("rect", { x: i * 36 * dw, y: 62 * dw, width: 36 * dw, height: 25 * dw, fill: "#587C97" }, g); return g; });
rect(N_, -400, 818, 2800, 500, "#D9CDB0"); rect(N_, -400, 818, 2800, 16, "#B7AB8C"); rect(N_, -400, 846, 2800, 13, "#E2AF51"); { let d = ""; for (let x = -400; x < 2400; x += 150) d += "M" + x + ",864 L" + (x + (x - 960) * 0.22) + ",1200 "; S("path", { d: d + "M-400,930 H2400 M-400,1020 H2400", stroke: "#BFB392", "stroke-width": 3, fill: "none" }, N_); }
const roof = S("g", null, N_); rect(roof, -400, -60, 2800, 186, "#E4DAC0"); rect(roof, -400, 126, 2800, 12, "#A79B7D"); [170, 1750].forEach((x) => { rect(roof, x, 130, 34, 720, "#5F727D"); rect(roof, x + 8, 130, 8, 720, "#7C8F99"); V4.draw(roof, [{ d: `M${x + 17},138 L${x - 100},138 L${x + 17},238 Z M${x + 17},138 L${x + 134},138 L${x + 17},238 Z`, fill: "#5F727D", flat: true }]); });
const shw = S("ellipse", { rx: 96, ry: 13, fill: "#1B2A33", opacity: 0.25 }, N_), WM = V4.pic(N_, "traveler", { h: 700, ax: 0.5, ay: 0.985 }), cam = V4.cam([[F, 0.45], [M, 0.9], [N_, 1]]);
const dim = S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: "#EFE4C8" }, A1);
sc.on((t) => {
  cl(t); const v = E.out3(clamp((t - A) / 1.9, 0, 1)), x = mix(-1500, 1010, v); TR.at(x, 822 + (v < 1 ? 1.4 * Math.sin(t * 40) * (1 - v) : 0));
  const DX = x + (753 / 1917 - 0.5) * 3500, DY = 822 - 3500 * 186 / 1917 + 42 * dw, o = seg(t, A + 1.75, A + 2.25, E.io2); xf(door, DX, DY); leaf[0].setAttribute("transform", `translate(${f2(-34 * dw * o)},0)`); leaf[1].setAttribute("transform", `translate(${f2(34 * dw * o)},0)`);
  const w = seg(t, A + 2.15, A + 4.3, E.io2), wx = mix(DX + 66, 960, w), wy = mix(846, 958, w), bob = Math.abs(Math.sin((t - A - 2.15) * 5.2)) * 9 * (w > 0 && w < 1 ? 1 : 0); WM.at(wx, wy - bob, { s: mix(0.62, 0.94, w), r: w > 0 && w < 1 ? 1.4 * Math.sin((t - A) * 5.2) : 0, o: seg(t, A + 2.1, A + 2.3) }); xf(shw, wx + 6, wy + 2, { s: mix(0.62, 0.94, w), o: 0.25 * seg(t, A + 2.1, A + 2.4) });
  const z = seg(t, A + 3.4, tPh + 0.8, E.io2); cam({ x: 960, y: mix(540, 600, z), s: mix(1, 1.13, z) }); dim.setAttribute("opacity", f2(0.62 * seg(t, tPh, tPh + 0.6)));
}, -1, tZ0 + 1.4);
function xf(g, x, y, q) { V4.xf(g, x, y, q); }
// ---------------------------------------------------------------- the phone, and the map in it
const B1 = sc.world(tPh - 0.05, B + 1), K = 1.42, Fz = 12.6 / K, PH = S("g", null, B1), ph = GPS.phone(PH, 1180), SR = GPS.street(ph.screen); SR.at(0, 0, 0, 25, K); GPS.car(SR.g, 0, 14, "#B8503A");
const grain = V4.grain(B1), OV = S("g", null, B1), d = GPS.dot(OV), rad = GPS.dim(OV, { w: 9 }), rad2 = GPS.dim(OV, { w: 9 }), tg = V4.tag(OV, "16 feet", { size: 84, color: C.red }), hand = ph.g.lastChild;
sc.on((t) => {
  const u = seg(t, tPh, tPh + 0.75, E.out3), z = Math.exp(Math.log(Fz) * seg(t, tZ0, tZ1, E.io2)) * (1 + 0.03 * seg(t, tZ1, B, E.lin)); ph.at(960, 540 + 1150 * (1 - u), { s: z, r: 5 * (1 - u) }); V4.op(hand, z > 6.2 ? 0 : 1); if (z > 6.2) ph.clip.removeAttribute("clip-path"); else ph.clip.setAttribute("clip-path", ph.clip.__cp || (ph.clip.__cp = ph.clip.getAttribute("clip-path")));
  V4.op(grain, z > 1.2 ? seg(z, 1.2, 3, E.lin) : 0); const l = land(t, tDot, 0.5), r = 16 * K * z, bre = 1 + 0.035 * Math.sin(t * 3) * (t < t16 - 0.3 ? 1 : 0); d.at(960, 540, { r: r * bre * seg(t, tDot + 0.1, tDot + 0.5, E.out3), s: l.s * mix(0.6, 1.25, seg(t, tZ0, tZ1)), o: l.o, t: t });
  const a = seg(t, t16 - 0.1, t16 + 0.4, E.out3), m = land(t, t16 + 0.15), up = seg(t, tCar - 0.1, tCar + 0.45, E.io2); rad.paint(960, 540, 960 + r, 540, a); rad2.paint(960, mix(540, 540 - 15.6 * K * z, up), 960 + r, mix(540, 540 - 15.6 * K * z, up), up > 0 ? 1 : 0); tg.at(960 + r + 210, 540, { s: m.s, o: m.o });
}, tPh - 0.05, B + 1);
sc.done();
