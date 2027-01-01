const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1), pg = H8.page(G0, { pen: true });
sc.on((t) => { const u = seg(t, A, A + 3, E.lin); pg.at(960, 540, { s: 1.02 }).paint(t, { ink: u, note: seg(t, A + 1, A + 3), q: H8.ASK.map((_, i) => ({ c: seg(t, A + 2.6 + i * 0.3, A + 3.2 + i * 0.3), txt: seg(t, A + 2.8 + i * 0.3, A + 3.2 + i * 0.3), ic: land(t, A + 3 + i * 0.3), ok: i < 2 ? seg(t, A + 4.8, A + 5.2) : 0, hot: i === 2 ? seg(t, A + 5, A + 5.5) : 0 })) }); }, -1, B + 1);
sc.done();
