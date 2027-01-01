const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const KA = [0, 1].map(() => TR.beast(G, 620, "camel")), ZI = [0, 1].map(() => TR.beast(G, 380, "goat"));
sc.on((t) => { KA.forEach((m, i) => m.walk(420 + i * 760, 640, m.stride * (0.1 + i * .3 + t * 0.5), {})); ZI.forEach((m, i) => m.walk(330 + i * 560, 1050, m.stride * (0.1 + i * .3 + t * 0.5), {})); }, -1, B + 1);
sc.done();
