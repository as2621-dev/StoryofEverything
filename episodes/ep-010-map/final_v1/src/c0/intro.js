// The channel intro, 4.4 s, on our own six notes (score: A3 D4 E4 F#4 B4 A4 at 0.10, 0.41, 0.73, 1.35, 1.66, 2.60). It starts on the last question of the opening:
// the banner's sea rises and wipes the picture, the world jumps up sheet by sheet like a pop-up book, the pelican brings today's thing (OBJ) and drops it on the compass. The push sends the compass up and the name opens; the thing goes down in the sea.
// Every film: the same 4.4 s, only OBJ changes.
const sc = COLD.open(PART, { theme: "navy" }), st = sc.st, OBJ = [190, 187, 117], T = (x) => A + x, G0 = sc.world(-1, B + 1), Q = BAN.world(sc, G0), co = BAN.compass(Q.mid, st, 110), nm = BAN.name(Q.mid), pe = BAN.pelican(Q.front, 330), ow = OBJ[0], oh = OBJ[1], om = OBJ[2];
// today's thing: the small clay map on a cord. Its size, how high it is with the cord, and how far its middle is under the top of the cord
const thing = (p, y) => { S("path", { d: `M-62,${y + 54} L0,${y + 2} L62,${y + 54}`, fill: "none", stroke: "#6B4A2B", "stroke-width": 5, "stroke-linecap": "round", "stroke-linejoin": "round" }, p); M.clay(p).all(0, 0).at(0, y + om, { s: ow / 1250 }); };
const HIT = 1.66, LET = 1.38, END = 2.6, IN = 0.4, OUT = 3.95, sheets = [...st.el.querySelectorAll(".kit-bg, .kit-vignette")]; st.chrome.style.opacity = 0;
const hang = S("g", null, pe.back), wet = S("g", null, Q.sea.rows[3].between), o2 = S("g", null, wet); thing(hang, 0); thing(o2, -om); const sp = BAN.splash(wet, 16), dust = [...Array(14)].map((_, i) => { const g = S("path", { d: "M0,-9 L7,3 L-6,6 Z", fill: ["#DDF0F6", "#FFFFFF", "#A9D2E2"][i % 3] }, Q.mid), a = (-175 + 170 * i / 13) * Math.PI / 180; return [g, Math.cos(a) * (260 + 90 * (i % 3)), Math.sin(a) * (300 + 80 * (i % 4))]; });
const fly = [[0.66, [2130, 300]], [0.95, [1720, 292]], [1.2, [1350, 268]], [LET, [1140, 252]], [1.62, [850, 226]], [1.95, [420, 160]], [2.4, [-240, 40]]], yHit = 690;
sc.on((t0) => {
  const t = t0 - A, rise = t < IN ? mix(-1, 1, E.sine(clamp(t / IN, 0, 1))) : t < OUT ? 1 - seg(t, IN + 0.03, 0.95, E.io2) : seg(t, OUT, 4.4, E.io2), on = t >= IN; sheets.forEach((e) => { e.style.visibility = on ? "visible" : "hidden"; });
  // the compass comes up out of the sea, is knocked down a little by the block and springs up to its place
  const cy = t < HIT ? mix(1010, yHit, BAN.over(clamp((t - 0.62) / 0.55, 0, 1))) : t < HIT + 0.1 ? yHit + 42 * E.out2((t - HIT) / 0.1) : mix(yHit + 42, 232, E.back ? seg(t, HIT + 0.1, HIT + 0.55, E.back) : 1), k = 1.0 - 0.13 * seg(t, HIT + 0.1, HIT + 0.55);
  Q.paint(t0, { rise, dark: !on, T: Math.max(0, t), at: 0.58, fast: 1.9, moon: [36, 6], orbit: 7, trunk: 2.1, launch: t > 1.75 ? (t - 1.75) * 1.5 : null, cy, rings: mix(0.2, 1, seg(t, HIT, HIT + 0.75, E.out3)), ro: mix(0.25, 1, seg(t, HIT, HIT + 0.3)), k: mix(1.06, 1, seg(t, IN, 2.3, E.out2)) });
  co.at(960, cy, { s: k, needle: t < HIT ? 24 * Math.sin(t * 5) : BAN.needle(t, HIT) + 24 * Math.sin(HIT * 5) * Math.exp(-4 * (t - HIT)) }); nm.paint(t, [HIT + 0.16, HIT + 0.28, HIT + 0.4, END - 0.12], 960, 470);
  // the pelican with its load; when it lets go it shoots up a little
  const p = V4.spline(clamp(t, 0.66, 2.4), fly), v = t < 0.66 || t > 2.4 ? 0 : 1; pe.fly(p[0], p[1], t, { beat: 0.9 + 2.55 * (t - 0.66) + 0.5 * seg(t, LET, LET + 0.4), tilt: -4 + 9 * seg(t, LET - 0.05, LET + 0.35), o: v });
  const th = (t < LET ? 13 * Math.exp(-0.6 * (t - 0.66)) * Math.cos(5.4 * (t - 0.66)) + 5 : 0); V4.xf(hang, -0.52 * 330, 0.05 * 330, { r: th, o: t < LET ? v : 0 });
  // the block: falls, bounces off the compass, tumbles over the name's edge into the sea
  const by = 252 + 0.05 * 330 + oh, x0 = 1140 - 0.52 * 330, top = yHit - 110; let X = 960, Y, r = 0; const w = t - HIT, wl = (t0) => Q.sea.y(3, 1196, t0);
  if (t < HIT) { const u = clamp((t - LET) / (HIT - LET), 0, 1); X = mix(x0, 972, u); Y = mix(by, top + 6, u * u); r = 4 * (1 - u); } else { X = 972 + 246 * w; Y = top + 6 - 690 * w + 1290 * w * w; r = 170 * w; }
  const wet0 = HIT + 0.935, wt = t - wet0; if (wt > 0) { X = 972 + 246 * 0.935 + 5 * wt; Y = wl(t0) + 26 + 80 * Math.exp(-3.4 * wt) * Math.cos(8.5 * wt) * (wt < 0.05 ? wt / 0.05 : 1) + 260 * seg(wt, 0.3, 1.05, E.in2); r = 8 * Math.sin(2.1 * wt) + (170 * 0.935 - 360 * 0) * Math.exp(-5 * wt); }
  V4.xf(o2, X, Y - (oh - om) + (t > OUT ? 230 * seg(rise, 0, 0.9, E.sine) : 0), { r: r > 180 ? r - 360 : r, o: t >= LET && t < 4.4 ? 1 : 0 });
  dust.forEach((d) => { const w2 = w, a = w2 > 0 && w2 < 0.5 ? 1 : 0; V4.xf(d[0], 972 + d[1] * w2 * 1.2, top + d[2] * w2 * 1.2 + 900 * w2 * w2, { r: 400 * w2, s: 1.5 * (1 - w2), o: a }); });
  sp.paint(t, wet0, 972 + 246 * 0.935, wl(A + wet0) + 6);
}, -1, B + 1);
sc.done();
