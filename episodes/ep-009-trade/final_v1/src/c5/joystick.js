// p48: people only watch. If something goes wrong, they grab a joystick
const sc = COLD.open(PART, { date: "KERALA, INDIA, TODAY" }), CAM = sc.world(-1, B + 1), tJ = W(48, "they grab") - 0.2; TR.bg(CAM, "tr-b-control"); const o = V4.pic(CAM, "tr-operators", { w: 1120, ax: 0.5, ay: 0.97 });
sc.on((t) => { const u = seg(t, tJ, tJ + 0.8, E.io2), z = mix(1 + 0.03 * seg(t, A, tJ, E.lin), 1.4, u); CAM.setAttribute("transform", `translate(${f2(mix(960, 960, u))},${f2(540)}) scale(${z.toFixed(4)}) translate(${f2(-mix(960, 900, u))},${f2(-mix(540, 536, u))})`); o.at(900, 1060, { r: 0.25 * Math.sin(t * 1.2) }); }, -1, B + 1);
sc.done();
