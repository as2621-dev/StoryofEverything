const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const M = [0, 1, 2, 3, 4, 5].map(() => TR.man(G, 760, "early")), D = [0, 1].map(() => TR.beast(G, 620, "donkey"));
sc.on((t) => { M.forEach((m, i) => { const w = m.stride * (i / 6 + t * 0.5); m.walk(180 + i * 190, 1030, w, { a: i === 0 ? 0 : 1 }); }); D.forEach((d, i) => d.walk(1470, 520 + i * 510, d.stride * (0.15 + i * 0.35 + t * 0.5), {})); }, -1, B + 1);
sc.done();
