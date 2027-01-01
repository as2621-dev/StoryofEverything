const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), dk = PANELS.deck(st, G0, { covers: true }), pg = PANELS.page(G0);
sc.on((t) => { const R = PANELS.rects([1, 1, 1, 1, 1]), k = (t - A) < 1 ? 1 : 0; for (let i = 0; i < 5; i++) dk.paint(t, i, R[i], { lift: k ? 1 : 1, o: 1, go: 1 }); pg.paint(R, { title: 1, name: [1, 1, 1, 1, 1], red: [0, 0, 0, 0, 0] }); }, -1, B + 1);
sc.done();
