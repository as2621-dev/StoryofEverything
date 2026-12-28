// p26: the chapter card
const sc = GPS.open(PART, { date: "" }); PANELS.card(sc, { n: 4, name: "The Satellite", chapter: W(27, "chapter"), at: W(27, "the satellite"), out: B - A + 0.5, clock: window.EPC0 }); GPS.lit(sc, 3, W(27, "chapter")); sc.done();
