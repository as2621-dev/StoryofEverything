// 3a. 1802. A sample sack rides a ship from Peru round Cape Horn to Europe (true sea route; nothing over Mexico).
const map = Kit.flatMap(st.svg, { fitBounds: [[-100, -62], [20, 58]], land: "110m", landColor: P.sand, graticule: false });
const coords = [[-77.4, -12.1], [-80.5, -24], [-77, -42], [-70, -55.5], [-64, -57.2], [-56, -50], [-44, -32], [-33, -10], [-28, 8], [-24, 26], [-16, 38], [-6, 44.5], [-2.2, 46.6]];
const route = Kit.route(st.svg, map, coords, { greatCircle: false, smooth: true, color: "gold", width: 5 });
route.drawOn(tl, w(58.6), 3.6, "none");
Kit.pin(map, [-77.1, -12.05], "PERU", { size: 36, pos: "r" }).in(tl, w(58.2));
Kit.pin(map, [-1.6, 46.6], "EUROPE", { size: 36, pos: "r" }).in(tl, w(62.0));
const ship = WG.ship(st, { size: 160, seed: 3 });
const sample = WG.sack(st, { size: 84 });
C.ride(tl, ship, route, w(58.6), 3.6, { dy: -2 });
C.ride(tl, sample, route, w(58.6), 3.6, { dy: -100 });
tl.fromTo([ship.body, sample.body], { opacity: 0 }, { opacity: 1, duration: 0.3 }, w(58.3));
