// 3b. Ledger. Tyntesfield rises piece by piece on a green lawn; slow push keeps it alive; the verse card (read twice).
const lawn = C.cut(st, C.lawn(1000), { x: 730, y: 820 });
lawn.place(tl, w(122.2), { from: "bottom" });
const house = C.cut(st, C.house, { x: 730, y: 822, scale: 0.86 });
[["wingL", 122.9], ["wingR", 123.3], ["main", 123.9], ["tower", 124.6], ["spire", 125.1]].forEach(([k, t]) => {
  tl.fromTo(house.parts[k], { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "back.out(1.3)" }, w(t));
});
const name = C.lbl(st, 730, 1000, "TYNTESFIELD", w(125.7), tl, { size: 42 });
WG.push(tl, WG.world(st), w(125.9), 6.2, { scale: 1.045, origin: "33% 60%", svgOrigin: "640 650" });
const q = WG.quote(st, { x: 1110, y: 300, w: 740, text: "selling the turds of foreign birds", source: "— A RHYME OF THE DAY", size: 56 });
q.in(tl, w(128.1), "place");
C.gone(tl, w(132.75), [house, lawn, name, q]);
