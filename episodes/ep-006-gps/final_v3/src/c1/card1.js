// p5: the chapter card. Its picture lives (v6/panels6.js): the star twinkles and flares on its name, its light lies on the water, the ship sails and rocks
const sc = GPS.open(PART, { date: "" }); PANELS.card(sc, { n: 1, name: "The Star", chapter: W(5, "chapter"), at: W(5, "the star"), out: B - A + 0.5, clock: window.EPC0 }); GPS.lit(sc, 0, W(5, "chapter")); sc.done();
