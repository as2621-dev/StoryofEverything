// p13: the chapter card. Its picture lives (v6/panels6.js): the clouds drift, the ship sails and rocks, the hands go round
const sc = GPS.open(PART, { date: "" }); PANELS.card(sc, { n: 2, name: "The Clock", chapter: W(13, "chapter"), at: W(13, "the clock"), out: B - A + 0.5, clock: window.EPC0 }); GPS.lit(sc, 1, W(13, "chapter")); sc.done();
