/* ep-007 cut v2: jointed paper puppets. window.PUP, load after v7/cold.js and v8/sizes.js. Pure functions of time and distance, like the rest of the library.
 * A limb is two pictures: the upper one turns at the hip or shoulder, the lower one at the knee or elbow. Where the hand or foot has to be is given; the joint between is worked out (ik).
 *   PUP.horse(parent, h, {grey})     .walk(x, y, way, {dir, load, o})     way = how far it has walked, in px: a planted hoof never slides. h = height at the withers
 *                                    .pt([fx, fy]) after walk: where a point of the body picture is now, in the horse's own system
 *   PUP.wagon(parent, w, {ice})      .roll(x, y, way)                     the wheels turn by way / radius; ice: how many of the blocks lie on it; pole: false = without the pole in front (life.js draws shafts to the harness)
 *   PUP.man(parent, h, {who, head})  .walk(x, y, way, {dir, carry})  .pose(x, y, {feet, hands, lean, dip, nod, dir})
 *   PUP.child(parent, h)             the child of the staircase with its lantern: .walk(x, y, way), .pose(...), .stairs(st, s, t)
 *   PUP.leg3, PUP.gait           a leg with an ankle and the step of a person (also for v8/folk.js)
 *   PUP.tool(parent, "t-saw", len)   .at(x, y, {r})                       a tool, held at its grip
 *   PUP.pelican(parent, w)           .fly(x, y, beats, {...})                                                                                                      */
