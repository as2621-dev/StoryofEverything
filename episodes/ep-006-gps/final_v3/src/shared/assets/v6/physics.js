/* ep-006, cut v3, shots 41 and 42: the people in the canteen and the two physicists with their radio, as jointed paper pieces. Load after v6/storm.js and v6/pieces11.js (made by art/cut11.py).
 *   GPS.canteen(parent)      .paint(t, {talk: 0..1, sip: 0..1})   in units of canteen.webp (1992 x 787), feet at y 787
 *   GPS.radioRoom(parent, {night})   the room with its window: .win (the picture behind the glass, its origin is the middle), .desk, .front   .paint(t, {on, reels, dial, sound, dim})
 *   GPS.guier(back, front) / GPS.weiffenbach(front)   .paint(t, {x, y, nod, lean, arm, ...})   in units of radio-men.webp; place their groups with the same transform as the desk */
(function () {
  "use strict";
  const { E, S, f2, seg, track, mix, clamp, xf, op } = V4, C = V4.C, paper = GPS.paper, lift = (p) => Kit.filter(V4.stageOf(p).svg, "lift");
  // a piece of the picture at its own place; joint: the point it turns round
  const piece = (p, name, joint) => { const q = window.V6_PIECES[name], g = S("g", null, p), im = S("image", { href: "assets/" + q[0], x: q[1], y: q[2], width: q[3], height: q[4] }, g), j = joint || [0, 0]; return { g, im, turn: (a, dx, dy) => { g.setAttribute("transform", `translate(${f2(dx || 0)},${f2(dy || 0)}) rotate(${f2(a || 0)},${j[0]},${j[1]})`); } }; };
  const line = (p, d, c, w) => S("path", { d, stroke: c, "stroke-width": w, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, p);
  // a wave that never repeats itself, -1..1
  const sway = (t, k, s) => 0.6 * Math.sin(t * k + s) + 0.4 * Math.sin(t * k * 1.73 + s * 2.3);
  const lids = (p, eyes, skin) => { const g = S("g", null, p); eyes.forEach((q) => { S("ellipse", { cx: q[0], cy: q[1], rx: q[2] || 10, ry: q[3] || 11, fill: skin }, g); line(g, `M${q[0] - 8},${q[1] + 3} q8,5 16,0`, "#3A2A20", 3); }); return g; };
  const blink = (t, s, every) => { const u = ((t + s) % every + every) % every; return u < 0.13 ? 1 : 0; };

  function canteen(parent) {
    const G = S("g", null, parent), HB = S("g", null, G), base = piece(G, "ct-base"), SK = "#F0B78C", NS = "#EDAF86";
    const H = [["ct-h1", [218, 196], [[271, 121, 8, 10]], null], ["ct-h2", [540, 158], [[546, 80], [573, 79]], [562, 123, 19, 11]], ["ct-h3", [880, 168], [[897, 95, 9, 9], [926, 94, 8, 9]], [907, 137, 19, 9]], ["ct-h4", [1147, 172], [[1087, 103], [1122, 102]], [1110, 142, 16, 10]], ["ct-h5", [1468, 164], [[1459, 92], [1497, 91]], null], ["ct-h6", [1793, 192], [[1734, 120, 8, 10]], null]].map((q) => {
      const p = piece(HB, q[0], q[1]), lid = lids(p.g, q[2], SK); let mouth = null; if (q[3]) { mouth = S("g", null, p.g); S("ellipse", { cx: q[3][0], cy: q[3][1], rx: q[3][2], ry: q[3][3], fill: SK }, mouth); line(mouth, `M${q[3][0] - q[3][2] * 0.7},${q[3][1] - 2} q${q[3][2] * 0.7},${q[3][3] * 0.8} ${q[3][2] * 1.4},0`, "#8A3B2C", 3.4); } return { p, lid, mouth };
    });
    const steam = [[478, 352, 0], [778, 350, 1.3], [848, 332, 0.5], [1114, 332, 2.1], [1186, 350, 0.9]].map((q) => ({ p: line(G, "M0,0", "#FFFDF4", 7), q })), a1 = piece(G, "ct-a1", [290, 336]), a4 = piece(G, "ct-a4", [1066, 316]), a6 = piece(G, "ct-a6", [1742, 328]);
    const news = V4.pic(G, "sputnik-ball", { w: 44, ax: 0.5, ay: 0.5 }); news.at(1492, 252, { r: -30 }); line(news.g, "M-14,8 L-46,26 M-10,16 L-34,44", "#6E7C84", 3);
    return { g: G, paint: function (t, q) {
      q = q || {}; const k = q.talk == null ? 1 : q.talk, sp = q.sip || 0;
      H.forEach((h, i) => { const a = [3.4, 3.2, 3.6, 4, 2.2, 2.6][i] * sway(t, [3.1, 2.7, 3.4, 3.9, 1.4, 2.2][i], i * 1.9) * (0.35 + 0.65 * k), dy = 3 * Math.abs(Math.sin(t * (2.3 + 0.3 * i) + i)) * k; h.p.turn(i === 5 ? mix(a, 4, sp) : a, 0, dy); op(h.lid, blink(t, 1.1 * i + 0.4, 2.3 + 0.31 * i)); if (h.mouth) { const m = Math.sin(t * 15 + i * 2.2) + 0.7 * Math.sin(t * 8.3 + i); op(h.mouth, k < 0.05 || m > 0.25 ? 1 : 0); } });
      a1.turn(8 * sway(t, 4.2, 0.4) * k - 3); a4.turn(7 * Math.sin(t * 7.2) * k * (0.5 + 0.5 * Math.sin(t * 1.9)) + 2); a6.turn(mix(2 * sway(t, 2, 1), 33, sp), 0, -4 * sp);
      steam.forEach((s) => { const [x, y, f] = s.q, u = ((t * 0.42 + f) % 1 + 1) % 1, y0 = y - 16 - 46 * u; let d = ""; for (let i = 0; i <= 10; i++) d += (d ? " L" : "M") + f2(x + 6 * Math.sin(i * 0.75 + t * 3 + f)) + "," + f2(y0 - i * 4.6); s.p.setAttribute("d", d); op(s.p, 0.6 * Math.sin(Math.PI * u)); });
      return this;
    } };
  }

  // a shoe that points to the right; the middle of its ankle over 0, its sole on 0
  const shoe = (p, x, y, s) => { const g = S("g", { transform: `translate(${x},${y}) scale(${s},1)` }, p); S("path", { d: "M-37,-44 H33 C50,-32 84,-30 94,-12 V-4 H-39 Z", fill: paper(p, "#3A2D26"), filter: lift(p) }, g); S("path", { d: "M-41,-8 H97 V0 H-41 Z", fill: "#1C1613" }, g); return g; };
  // the radio room. The desk stands in units of radio-men.webp at K: [x, y, scale]
  const K = [330, 288, 0.72], at = (x, y) => [K[0] + x * K[2], K[1] + y * K[2]], KT = `translate(${K[0]},${K[1]}) scale(${K[2]})`;
  function radioRoom(parent, o) {
    o = o || {}; const G = S("g", null, parent), WL = S("g", null, G); // WL: walls, shelf, window; not there with {bare}
    S("rect", { x: 0, y: 0, width: 1920, height: 1080, fill: paper(parent, "#8FA59F") }, WL); S("rect", { x: 0, y: 690, width: 1920, height: 390, fill: paper(parent, "#6F8680") }, WL); S("rect", { x: 0, y: 680, width: 1920, height: 14, fill: "#5B716B" }, WL); S("rect", { x: 0, y: 1000, width: 1920, height: 90, fill: paper(parent, "#7A5F45") }, WL);
    // a shelf with files, and a lamp from the ceiling: the room is worked in
    V4.draw(WL, [{ d: V4.rr(96, 452, 230, 18, 3), fill: "#7B5A3C" }]); [["#A8483A", 26, 118], ["#3E5F74", 30, 128], ["#C9A24E", 24, 108], ["#5C7A5A", 32, 122], ["#8A6A8C", 26, 112]].reduce((x, q) => { V4.draw(WL, [{ d: V4.rr(x, 452 - q[2], q[1], q[2], 3), fill: q[0] }]); S("rect", { x: x + 6, y: 452 - q[2] + 18, width: q[1] - 12, height: 26, fill: "#F1E9D6" }, WL); return x + q[1] + 4; }, 112);
    const W0 = GPS.frame(WL, 330, 400, { b: 22 }); W0.at(1660, 392); GPS.sky(W0.in, o.night ? "night" : "day", { dy: -500 }); const win = S("g", null, W0.in); S("path", { d: "M1660,192 V592 M1495,392 H1825", stroke: "#FBF6EA", "stroke-width": 9 }, WL);
    if (o.bare) WL.remove();
    const back = S("g", { transform: KT }, G), stool = S("g", null, back); V4.draw(stool, [[40, 24], [100, 70], [212, 240], [262, 300]].map((q) => ({ d: `M${q[0] - 13},930 L${q[1] - 13},1012 H${q[1] + 13} L${q[0] + 13},930 Z`, fill: "#A9713F" })).concat([{ d: V4.rr(4, 868, 324, 62, 28), fill: "#B77F4B" }]));
    const D = S("g", { transform: KT }, G), desk = piece(D, "rm-desk"), dial = S("g", { transform: "translate(737.5,500)" }, D); S("circle", { r: 63, fill: paper(parent, "#E9DFC8") }, dial); S("circle", { r: 63, fill: "none", stroke: "#4C5154", "stroke-width": 4 }, dial); let d = ""; for (let i = -7; i <= 7; i++) { const a = i * 0.27, r0 = i % 2 ? 50 : 45; d += `M${f2(57 * Math.sin(a))},${f2(-57 * Math.cos(a))} L${f2(r0 * Math.sin(a))},${f2(-r0 * Math.cos(a))} `; } line(dial, d, "#4A4038", 3); const gl = S("circle", { r: 60, fill: "#FFC95E", opacity: 0 }, dial), knob = S("g", null, dial); S("circle", { r: 36, fill: paper(parent, "#4E5558"), stroke: "#33393C", "stroke-width": 4 }, knob); line(knob, "M0,-14 V-52", "#C5392C", 5);
    const reels = [["rm-reel1", [889, 277.5]], ["rm-reel2", [997, 277.5]]].map((q) => piece(D, q[0], q[1])), sw = [0, 1, 2].map((i) => S("path", { fill: "none", stroke: "#FBF6EA", "stroke-width": 9, "stroke-linecap": "round" }, D)), lamp = S("circle", { cx: 839, cy: 640, r: 8, fill: "#5A3B36" }, D), lampG = V4.glow(D, "warm", 34);
    const front = S("g", { transform: KT }, G), DK = S("rect", { x: 0, y: 0, width: 1920, height: 1090, fill: "#1D2B3A", opacity: 0 }, G), api = { g: G, win, back, front, desk: D, dark: DK, at, K, paint: function (t, q) {
      q = q || {}; const on = q.on || 0, so = q.sound || 0; op(gl, 0.5 * on); knob.setAttribute("transform", `rotate(${f2(q.dial == null ? -40 : q.dial)})`); reels.forEach((r) => r.turn(q.reels || 0)); lampG.at(839, 640, 0.9 * on, 1); lamp.setAttribute("fill", on > 0.5 ? "#FFB347" : "#5A3B36");
      sw.forEach((s, i) => { const u = ((t * 1.9 + i / 3) % 1 + 1) % 1, r = 62 + (q.big ? 170 : 78) * u, a = 0.62; s.setAttribute("d", `M${f2(962 + r * Math.cos(-a))},${f2(530 + r * Math.sin(-a))} A${f2(r)},${f2(r)} 0 0 1 ${f2(962 + r * Math.cos(a))},${f2(530 + r * Math.sin(a))}`); op(s, so * Math.sin(Math.PI * u)); }); DK.setAttribute("opacity", f2(q.dim || 0)); return api;
    } }; return api;
  }
  // William Guier, who sits: legs behind the table, body in front of it
  function guier(room) {
    const B = S("g", null, room.back), legs = piece(B, "rm-legs1"), sh = [shoe(B, 352, 1012, 1), shoe(B, 462, 1014, 1)], F = S("g", null, room.front), up = S("g", null, F), HD = piece(up, "rm-head1", [360, 372]), lid = lids(HD.g, [[474, 260, 11, 13]], "#F1B98F"), body = piece(up, "rm-body1"), arm = piece(up, "rm-arm1", [432, 622]);
    return { paint: function (t, q) { q = q || {}; const tr = `translate(${f2(q.x || 0)},${f2(q.y || 0)}) rotate(${f2(q.r || 0)},230,900)`; B.setAttribute("transform", tr); F.setAttribute("transform", tr); up.setAttribute("transform", `rotate(${f2(q.lean || 0)},150,700)`); HD.turn(q.nod || 0); arm.turn(q.arm || 0); op(lid, blink(t, 0.7, 2.7)); const v = q.o == null ? 1 : q.o; op(B, v); op(F, v); } };
  }
  // George Weiffenbach, who stands: the trousers stay, everything above them leans
  function weiffenbach(room) {
    const st = V4.stageOf(room.g), id = "wf-" + st.ctx.id, F = S("g", null, room.front); [["a", "M1100,664 L1392,664 L1412,704 L1470,716 L1580,708 L1712,664 V1030 H1100 Z"], ["b", "M1100,-20 H1720 V672 L1700,676 L1580,716 L1470,724 L1404,706 L1380,664 L1100,664 Z"]].forEach((q) => S("path", { d: q[1] }, S("clipPath", { id: id + q[0] }, st.ctx.defs)));
    const lg = S("g", { "clip-path": `url(#${id}a)` }, F); piece(lg, "rm-man2"); shoe(F, 1640, 1012, -1); shoe(F, 1466, 1016, -1); const up = S("g", null, F), uc = S("g", { "clip-path": `url(#${id}b)` }, up); piece(uc, "rm-man2"); const lid = lids(up, [[1222, 166, 9, 11], [1275, 154, 11, 12]], "#F1B98F");
    return { paint: function (t, q) { q = q || {}; F.setAttribute("transform", `translate(${f2(q.x || 0)},${f2(q.y || 0)}) rotate(${f2(q.r || 0)},1545,1010)`); up.setAttribute("transform", `rotate(${f2(q.lean || 0)},1560,700)`); op(lid, blink(t, 1.9, 3.1)); op(F, q.o == null ? 1 : q.o); } };
  }
  // the two men at their radio without the room: .at(x, y of the feet, scale), .paint(t, {on, reels, dial, sound, joy: 0..1, look: 0..1})
  function radioDesk(parent) {
    const G = S("g", null, parent), rm = radioRoom(G, { bare: true }), gu = guier(rm), we = weiffenbach(rm);
    return { g: G, at: function (x, y, s, o) { G.setAttribute("transform", `translate(${f2(x - 945 * s)},${f2(y - 1017 * s)}) scale(${s.toFixed(4)})`); op(G, o == null ? 1 : o); return this; }, paint: function (t, q) { q = q || {}; const j = q.joy || 0, l = q.look || 0; rm.paint(t, q); gu.paint(t, { y: -34 * j, lean: 1.4 * Math.sin(t * 1.6) - 5 * l, nod: 2.4 * Math.sin(t * 2.3) - 9 * l, arm: 2.5 * Math.sin(t * 5) }); we.paint(t, { y: -40 * j, lean: 1.3 * Math.sin(t * 1.9 + 1) + 6 * l }); return this; } };
  }
  Object.assign(GPS, { canteen, radioRoom, radioDesk, guier, weiffenbach });
})();
