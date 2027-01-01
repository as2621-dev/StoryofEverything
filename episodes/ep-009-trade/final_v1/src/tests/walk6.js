const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const NA = ["friend1b", "friend2b", "courier", "venturefree"], MA = NA.map((n) => TR.man(G, 820, n));
sc.on((t) => { MA.forEach((m, i) => m.walk(260 + i * 460, 960, m.stride * (0.1 + t * 0.5), { a: 1 })); }, -1, B + 1);
sc.done();
