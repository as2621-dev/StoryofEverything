/* ep-006, cut v3: jointed paper people that walk, reach and look up. Load after v6/gps.js. Units of a figure: 1024 high, standing on 0, 0, facing right.
 *   puppet(parent, GPS.GIRL | GPS.SAILOR)   .pose(x, y, s, {by, lean, feet: [near, far], wrist: [x, y] | near: [upper, lower], far: [upper, lower, length], head, nod, shut, hold, holdR, pocket, brow: the far hand shades the eyes, browR})
 *       feet: {x, y: the sole from x, y (units), up: lifted, a: heel up, degrees}   near / far: the arms' two angles from hanging straight, forward is positive   hold: the thing in her hand
 *   walk({n, t0, t1, up, dn, way(f), size(f), last: [how far the feet stand behind and before him at the end, in steps]})   n steps from t0 to t1: .phase(t) .pace(t) .feet(f, x, y, s) ; a foot stays where it stands until it leaves the ground */
(function () {
  "use strict";
  const { E, S, f2, seg, track, mix, clamp, xf, op } = V4, RAD = Math.PI / 180, add = (a, b) => [a[0] + b[0], a[1] + b[1]], mix2 = (a, b, u) => [mix(a[0], b[0], u), mix(a[1], b[1], u)], rot = (p, a) => { const c = Math.cos(a), s = Math.sin(a); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; };
  // the joint between a and c for two bones; dir -1: it bends forward (knee), 1: back (elbow). Too far away: both bones grow a little (a foot nearer to us looks longer)
  const joint = (a, c, l1, l2, dir) => { const d = Math.hypot(c[0] - a[0], c[1] - a[1]), k = Math.max(1, d / (l1 + l2 - 1)), m = l1 * k, n = l2 * k, al = Math.atan2(c[1] - a[1], c[0] - a[0]), be = Math.acos(clamp((m * m + d * d - n * n) / (2 * m * d), -1, 1)); return [a[0] + m * Math.cos(al + dir * be), a[1] + m * Math.sin(al + dir * be)]; };
  // a sleeve or a trouser leg that bends: a band from a over the joint b to c; hw: its half widths on the way; edge: the colour of its two outlines
  function limb(p, fill, hw, edge) {
    const f = S("path", { fill: GPS.paper(p, fill) }, p), l = edge ? S("path", { d: "M-99,-99", stroke: edge, "stroke-width": 3.6, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, p) : null, n = 40, str = (q) => q.map((v) => f2(v[0]) + "," + f2(v[1])).join(" L"), wd = (u) => { const x = u * (hw.length - 1), i = Math.min(hw.length - 2, Math.floor(x)); return mix(hw[i], hw[i + 1], x - i); };
    return (a, b, c) => {
      const p1 = mix2(b, a, 0.42), p2 = mix2(b, c, 0.42), q = []; for (let i = 0; i <= n; i++) { const u = i / n, v = (u - 0.29) / 0.42; q.push(u < 0.29 ? mix2(a, p1, u / 0.29) : u > 0.71 ? mix2(p2, c, (u - 0.71) / 0.29) : mix2(mix2(p1, b, v), mix2(b, p2, v), v)); }
      const side = (d) => q.map((v, i) => { const g = q[Math.max(0, i - 1)], h = q[Math.min(n, i + 1)], L = Math.hypot(h[0] - g[0], h[1] - g[1]) || 1, w = wd(i / n); return [v[0] - d * (h[1] - g[1]) / L * w, v[1] + d * (h[0] - g[0]) / L * w, w]; }), s1 = side(1), s2 = side(-1);
      f.setAttribute("d", "M" + str(s1) + " L" + str(s2.slice().reverse()) + ` A${f2(hw[0])},${f2(hw[0])} 0 0 0 ${f2(s1[0][0])},${f2(s1[0][1])} Z`);
      if (l) l.setAttribute("d", [s1, s2].map((s) => { let d = "", on = false; s.forEach((v, i) => { const ok = i > 3 && !q.some((c_) => Math.hypot(c_[0] - v[0], c_[1] - v[1]) < v[2] - 1.5); d += ok ? (on ? " L" : " M") + f2(v[0]) + "," + f2(v[1]) : ""; on = ok; }); return d; }).join(" ") || "M-99,-99");
    };
  }
  // a cut-out piece: [name, width, where its joint lies in it]
  const put = (p, [name, w, ax, ay]) => { const z = window.V4_SIZES[name], g = S("g", null, p); S("image", { href: "assets/" + z[0], x: -ax, y: -ay, width: w, height: w * z[2] / z[1], preserveAspectRatio: "none" }, g); return g; };

  function puppet(parent, P) {
    const cuffOf = (p, c) => { const g = S("g", null, p), [w, h] = P.cuff; S("rect", { x: -w / 2, y: 8 - h, width: w, height: h, rx: 6, fill: GPS.paper(parent, c) }, g); line(g, `M${2 - w / 2},${10 - h} Q0,${14 - h} ${w / 2 - 2},${10 - h} M${1 - w / 2},7 Q0,10 ${w / 2 - 1},7`, P.sleeve[2], 3.6); return g; };
    const G = S("g", null, parent), line = (p, d, c, w) => S("path", { d, stroke: c, "stroke-width": w, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, p);
    const upB = S("g", null, G), farArm = limb(upB, P.sleeve[1], P.sleeveW, P.farEdge), farCuff = P.cuff && P.flat ? cuffOf(upB, P.sleeve[1]) : null, farHand = put(upB, P.hand), farShoe = put(G, P.shoe), farLeg = limb(G, P.trousers[1], P.trousersW), nearShoe = put(G, P.shoe), nearLeg = limb(G, P.trousers[0], P.trousersW, P.trousers[2]);
    const up = S("g", null, G); if (P.shirt) S("path", { d: P.shirt, fill: "#F4EFE2" }, up); const torso = put(up, [P.torso[0], P.torso[1], 0, 0]); xf(torso, P.torso[2], P.torso[3]);
    const HD = S("g", null, up); put(HD, P.head); const flat = P.flat ? put(up, P.flat) : null, nh = S("g", null, up), hand = put(nh, P.hand), thing = S("g", null, nh), cover = S("g", null, up); if (P.thing) P.thing(thing, line);
    if (P.pocket) { const id = "pk-" + V4.stageOf(parent).ctx.id + "-" + (puppet.n = (puppet.n || 0) + 1), c = put(cover, [P.torso[0], P.torso[1], 0, 0]); S("path", { d: P.pocket }, S("clipPath", { id }, V4.stageOf(parent).ctx.defs)); c.firstChild.setAttribute("clip-path", `url(#${id})`); xf(c, P.torso[2], P.torso[3]); }
    const nearArm = limb(up, P.sleeve[0], P.sleeveW, P.sleeve[2]), cuff = cuffOf(up, P.sleeve[0]);
    const eyes = P.eyes.map((q) => { const g = S("g", null, HD); S("ellipse", { cx: q[0], cy: q[1], rx: q[2] || 9, ry: q[3] || 10.5, fill: P.lid }, g); line(g, `M${q[0] - 8},${q[1] + 3} q8,5 16,0`, "#3A2A20", 3.6); return g; });
    const [U, L] = P.arm, [TH, SH] = P.leg, hang = (s, a) => { const k = a[2] || 1, x = add(s, [k * U * Math.sin(a[0] * RAD), k * U * Math.cos(a[0] * RAD)]); return [x, add(x, [k * L * Math.sin(a[1] * RAD), k * L * Math.cos(a[1] * RAD)])]; };
    const leg = (paint, shoe, hip, ft) => { const a = ft.a * RAD, rel = ft.a > 0 ? P.foot.toe : P.foot.heel, r = rot(rel, a), an = [ft.x - P.foot.x + rel[0] - r[0], ft.y - P.foot.y - ft.up + rel[1] - r[1]]; paint(hip, joint(hip, an, TH, SH, -1), an); xf(shoe, an[0], an[1], { r: ft.a }); };
    return { g: G, wrist: (a) => hang(P.shN, a)[1], pose: function (x, y, s, q) {
      G.setAttribute("transform", `translate(${f2(x)},${f2(y)}) scale(${Math.round(s * 1e4) / 1e4})`); const by = q.by || 0; leg(nearLeg, nearShoe, add(P.hipN, [0, by]), q.feet[0]); leg(farLeg, farShoe, add(P.hipF, [0, by]), q.feet[1]);
      [upB, up].forEach((g) => g.setAttribute("transform", `translate(0,${f2(by)}) rotate(${f2(q.lean || 0)},4,-520)`));
      const [fe, fw] = hang(P.shF, q.far); farArm(P.shF, fe, fw); xf(farHand, fw[0], fw[1], { r: -q.far[1], o: q.brow ? 0 : 1 }); if (farCuff) xf(farCuff, fw[0], fw[1], { r: -q.far[1] }); if (flat) xf(flat, fw[0], fw[1], { r: q.browR || 0, sx: -1, o: q.brow ? 1 : 0 });
      const wr = q.wrist || hang(P.shN, q.near)[1], el = joint(P.shN, wr, U, L, 1), an = Math.atan2(wr[1] - el[1], wr[0] - el[0]) / RAD, has = q.hold ? 1 : 0; nearArm(P.shN, el, wr); xf(cuff, wr[0], wr[1], { r: an - 90 });
      xf(hand, wr[0], wr[1], { r: an - 90, o: has ? 0 : 1 }); xf(thing, wr[0], wr[1], { r: an + (q.holdR || 0), o: has }); op(cover, q.pocket ? 1 : 0);
      xf(HD, P.neck[0], P.neck[1] + (q.nod || 0), { r: q.head || 0 }); eyes.forEach((e) => op(e, q.shut ? 1 : 0)); return this;
    } };
  }

  function walk(o) {
    const n = o.n, last = o.last || [0.36, 0.14], e = o.t1 - o.t0, V = n / (e - (o.up + o.dn) / 2), LAT = [[-8, 9], [10, -10]], phase = (t) => { const u = clamp(t - o.t0, 0, e); return u < o.up ? V * u * u / (2 * o.up) : u > e - o.dn ? n - V * (e - u) * (e - u) / (2 * o.dn) : V * (u - o.up / 2); };
    const plant = (k) => k < 0 ? -0.16 : k === 0 ? 0.24 : k === n - 1 ? n - last[0] : k === n ? n + last[1] : k + 0.5, down = (u) => -13 * (1 - clamp(u / 0.14, 0, 1)), off = (u) => 26 * Math.pow(clamp((u - 0.7) / 0.3, 0, 1), 1.5);
    const foot = (par, f, lat) => { // -> the sole on the ground (world), how high it is lifted, its pitch
      const k = Math.min(n - 1, Math.floor(f)), u = f - k, w = (q) => { const p = o.way(q), s = o.size(q) / 1024; return [p[0] + lat[0] * s, p[1] + lat[1] * s]; };
      if (((k % 2) + 2) % 2 === par) return { p: w(plant(k)), up: 0, a: k === 0 ? off(u) : k === n - 1 ? down(u) : down(u) + off(u) };
      return { p: w(mix(plant(k - 1), plant(k + 1), u - 0.62 * Math.sin(2 * Math.PI * u) / (2 * Math.PI))), up: 30 * Math.sin(Math.PI * u), a: track(u, [[0, k === 0 ? 0 : 26], [0.16, 38, E.sine], [0.62, 4, E.sine], [1, k === n - 1 ? 0 : -13, E.sine]]) };
    };
    return { phase, V, pace: (t) => Math.min(seg(t, o.t0, o.t0 + o.up, E.lin), 1 - seg(t, o.t1 - o.dn, o.t1, E.lin)), feet: (f, x, y, s) => [n % 2 ? 0 : 1, n % 2 ? 1 : 0].map((par, i) => { const q = foot(par, f, LAT[i]); return { x: (q.p[0] - x) / s, y: (q.p[1] - y) / s, up: q.up, a: q.a, p: q.p }; }) };
  }

  // the girl of the first shot (art/cut7.py); her phone, seen from its back, is traced from her first picture
  const GIRL = { hipN: [-22, -522], hipF: [30, -528], shN: [-75, -748], shF: [88, -742], neck: [22, -768], arm: [150, 146], leg: [224, 222], trousers: ["#304A62", "#294055", "#263C51"], trousersW: [54, 51, 47, 40, 36, 34, 29], sleeve: ["#D59B46", "#BD8539", "#A97629"], sleeveW: [30, 33, 33, 32, 30, 27, 22], cuff: [50, 25],
    head: ["girl-head", 193, 99, 228], torso: ["girl-torso", 269, -162, -830], hand: ["girl-hand", 57, 28, 5], shoe: ["girl-shoe", 97, 26, 8], foot: { x: 18, y: 77, toe: [52, 74], heel: [-26, 75] }, shirt: "M-8,-812 L60,-800 L42,-742 L10,-770 Z", eyes: [[19, -109], [63, -110]], lid: "#EFBC97", pocket: "M160,242 L250,250 L250,345 L104,345 L104,302 Z",
    thing: (p, line) => { const g = S("g", { transform: "scale(0.2) translate(-160,-605)" }, p); S("path", { d: "M500,176 Q508,158 528,158 H718 Q746,160 738,190 L622,392 L520,470 L372,398 Z", fill: "#46545F" }, g); line(g, "M382,394 L508,180 Q516,167 532,167 H722", "#75898F", 17); S("circle", { cx: 556, cy: 230, r: 19, fill: "#2B3741" }, g);
      S("path", { d: "M126,524 C160,516 176,506 190,482 C214,440 232,404 262,380 C296,352 350,334 404,331 L374,398 C440,390 500,366 560,338 C590,324 616,336 608,356 C600,376 560,398 520,418 L630,384 C638,398 630,420 612,450 C592,488 572,532 540,562 C500,596 440,624 372,646 C312,662 250,664 192,696 C164,640 140,590 126,524 Z", fill: "#EDB893" }, g); S("path", { d: "M126,524 L150,520 C166,580 186,634 214,684 L192,696 C164,640 140,590 126,524 Z", fill: "#DB9873" }, g);
      line(g, "M478,442 C530,424 575,404 612,380", "#33414C", 11); line(g, "M306,402 L366,400 M444,456 L486,440 M448,520 C500,512 552,488 598,452 M440,582 C480,574 512,560 540,540", "#B9714C", 8); } };
  // the sailor of three hundred years ago (art/cut8.py)
  const SAILOR = { hipN: [-14, -556], hipF: [34, -560], shN: [-60, -764], shF: [76, -770], neck: [14, -814], arm: [160, 152], leg: [236, 232], trousers: ["#E9D8B9", "#D3BE97", "#B79F78"], trousersW: [52, 55, 53, 49, 46, 46, 47], sleeve: ["#34516D", "#3D5F7E", "#16242F"], farEdge: "#1B2E3E", sleeveW: [30, 37, 39, 37, 36, 34, 32], cuff: [70, 50],
    head: ["sailor-head", 170, 80, 192], torso: ["sailor-torso", 200, -98, -851], hand: ["sailor-hand", 66, 31, 6], shoe: ["sailor-foot", 120, 29, 12], foot: { x: 22, y: 88, toe: [76, 84], heel: [-22, 80] }, eyes: [[57, -102, 8, 12]], lid: "#EDB189", flat: ["sailor-flat", 126, 6, 29] };
  Object.assign(window.GPS, { puppet, walk, GIRL, SAILOR, joint });
})();
