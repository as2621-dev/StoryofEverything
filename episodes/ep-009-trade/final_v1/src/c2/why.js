// p17: why would anybody do that? Because far away there are people who want them
const sc = COLD.open(PART, { date: "UR, ABOUT 4,500 YEARS AGO" }), CAM = sc.world(-1, B + 1), H = 1040, tF = W(17, "who want them") - 0.2; TR.bg(CAM, "tr-b-urhouse"); const a = TR.still(CAM, 800, ["urwoman", "urwoman2"]), g = [TR.glint(CAM, 60), TR.glint(CAM, 46)];
sc.on((t) => { TR.push(CAM, t, A, B, 1, 1.14, 900, 560); const p = t > tF ? 1 : 0; a.at(880, H, t, { pose: p }); g[0].at(905, 470, t, tF + 0.1, 0.8); g[1].at(860, 520, t, tF + 0.5, 0.8); }, -1, B + 1);
sc.done();
