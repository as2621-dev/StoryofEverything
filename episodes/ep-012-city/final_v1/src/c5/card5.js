// p32: the chapter card
const sc = CITY.open(PART, { active: -1 }); PANELS.card(sc, { n: 5, name: "The Bread", chapter: W(32, "chapter"), at: W(32, "the bread"), out: B - A + 0.5, clock: window.EPC0 }); sc.done();
