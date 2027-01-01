// p3: Nora, nine, does not want to turn off the light. A cloud goes over the moon, and something dark over the roofs
const sc = COLD.open(PART, {}), st = sc.st, G0 = sc.world(-1, B + 1), cm = S("g", null, G0), R = SLP.room(sc, cm, { pic: "s/bed-awake", seed: "nora" }), nm = V4.tag(G0, "Nora", { size: 54 }), age = V4.tag(G0, "9 years old", { size: 30, font: "mono" });
sc.on((t) => {
  const k = mix(1.0, 1.07, seg(t, A, B, E.sine)); cm.setAttribute("transform", "translate(960,600) scale(" + k.toFixed(4) + ") translate(-960,-600)");
  R.paint(t, { night: 1, lamp: 1, moon: 0.3, clock: 9 * 60 + 40 + (t - A) / 60, breathe: 0.4, cloud: track(t, [[W(3, "something"), -420], [B, 300]]) });
  const n = land(t, W(3, "nora"), 0.45), a = land(t, W(3, "nine"), 0.4), out = 1 - seg(t, W(3, "several") - 0.2, W(3, "several") + 0.3); nm.at(560, 250, { s: n.s, o: n.o * out }); age.at(560, 330, { s: a.s, o: a.o * out });
});
sc.done();
