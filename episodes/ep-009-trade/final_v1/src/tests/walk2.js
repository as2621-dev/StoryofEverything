const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const N = ["earlyw", "man2", "woman2", "fish", "fur", "mother"];
const M = N.map((n) => TR.man(G, 700, n)), L = N.map((n) => TR.man(G, 700, n));
sc.on((t) => { M.forEach((m, i) => m.walk(170 + i * 310, 1040, m.stride * (0.1 + t * 0.5), { a: 1 })); L.forEach((m, i) => { m.walk(170 + i * 310, 1040, 0, { a: 0 }); }); }, -1, B + 1);
sc.done();
