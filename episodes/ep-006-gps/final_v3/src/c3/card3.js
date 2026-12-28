// p19: the chapter card
const sc = GPS.open(PART, { date: "" }); PANELS.card(sc, { n: 3, name: "The Radio", chapter: W(20, "chapter"), at: W(20, "the radio"), out: B - A + 0.5, clock: window.EPC0 }); GPS.lit(sc, 2, W(20, "chapter")); sc.done();
