// p0: on the whole Earth there isn't one city: the dark globe with a few tiny fires
const sc = CITY.open(PART, { theme: "navy" }), G0 = sc.world(-1, B + 1); GPS.sky(G0, "night", { dy: 40 }); const stf = V4.stars(G0, "nc", 150, [0, 0, 1920, 1000]), gl = V4.globe(G0, { r: 400, sea: "#33627A", land: "#CDBE93", shade: 0.3 }), li = CITY.lights(gl, 1, 46, { r: 2.6 }), tg = V4.tag(G0, "not one city", { size: 96, color: C.red }), t0 = W(0, "there isn't");
sc.on((t) => { stf(t); gl.look(40 - 9 * (t - A), 18, 400, 960, 520); li.paint(t, seg(t, A - 0.2, A + 0.6)); const l = land(t, t0 + 0.1); tg.at(960, 956, { s: l.s, o: l.o }); }, -1, B + 1);
sc.date(A, "23,000 years ago", true); sc.done();
