const sc = COLD.open(PART, {}), G = sc.world(-1, B + 1);
const NA = ["son1", "son2", "meg", "daughter"], MA = NA.map((n) => TR.man(G, 620, n)), BR = TR.man(G, 560, "broteer"), SH = TR.beast(G, 420, "sheep");
sc.on((t) => { MA.forEach((m, i) => m.walk(850 + i * 270, 960, m.stride * (0.1 + t * 0.5), { a: 1 })); BR.walk(190, 960, BR.stride * (0.1 + t * .5), {}); SH.walk(500, 960, SH.stride * (0.1 + t * .5), {}); }, -1, B + 1);
sc.done();