(function () {
  "use strict";
  var S = V4.S, E = V4.E, f2 = V4.f2, mix = V4.mix, clamp = V4.clamp, op = V4.op, seg = V4.seg, D2 = Math.PI / 180, TAU = Math.PI * 2;
  var fr = function (v) { return v - Math.floor(v); };

  // one picture held at the hinge a; b is where the next piece hangs. a, b: parts of the picture (0..1); k: size of one picture px
  function piece(parent, name, a, b, k, flip) { // flip: the picture is mirrored at its hinge
    var z = window.V4_SIZES[name]; if (!z) throw new Error("PUP: no picture " + name);
    var w = z[1] * k, h = z[2] * k, g = S("g", null, parent); S("image", { href: "assets/" + z[0], x: f2(-a[0] * w), y: f2(-a[1] * h), width: f2(w), height: f2(h), preserveAspectRatio: "none", transform: flip ? "scale(-1,1)" : null }, g); if (flip) w = -w;
    var vx = (b[0] - a[0]) * w, vy = (b[1] - a[1]) * h, a0 = Math.atan2(vy, vx);
    return { g: g, L: Math.hypot(vx, vy), a0: a0, w: w, h: h, a: a, b: b, turn: 0,
      to: function (P, Q) { this.turn = Math.atan2(Q[1] - P[1], Q[0] - P[0]) - a0; g.setAttribute("transform", "translate(" + f2(P[0]) + "," + f2(P[1]) + ") rotate(" + f2(this.turn / D2) + ")"); return this; },
      at: function (x, y, r) { this.turn = (r || 0) * D2; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ") rotate(" + f2(r || 0) + ")"); return this; },
      // where a point of the picture is now, seen from the hinge (after to/at)
      pt: function (q) { var x = (q[0] - a[0]) * w, y = (q[1] - a[1]) * h, c = Math.cos(this.turn), s = Math.sin(this.turn); return [x * c - y * s, x * s + y * c]; } };
  }
  // the joint between H and F; bend 1: it points forward (to the right), -1: backward
  function ik(H, F, L1, L2, bend) {
    var dx = F[0] - H[0], dy = F[1] - H[1], d = Math.max(1, Math.hypot(dx, dy)), D = clamp(d, Math.abs(L1 - L2) * 1.02 + 1, (L1 + L2) * 0.9995), c = clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1), q = Math.atan2(dy, dx) - bend * Math.acos(c);
    return { J: [H[0] + L1 * Math.cos(q), H[1] + L1 * Math.sin(q)], F: d > D ? [H[0] + dx * D / d, H[1] + dy * D / d] : F };
  }
  function limb(parent, up, lo, bend) { // two pieces; the lower one lies over the upper one
    return { up: up, lo: lo, L: up.L + lo.L, set: function (H, F) { var q = ik(H, F, up.L, lo.L, bend); up.to(H, q.J); lo.to(q.J, q.F); return q; }, show: function (o) { op(up.g, o); op(lo.g, o); } };
  }
  // where a foot is in its step: p 0..1; the first part of the step (duty) it stands on the ground and moves back under the body, then it swings forward
  function foot(p, duty, step, lift, peak) {
    p = fr(p); if (p < duty) return { x: step * (0.5 - p / duty), y: 0, u: 0, down: true, p: p / duty };
    var u = (p - duty) / (1 - duty), e = 0.5 - 0.5 * Math.cos(Math.PI * u); return { x: step * (e - 0.5), y: -lift * Math.sin(Math.PI * Math.pow(u, peak || 0.8)), u: u, down: false, p: u };
  }

  // ------------------------------------------------------------------ the horse
  // h: from the ground to the withers. The picture's own measures: withers y .36 of the body picture, barrel down to .97
  function horse(parent, h, o) {
    o = o || {}; var c = o.grey ? "g" : "h", g = S("g", null, parent), Kb = h / 830, kl = Kb * 0.93, sh = o.shadow === false ? null : S("ellipse", { rx: f2(h * 0.62), ry: f2(h * 0.045), fill: "#22303A", opacity: 0.16 }, g);
    var fore = function (p, d) { return limb(p, piece(p, c + "-fore1" + d, [0.5, 0.2], [0.45, 0.88], kl), piece(p, c + "-fore2" + d, [0.45, 0.11], [0.62, 1.0], kl), 1); };
    var hind = function (p, d) { return limb(p, piece(p, c + "-hind1" + d, [0.6, 0.3], [0.27, 0.86], kl * 1.03), piece(p, c + "-hind2" + d, [0.6, 0.13], [0.46, 1.0], kl * 1.02), -1); };
    var far = S("g", null, g), tl = S("g", null, g), bodyG = S("g", null, g), near = S("g", null, g);
    var FF = fore(far, "-d"), FH = hind(far, "-d"), tail = piece(tl, c + "-tail", [0.13, 0.06], [0.7, 0.9], Kb * 0.8, true), body = piece(bodyG, c + "-body", [0.4, 0.62], [0.9, 0.62], Kb), NH = hind(near, ""), NF = fore(near, "");
    var step = h * 0.54, duty = 0.62, stride = step / duty, W = body.w, H = body.h, top = -(h) + (0.62 - 0.36) * H; // the body's hinge above the ground
    var hy = top, api = { g: g, h: h, stride: stride, W: W, body: body, pt: function (q) { var p = body.pt(q); return [p[0], p[1] + hy]; },
      // points of the harness, in the horse's own system: where a shaft or a rope is fixed
      hook: [(0.17 - 0.4) * W, top + (0.77 - 0.62) * H], chest: [(0.66 - 0.4) * W, top + (0.7 - 0.62) * H], mouth: [(0.92 - 0.4) * W, top + (0.52 - 0.62) * H],
      walk: function (x, y, way, q) {
        q = q || {}; var ph = way / stride, a = q.a == null ? 1 : q.a, load = q.load || 0, dip = h * (0.012 * a * Math.cos(2 * TAU * ph) - mix(0.033, 0.01, a)), tilt = (0.7 * Math.sin(2 * TAU * ph + 0.6) + load * 1.1) * a - mix(1.4, 0.5, a); hy = top + dip; // standing: up on straight legs
        g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")" + (q.dir < 0 ? " scale(-1,1)" : "")); if (q.o != null) op(g, q.o);
        body.at(0, top + dip, tilt); tail.at.apply(tail, (function () { var p = body.pt([0.035, 0.5]); return [p[0], p[1] + top + dip, -6 + 5 * Math.sin(TAU * ph * 0.5 + 1) + tilt]; })());
        var put = function (L, root, off, rest, bh) { var p = body.pt(root), R = [p[0], p[1] + top + dip], f = foot(ph + off, duty, step, h * (bh ? 0.1 : 0.12), bh ? 0.75 : 0.85), X = rest + mix(0, f.x, a), Y = f.y * a; R[0] += (bh ? 0.1 : 0.28) * f.x * a; L.set(R, [X, Y]); };
        var rf = (0.605 - 0.4) * W, rh = (0.115 - 0.4) * W;
        put(NH, [0.125, 0.7], 0, rh - h * 0.02, 1); put(NF, [0.605, 0.83], 0.25 - 0.5 + 0.5, rf, 0); put(FH, [0.16, 0.7], 0.5, rh + h * 0.035, 1); put(FF, [0.645, 0.83], 0.75, rf + h * 0.04, 0);
        return api; } };
    return api;
  }

  // ------------------------------------------------------------------ the wagon: its big back wheel left, its small front wheel right; it drives to the right
  function wagon(parent, w, o) {
    o = o || {}; var g = S("g", null, parent), Z = window.V4_SIZES, k = w / Z["wagon-body"][1], hB = Z["wagon-body"][2] * k, rb = w * 0.105, rs = w * 0.088, yB = -rb * 1.32, sh = S("ellipse", { cx: f2(-w * 0.03), rx: f2(w * 0.46), ry: f2(w * 0.022), fill: "#22303A", opacity: 0.16 }, g);
    var fw = [S("g", null, g), S("g", null, g)], load = S("g", null, g), bd = S("g", null, g), nw = [S("g", null, g), S("g", null, g)], im = function (p, n, x, y, ww, hh, f) { return S("image", { href: "assets/" + Z[n][0], x: f2(x), y: f2(y), width: f2(ww), height: f2(hh), preserveAspectRatio: "none" }, p); };
    var wh = [["wheel-big", rb, -w * 0.31], ["wheel-small", rs, w * 0.17]];
    fw.forEach(function (q, i) { var r = wh[i][1] * 0.97; im(q, wh[i][0], -r, -r, 2 * r, 2 * r); S("circle", { r: f2(r), fill: "#1C160F", opacity: 0.45 }, q); }); nw.forEach(function (q, i) { var r = wh[i][1]; im(q, wh[i][0], -r, -r, 2 * r, 2 * r); });
    var wb = im(bd, "wagon-body", -w / 2, yB - hB * 0.62, w, hB), bl = []; if (o.pole === false) { var cs = V4.stageOf(parent), ci = "pup-wg" + cs.ctx.id + "-" + (wagon.n = (wagon.n || 0) + 1); S("path", { d: "M" + f2(-w) + "," + f2(-w) + " H" + f2(w * 0.6) + " V" + f2(yB - hB * 0.1) + " H" + f2(w * 0.17) + " V" + f2(w) + " H" + f2(-w) + " Z" }, S("clipPath", { id: ci }, cs.ctx.defs)); wb.setAttribute("clip-path", "url(#" + ci + ")"); } if (o.ice) { var r = Kit.rng("wag"); [[-0.36, 0], [-0.24, 0], [-0.12, 0], [0, 0], [0.11, 0], [-0.3, 1], [-0.175, 1], [-0.05, 1], [0.06, 1], [-0.23, 2], [-0.1, 2]].forEach(function (q, i) { var bw = w * (0.122 + 0.014 * r()), bh = w * (0.07 + 0.012 * r()); bl.push([COLD.ice(load, bw, bh, { rough: o.rough !== false, seed: "wg" + i, flat: true }), q[0] * w, yB - hB * 0.3 - q[1] * w * 0.066, (r() - 0.5) * 7]); }); }
    var api = { g: g, w: w, bed: yB - hB * 0.3, bl: bl, front: [w * 0.47, yB - hB * 0.16], wheels: wh, roll: function (x, y, way, q) {
      q = q || {}; var b = 1.4 * Math.sin(way / 23) + 1.1 * Math.sin(way / 9.7); g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")" + (q.dir < 0 ? " scale(-1,1)" : "")); if (q.o != null) op(g, q.o);
      [fw, nw].forEach(function (L, j) { L.forEach(function (e, i) { var W = wh[i]; e.setAttribute("transform", "translate(" + f2(W[2] + (j ? 0 : w * 0.022)) + "," + f2(-W[1] - (j ? 0 : w * 0.008)) + ") rotate(" + f2(way / W[1] / D2 + i * 20 + j * 13) + ")"); }); });
      bd.setAttribute("transform", "translate(0," + f2(b) + ")"); load.setAttribute("transform", "translate(0," + f2(b) + ")"); bl.forEach(function (e, i) { var u = q.ice == null ? 1 : clamp(q.ice - i, 0, 1); e[0].at(e[1], e[2] - 60 * (1 - u), { r: e[3], o: u > 0 ? Math.min(1, u * 3) : 0 }); }); return api; } };
    return api;
  }

  // ------------------------------------------------------------------ how people walk
  // one leg: thigh, shin and a shoe that turns at the ankle, so that it lies flat on the ground while the leg swings over it. Shin and shoe are one picture (l2), each with a clip of its own. set(hip, [x, y, angle of the shoe]); without the angle the shoe keeps its place on the shin
  // q.an: r = half the width of the leg at the ankle, shin = its lower edge from front to back, shoe = the upper edge of the shoe from back to front (parts of the picture; the shin goes on a little under the instep, so that no gap opens there), under: the trouser leg hangs over the shoe; skin: [x0, x1, y0, y1, colour, colour of the far leg], a bare ankle that goes on under the trouser leg
  var nLeg = 0;
  function leg3(g, q, d, kl) {
    var up = piece(g, q.l1 + d, q.a1, q.b1, kl), lo = piece(g, q.l2 + d, q.a2, q.b2, kl), w = lo.w, h = lo.h, n = q.an, defs = V4.stageOf(g).ctx.defs, id = "leg-" + V4.stageOf(g).ctx.id + "-" + (++nLeg), P = function (L, o) { return "M" + L.map(function (v) { return f2((v[0] - o[0]) * w) + "," + f2((v[1] - o[1]) * h); }).join(" L") + " Z"; };
    var clip = function (k, L, o) { var c = S("clipPath", { id: id + k }, defs); S("path", { d: P(L, o) }, c); if (n.r) S("circle", { cx: f2((q.b2[0] - o[0]) * w), cy: f2((q.b2[1] - o[1]) * h), r: f2(n.r * w) }, c); return "url(#" + id + k + ")"; };
    lo.g.firstChild.setAttribute("clip-path", clip("a", [[-0.2, -0.1], [1.2, -0.1]].concat(n.shin), q.a2));
    var ft = S("g", null, g), k = n.skin; if (k) S("path", { d: P([[k[0], k[2]], [k[1], k[2]], [k[1], k[3]], [k[0], k[3]]], q.b2), fill: k[d ? 5 : 4] }, ft); var z = window.V4_SIZES[q.l2 + d]; S("image", { href: "assets/" + z[0], x: f2(-q.b2[0] * w), y: f2(-q.b2[1] * h), width: f2(w), height: f2(h), preserveAspectRatio: "none", "clip-path": clip("b", n.shoe.concat([[1.2, 1.1], [-0.2, 1.1]]), q.b2) }, ft); if (n.under) g.insertBefore(ft, lo.g);
    var e = function (v) { return [(v[0] - q.b2[0]) * w, (v[1] - q.b2[1]) * h]; }, H = e(q.heel), T = e(q.toe), flat = -Math.atan2(T[1] - H[1], T[0] - H[0]), L = limb(g, up, lo, 1);
    return { up: up, lo: lo, L: L.L, heel: rot(H, flat), toe: rot(T, flat), set: function (hip, a) { var r = L.set(hip, a); ft.setAttribute("transform", "translate(" + f2(r.F[0]) + "," + f2(r.F[1]) + ") rotate(" + f2((a[2] == null ? lo.turn : flat + a[2]) * 180 / Math.PI) + ")"); return r; } };
  }
  function rot(v, a) { var c = Math.cos(a), s = Math.sin(a); return [v[0] * c - v[1] * s, v[0] * s + v[1] * c]; }
  // the step of a person: L from hip to ankle; heel, toe seen from the ankle when the shoe lies flat (leg3 has them); step in px, stride = the way for two steps. foot(p) -> [x, y, angle] of the ankle, hip(p) its height
  function gait(L, heel, toe, h, step) {
    var duty = 0.6, ball = [toe[0] * 0.74, toe[1]], sole = heel[1], HS = 0.27, TO = 0.66;
    // the ankle when the shoe stands on its heel (a < 0), flat, or on its ball (a > 0); x: where the ankle is when the shoe lies flat
    var ground = function (x, a) { var v = a < 0 ? heel : ball, r = rot(v, a); return [x + v[0] - r[0], -r[1], a]; };
    // one foot in its step, p 0..1: it lands on the heel, lies flat while the body passes over it, rolls off over the ball, swings forward with the toes just above the ground
    var foot = function (p) {
      p -= Math.floor(p); if (p < duty) { var s = p / duty; return ground(step * (0.5 - s), s < 0.17 ? -HS * Math.pow(1 - s / 0.17, 1.4) : s > 0.56 ? TO * Math.pow((s - 0.56) / 0.44, 1.5) : 0); }
      var u = (p - duty) / (1 - duty), P = ground(-step / 2, TO), Q = ground(step / 2, -HS), m = -0.42 * step, u2 = u * u, u3 = u2 * u, a = V4.track(u, [[0, TO], [0.16, TO * 1.12, V4.E.out2], [0.56, 0.02, V4.E.io2], [0.86, -HS * 1.05, V4.E.io2], [1, -HS, V4.E.io2]]), low = Math.max(rot(heel, a)[1], rot(toe, a)[1]);
      return [(2 * u3 - 3 * u2 + 1) * P[0] + (u3 - 2 * u2 + u) * m + (3 * u2 - 2 * u3) * Q[0] + (u3 - u2) * m, Math.min(mix(P[1], Q[1], u) - h * 0.03 * Math.sin(Math.PI * Math.pow(u, 0.75)), -low - h * 0.012 * Math.sin(Math.PI * u)), a]; };
    // his hips: highest when the leg under him stands upright, lowest when both feet are on the ground. (They used to stay low all the time: he seemed to sit on an invisible chair. Seen in the final check, 30 December 2026)
    var top = function (A, e) { return A[1] - Math.sqrt(Math.max(1, e * e * L * L - A[0] * A[0])); }, yM = top(foot(0.28), 0.991), yT = top(foot(0), 0.993), vA = (yT - yM) / 1.809, hip = function (ph) { return yM + vA - vA * Math.cos(2 * TAU * (ph - 0.3)); };
    return { stride: step / duty, foot: foot, hip: hip, sole: sole };
  }

  // ------------------------------------------------------------------ people
  var KIT = {
    // proportions: scale of the legs, arms and head against the coat; joints as parts of each picture
    man: { kl: 0.86, ka: 0.92, kh: 0.92, torso: { hip: [0.45, 0.9], sh: [0.235, 0.27], sh2: [0.45, 0.27], neck: [0.5, 0.075] }, head: [0.46, 0.7], leg1: [[0.5, 0.16], [0.5, 0.88]], leg2: [[0.36, 0.16], [0.27, 0.86]], heel: [0.07, 0.985], toe: [0.93, 1.0], arm1: [[0.52, 0.17], [0.45, 0.85]], arm2: [[0.36, 0.15], [0.7, 0.9]] },
    child: { kl: 0.74, ka: 0.86, kh: 1.06, torso: { hip: [0.5, 0.88], sh: [0.4, 0.3], sh2: [0.62, 0.3], neck: [0.58, 0.1] }, head: [0.42, 0.9], leg1: [[0.5, 0.18], [0.5, 0.88]], leg2: [[0.36, 0.14], [0.3, 0.86]], heel: [0.06, 0.985], toe: [0.97, 0.995], an: { r: 0, shin: [[1.2, 0.69], [0.555, 0.692], [0.44, 0.704], [0.3, 0.71], [0.13, 0.704], [0.02, 0.692], [-0.2, 0.69]], shoe: [[-0.2, 0.73], [0.125, 0.73], [0.125, 0.7], [0.45, 0.7], [0.45, 0.717], [1.2, 0.717]], under: true, skin: [0.135, 0.435, 0.6, 0.715, "#9B694F", "#6F4D39"] }, step: 0.7, arm1: [[0.58, 0.18], [0.45, 0.86]], arm2: [[0.36, 0.16], [0.72, 0.9]] }
  };
  KIT.tudor = { kl: 0.91, ka: 0.9, kh: 0.82, torso: { hip: [0.46, 0.575], sh: [0.255, 0.24], sh2: [0.46, 0.24], neck: [0.5, 0.05] }, head: [0.56, 0.7], leg1: [[0.49, 0.176], [0.44, 0.85]], leg2: [[0.29, 0.135], [0.26, 0.86]], heel: [0.05, 0.985], toe: [0.95, 0.985], arm1: [[0.54, 0.2], [0.42, 0.83]], arm2: [[0.37, 0.155], [0.67, 0.875]] };
  function person(parent, h, o) {
    o = o || {}; var q = KIT[o.kit || "man"], n = o.who || "a", legs = o.legs || (n === "c" ? "b" : n), Z = window.V4_SIZES, g = S("g", null, parent), px = function (nm, a, b) { var z = Z[nm]; return Math.hypot((b[0] - a[0]) * z[1], (b[1] - a[1]) * z[2]); };
    var T = q.torso, tl = Z[n + "-torso"], tH = (T.hip[1] - T.neck[1]) * tl[2], hd = o.head || (n === "c" ? "b-head" : n + "-head"), l1 = px(legs + "-leg1", q.leg1[0], q.leg1[1]) * q.kl, l2 = (1 - q.leg2[0][1]) * Z[legs + "-leg2"][2] * q.kl, hh = Z[hd][2] * q.kh * (o.hk || 1) * (o.head ? 0.66 : 0.63) , K = h / (tH + (l1 + l2) * 0.985 + hh);
    var sh = o.shadow === false ? null : S("ellipse", { rx: f2(h * 0.2), ry: f2(h * 0.022), fill: "#22303A", opacity: 0.17 }, g), fA = S("g", null, g), fL = S("g", null, g), held0 = S("g", null, g), tG = S("g", null, g), held = S("g", null, g), nA = S("g", null, g);
    var leg = function (p, d) { return q.an ? leg3(p, { l1: legs + "-leg1", l2: legs + "-leg2", a1: q.leg1[0], b1: q.leg1[1], a2: q.leg2[0], b2: q.leg2[1], heel: q.heel, toe: q.toe, an: q.an }, d, K * q.kl) : limb(p, piece(p, legs + "-leg1" + d, q.leg1[0], q.leg1[1], K * q.kl), piece(p, legs + "-leg2" + d, q.leg2[0], q.leg2[1], K * q.kl), 1); }, arm = function (p, d) { return limb(p, piece(p, n + "-arm1" + d, q.arm1[0], q.arm1[1], K * q.ka), piece(p, n + "-arm2" + d, q.arm2[0], q.arm2[1], K * q.ka), -1); };
    var FA = arm(fA, "-d"), FL = leg(fL, "-d"), NL = leg(fL, ""), hG = S("g", null, tG), head = piece(hG, hd, o.neck || (o.head ? [0.5, 0.86] : q.head), [0.5, 0.1], K * q.kh * (o.hk || 1)), torso = piece(tG, n + "-torso", T.hip, T.neck, K), NA = arm(nA, "");
    if (o.head) tG.insertBefore(torso.g, hG); // these heads have a bare neck: it goes into the collar from above
    var hipY = -(NL.up.L + (1 - q.leg2[0][1]) * NL.lo.h) * 0.985, step = (NL.up.L + NL.lo.L) * 0.95, duty = 0.6, stride = step * 0.86 / duty, G = q.an ? gait(NL.L, NL.heel, NL.toe, h, NL.L * q.step) : null; if (G) stride = G.stride; // walk() steps 0.86 * step far: with this stride a planted boot does not slide
    // a planted boot: the ankle is put so high that heel or toe just touches the ground (x: where the ankle is, y: the ground there, lift: how far off it)
    var plant = function (L, H, x, y, lift, roll) { var A = [x, y - 0.14 * L.lo.h - lift], i, d; for (i = 0; i < 4; i++) { L.set(H, A); var a = L.lo.pt(q.heel), b = L.lo.pt(q.toe), e = L.lo.pt(q.leg2[1]); d = Math.max(a[1], b[1]) - e[1]; A = [x, y - lift - d]; } L.set(H, A); };
    var api = { g: g, h: h, K: K, held: held, back: held0, stride: stride, step: step, hipY: hipY, sh: null, hand: null, torso: torso, head: head, NL: NL, FL: FL, NA: NA, FA: FA,
      // feet: [[x, y], [x, y]] near and far, seen from x, y; lift: [near, far]; hands: [[x, y] or null, ...]; lean in degrees; dip: how much lower the hips are; bend of the arms
      pose: function (x, y, p) {
        p = p || {}; g.setAttribute("transform", "translate(" + f2(x) + "," + f2(y) + ")" + (p.dir < 0 ? " scale(-1,1)" : "")); if (p.o != null) op(g, p.o);
        var H = [p.hx || 0, hipY + (p.dip || 0)], F = p.feet || [[h * 0.02, 0], [-h * 0.02, 0]], L = p.lift || [0, 0], lean = p.lean || 0; torso.at(H[0], H[1], lean); if (sh) { sh.setAttribute("cx", f2((F[0][0] + F[1][0]) / 2)); sh.setAttribute("cy", f2(Math.max(F[0][1], F[1][1]))); op(sh, p.shadow == null ? 0.17 : p.shadow); }
        if (p.ankles) { NL.set(H, p.ankles[0]); FL.set([H[0] + h * 0.012, H[1]], p.ankles[1]); } else { plant(NL, H, F[0][0], F[0][1], L[0]); plant(FL, [H[0] + h * 0.012, H[1]], F[1][0], F[1][1], L[1]); }
        var ne = torso.pt(T.neck), s1 = torso.pt(T.sh), s2 = torso.pt(T.sh2), N = [H[0] + ne[0], H[1] + ne[1]], A1 = [H[0] + s1[0], H[1] + s1[1]], A2 = [H[0] + s2[0], H[1] + s2[1]]; head.at(N[0], N[1], (p.nod || 0) + lean * 0.35);
        var rest = [[A1[0] + h * 0.03 + lean * h * 0.002, A1[1] + NA.L * 0.96], [A2[0] - h * 0.01 + lean * h * 0.002, A2[1] + FA.L * 0.96]], M = p.hands || [null, null]; var b = p.bend || [-1, -1];
        [[NA, A1, M[0] || rest[0]], [FA, A2, M[1] || rest[1]]].forEach(function (a) { a[0].set(a[1], a[2]); }); api.sh = [A1, A2]; api.hip = H; api.neck = N; return api; },
      // walking: way px; carry: the hands are given (they hold something) instead of swinging
      walk: function (x, y, way, p) {
        p = p || {}; var a = p.a == null ? 1 : p.a, ph = way / stride, f = [foot(ph, duty, step * 0.86, h * 0.055, 0.8), foot(ph + 0.5, duty, step * 0.86, h * 0.055, 0.8)], c = Math.cos(2 * TAU * (ph + 0.06)), dip = (h * 0.012 - h * 0.010 * c) * a, lean = (p.lean == null ? 2.5 : p.lean), sw = Math.sin(TAU * (ph + 0.2)), an = null;
        if (G) { an = [G.foot(ph), G.foot(ph + 0.5)].map(function (A, i) { return [mix(i ? -0.02 * h : 0.02 * h, A[0], a), mix(-G.sole, A[1], a), A[2] * a]; }); f = [{ x: an[0][0], y: 0 }, { x: an[1][0], y: 0 }]; dip = (G.hip(ph) - hipY) * a; sw = -Math.cos(TAU * (ph + 0.03)); } // the arm swings against the leg on its side
        api.pose(x, y, Object.assign({ feet: [[f[0].x * a, 0], [f[1].x * a, 0]], lift: [-f[0].y * a, -f[1].y * a], dip: dip, lean: lean, nod: p.nod == null ? 1.4 * Math.sin(2 * TAU * ph) * a : p.nod, dir: p.dir, o: p.o, ankles: an }, p.extra || {}));
        var A = api.sh, L = NA.L, reach = function (s, u, k) { var q = (6 + 25 * u * a) * D2; return [s[0] + Math.sin(q) * L * k, s[1] + Math.cos(q) * L * k]; }, M = p.hands || [null, null];
        NA.set(A[0], M[0] || reach(A[0], sw, 0.955)); FA.set(A[1], M[1] || reach(A[1], -sw, 0.955)); return api; } };
    return api;
  }
  // a child or a man on stairs: s = steps gone (may be a fraction), st: { pos(s) -> [x, y] of the middle of step s, dir }, seen from the group the puppet lies in. Each boot stands on its own step; the other one passes it and lands one step further
  function stairs(P, s, pos, dir, q) {
    q = q || {}; var n = Math.floor(s), u = s - n, k = P.h, e = E.io2(clamp((u - 0.12) / 0.76, 0, 1)), a = pos(n), b = pos(n + 1), c = pos(n - 1), near = ((n % 2) + 2) % 2 === 0; // the boot that swings goes from step n-1 to step n+1, the other one stands on step n
    var sx = mix(c[0], b[0], e), sy = mix(c[1], b[1], e), lift = k * 0.07 * Math.sin(Math.PI * e), hx = mix(mix(c[0], a[0], 0.62), mix(a[0], b[0], 0.62), E.io2(u)), hy = mix(a[1], b[1], E.io2(clamp((u - 0.3) / 0.7, 0, 1))), sw = Math.sin(Math.PI * (u - 0.5)) * (near ? 1 : -1);
    var F1 = [(sx - hx) * dir, sy - hy], F2 = [(a[0] - hx) * dir, a[1] - hy]; P.pose(hx, hy, Object.assign({ dir: dir, feet: near ? [F1, F2] : [F2, F1], lift: near ? [lift, 0] : [0, lift], dip: k * 0.03 + k * 0.012 * Math.cos(2 * Math.PI * u), lean: 3, nod: q.nod == null ? 7 : q.nod, shadow: 0 }, q.extra || {}));
    var A = P.sh, L = P.NA.L, D = Math.PI / 180, reach = function (z, v) { var g = (6 + 20 * v) * D; return [z[0] + Math.sin(g) * L * 0.95, z[1] + Math.cos(g) * L * 0.95]; }, M = q.hands || [null, null]; P.NA.set(A[0], M[0] ? M[0](A[0]) : reach(A[0], -sw)); P.FA.set(A[1], M[1] ? M[1](A[1]) : reach(A[1], sw)); return P; }
  // a tool as one picture: grip = the point that is held (parts of the picture), len = its height in px; r in degrees
  function tool(parent, name, len, grip) { var z = window.V4_SIZES[name], k = len / z[2], p = piece(parent, name, grip || [0.5, 0.06], [grip ? grip[0] : 0.5, 1], k); return { g: p.g, p: p, len: len, at: function (x, y, r, o) { p.at(x, y, r); if (o != null) op(p.g, o); return this; }, pt: function (q) { return p.pt(q); } }; }

  window.PUP = { stairs: stairs, tudor: function (p, h, o) { return person(p, h, Object.assign({ kit: "tudor", who: "u" }, o || {})); }, piece: piece, ik: ik, limb: limb, foot: foot, horse: horse, wagon: wagon, leg3: leg3, gait: gait, man: function (p, h, o) { return person(p, h, o); }, child: function (p, h, o) { return person(p, h, Object.assign({ kit: "child", who: "k" }, o || {})); }, tool: tool, fr: fr };
})();
