const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const N = ["driver", "villager", "guard", "legion", "indusman", "indian", "camelman", "worker"];
const M = N.map((n) => TR.man(G, 620, n));
sc.on((t) => { M.forEach((m, i) => m.walk(150 + i * 235, 960, m.stride * (0.1 + t * 0.5), { a: 1 })); }, -1, B + 1);
sc.done();
