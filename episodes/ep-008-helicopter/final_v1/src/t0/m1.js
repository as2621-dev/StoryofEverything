const sc = COLD.open(PART, { squares: false }), st = sc.st, G0 = sc.world(-1, B + 1); PLACE.field(st, G0, { x0: -100, x1: 2020, y: 980 });
const L = [["vs300", 620, 330, 260], ["r5", 560, 1010, 230], ["huey", 520, 1590, 220], ["lama", 520, 330, 560], ["as350", 520, 960, 560], ["ecopter", 480, 1560, 560], ["breguet", 460, 300, 880], ["igor1909", 240, 760, 830], ["drone", 340, 1120, 870], ["marsheli", 260, 1430, 850], ["dragonfly", 330, 1740, 860]].map((q) => [H8.machine(G0, q[0], { w: q[1] }), q]);
const v = [[A, 0.0], [A + 1.5, 0.25], [A + 3, 1.2], [A + 4.5, 2.6]], tn = H8.turns(v);
sc.on((t) => L.forEach((e) => e[0].at(e[1][2], e[1][3]).paint(tn(t) + 0.08, { v: tn.v(t) })), -1, B + 1);
sc.done();
