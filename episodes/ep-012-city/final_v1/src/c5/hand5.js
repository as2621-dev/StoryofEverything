// p34: THE HAND: about five hundred grains, a spoonful
const sc = CITY.open(PART, { theme: "navy" }), tN = W(34, "about five hundred"), tS = W(34, "a spoonful"), H = CITY.hand(sc, { era: 5, lon: 78, lights: 330, from: 45, n: 500, at: tN - 0.35, end: tN + 1.5, say: ["500 million", "PEOPLE ON EARTH", tN + 0.6], legend: A + 0.3, earth: A }), sp = V4.pic(H.G, "city/spoon", { w: 620, ay: 0.5, shadow: true });
sc.on((t) => { const l = land(t, tS - 0.15, 0.45); sp.at(1330, 250, { s: l.s, o: l.o, r: -8 + 1.5 * Math.sin(t * 1.6) }); }, -1, B + 1); sc.done();
