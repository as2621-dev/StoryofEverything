// c1 "card1": the chapter card. Its first picture is the last picture of the intro's five cards.
const LEN = 4.15, sc = V4.scene("card1", LEN, { date: "" });
PANELS.card(sc, { n: 1, name: "The Pigeon", chapter: 0.8, at: 2.0, out: LEN + 0.5, clock: 77.05 });
sc.done();
