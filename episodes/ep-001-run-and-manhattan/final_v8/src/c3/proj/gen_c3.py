"""Round 5 (re-timed to the one-take voice through ../timemap.json), chapter c3 (3a The company, 3b The next island). Writes compositions/*.html and index.html.
Times in scene bodies are CHAPTER-local seconds, converted with at()."""
import json, pathlib

PROJ = pathlib.Path(__file__).resolve().parent
FRAMES = 2514
TOTAL = round((FRAMES - 0.5) / 30, 4)  # 83.7833
TM = json.loads((PROJ.parent / "timemap.json").read_text())

def M(v):
    """v4 chapter-local time -> v5 chapter-local time (piecewise linear through the time map)."""
    if v <= TM[0][0]: return TM[0][1] + (v - TM[0][0])
    for (a, b), (c, d) in zip(TM, TM[1:]):
        if v <= c: return b + (v - a) * (d - b) / (c - a) if c > a else d
    return TM[-1][1] + (v - TM[-1][0])

HEAD = """<template>
  <link rel="stylesheet" href="assets/kit/kit.css" />
  <style>
    #root { position: absolute; inset: 0; font-family: "Newsreader", serif; }
    #root .kit-mono { font-family: "IBM Plex Mono", monospace; }
  </style>
  <div id="root" data-composition-id="%(id)s" data-width="1920" data-height="1080"></div>
  <script src="assets/vendor/gsap.min.js"></script>
  <script src="assets/vendor/d3-array.min.js"></script>
  <script src="assets/vendor/d3-geo.min.js"></script>
  <script src="assets/vendor/d3-geo-projection.min.js"></script>
  <script src="assets/vendor/topojson-client.min.js"></script>
  <script src="assets/vendor/land-50m.js"></script>
  <script src="assets/vendor/land-110m.js"></script>
  <script src="assets/kit/kit.js"></script>
  <script src="assets/c3/c3.js"></script>
  <script>
    (function () {
      const root = document.querySelector('[data-composition-id="%(id)s"]');
      const tl = gsap.timeline({ paused: true });
      const T0 = %(start)s, DUR = %(dur)s;
      // scene bodies are written in v4 chapter time; M() maps them onto the v5 voice; at5() takes v5 time directly
      const TM = %(tm)s;
      const M = (v) => { if (v <= TM[0][0]) return TM[0][1] + v - TM[0][0]; for (let i = 1; i < TM.length; i++) { const [a, b] = TM[i - 1], [c, d] = TM[i]; if (v <= c) return c > a ? b + (v - a) * (d - b) / (c - a) : d; } const L = TM[TM.length - 1]; return L[1] + v - L[0]; };
      const at = (g) => +(M(g) - T0).toFixed(3);
      const at5 = (g) => +(g - T0).toFixed(3);
      const C = Kit.C, S = C3.S;
      const lift = (t, x, o) => Kit.exit(tl, at(t), x, Object.assign({ style: "lift" }, o || {}));
"""
TAIL = """
      tl.to({}, { duration: 0.01 }, DUR - 0.01);
      window.__timelines["%(id)s"] = tl;
    })();
  </script>
</template>
"""

SCENES = []
def scene(id, start, end, body, s5=None, e5=None):
    """start/end in v4 time (mapped); s5/e5 override with v5 times for the hand-set beat edges."""
    s5 = M(start) if s5 is None else s5
    e5 = (TOTAL if end is None else M(end)) if e5 is None else e5
    SCENES.append(dict(id=id, start=round(s5, 4), dur=round(e5 - s5, 4), body=body, tm=json.dumps(TM)))

# ---------------------------------------------------------------- 3a: the Portuguese, Malacca <-> Banda (0 - 24.3)
scene("c3-portugal", 0, 24.3, r"""
      const st = Kit.stage(root, { theme: "cream", date: "1512", active: 1, disclaimer: "Routes illustrative" });
      Kit.setReason(tl, at5(0.4), 2);  // v5: lands in the opening silence
      const map = Kit.flatMap(st.svg, { projection: "equirect", fitBounds: [[96, -13], [135, 9]], land: "50m" });
      const lane = [[102.25, 2.2], [104.6, 1.0], [107.5, -3.4], [113, -5.4], [120.5, -7.0], [126, -6.2], [129.9, -4.53]];
      const out = Kit.route(st.svg, map, lane, { greatCircle: false, smooth: true, color: "ink2", dash: "dotted", width: 4 });
      const back = Kit.route(st.svg, map, lane.slice().reverse(), { greatCircle: false, smooth: true, color: "ink2", dash: "dotted", width: 4 });
      const pM = Kit.pin(map, Kit.places.malacca, "Malacca", { pos: "ul" }); pM.in(tl, 0.0);
      const pB = Kit.pin(map, Kit.places.banda, "Banda", { pos: "ur" }); pB.in(tl, 0.0);
      const ttl = Kit.title(st, "The *company*", { kicker: "Chapter three", y: 190 }); ttl.in(tl, at5(0.15)); tl.set(ttl.words, { filter: "none" }, at5(0.9));
      // a Portuguese carrack: the kit's square-rigger, English stripes hidden, the red cross of the Order of Christ on the main sail
      const ship = Kit.vehicle(map, "englishShip", { scale: 0.55 });
      const art = ship.art.children; art[art.length - 1].setAttribute("opacity", 0); art[art.length - 2].setAttribute("opacity", 0);
      C3.pieces(st, ship.art, [{ d: "M-1,-146 L9,-146 L9,-136 L19,-136 L19,-126 L9,-126 L9,-116 L-1,-116 L-1,-126 L-11,-126 L-11,-136 L-1,-136Z", fill: "red", flat: true }]);
      const sl = C3.shipLabel(ship, "PORTUGUESE");
      Kit.ride(ship, out, tl, at(0.6), 2.6, "power1.inOut");
      tl.fromTo(ship.body, { opacity: 0 }, { opacity: 1, duration: 0.25 }, at(0.6));
      // sacks of nutmeg go aboard at Banda
      const b = map.project(Kit.places.banda), m = map.project(Kit.places.malacca);
      const sacks = [0, 1, 2].map((i) => Kit.cutout(st, "sack", { x: b[0] - 40 + i * 34, y: b[1] + 70, size: 52 }));
      sacks.forEach((s, i) => { s.place(tl, at(2.5 + i * 0.12), { from: "bottom", dist: 20 }); tl.to(s.body, { x: -60 + i * -20, y: -50, opacity: 0, duration: 0.35, ease: "power2.in" }, at(3.3 + i * 0.12)); });
      const s1512 = Kit.stamp(st, "1512", { x: b[0] - 120, y: b[1] + 175, rotate: 5 }); s1512.in(tl, at(3.7));
      Kit.ride(ship, back, tl, at(4.0), 3.0, "power1.in");
      tl.set(sl, { attr: { transform: "scale(-1,1)" } }, at(4.0));
      lift(5.6, s1512);
      // (the Banda close-up covers 4.95 - 19.75; the date moves on beneath it)
      Kit.setDate(tl, at(5.15), "1529");
      tl.set(ship.el, { opacity: 0 }, at(7.0));
      Kit.exit(tl, at(5.5), [out, back, ttl], { style: "fade" });
      // 19.29: bought second-hand, in Malacca
      const arrow = Kit.route(st.svg, map, lane.slice().reverse(), { greatCircle: false, smooth: true, color: "red", dash: false, width: 6, arrow: true });
      arrow.drawOn(tl, at(19.6), 1.7, "power2.inOut");
      const mid = Kit.pathPoint(arrow, 0.5);
      Kit.label(st.top, [mid.x, mid.y + 54], "Bought second-hand", { anchor: "middle", size: 28, haloColor: "sea" }).in(tl, at(21.45));
      Kit.cutout(st, "sack", { x: m[0] + 70, y: m[1] + 70, size: 70 }).place(tl, at(22.2), { from: "right", dist: 30 });
      Kit.stamp(st, "MALACCA", { x: m[0] + 60, y: m[1] + 170, rotate: -4, size: 30 }).in(tl, at(22.7));
""")

# ---------------------------------------------------------------- 3a: Banda: the fort that fails, the orang kaya (4.95 - 19.9), over c3-portugal
scene("c3-council", 4.95, 19.9, s5=6.1, body=r"""
      const st = Kit.stage(root, { theme: "cream", date: "1529", active: 2, disclaimer: "Banda Islands · schematic · figures not to scale" });
      st.fadeIn(tl, 0, 0.25);
      const isl = Kit.islands(st.svg, { center: [129.825, -4.535], scale: 4700, x: 960, y: 470 });
      ["lonthor", "api", "neira", "ai", "run", "nailaka"].forEach((k) => isl.islands[k].label.in(tl, 0.05));
      const n = isl.islands.neira.xy;
      // the fort outline draws itself on Banda Neira (two halves, so it can tear)
      const fx = n[0], fy = n[1] - 4;
      const star = (from, to) => { let d = ""; for (let i = from; i <= to; i++) { const a = (-90 + i * 36) * Math.PI / 180, r = i % 2 ? 40 : 70; d += (i === from ? "M" : "L") + (fx + Math.cos(a) * r).toFixed(1) + "," + (fy + Math.sin(a) * r).toFixed(1); } return d; };
      const halves = [[0, 5], [5, 10]].map(([a, z]) => { const o = S("g", null, st.top), i = S("g", null, o); C3.drawStroke(i, star(a, z), { color: C.ink, width: 4.5 }, tl, at5(7.35 + (a ? 0.4 : 0)), 0.5); return { o, i }; });
      const fl = Kit.label(st.top, [fx + 70, fy - 78], "Portuguese fort", { anchor: "start", size: 20, haloColor: "sea" }); fl.in(tl, at5(7.75));
      // the builders
      const builders = [-34, 34].map((dx, i) => { const f = Kit.figure(st, "sailor", { x: fx + dx, y: fy + 10, scale: 0.3 }); f.place(tl, at5(7.2 + i * 0.1), { from: "top", dist: 20 }); return f; });
      // the Bandanese attack from both sides ("Bandanese" 7.4, "attacked" 7.9)
      const attackers = [];
      [[-1, 0], [-1, 1], [-1, 2], [1, 0], [1, 1], [1, 2]].forEach(([side, k]) => {
        const x0 = fx + side * (330 + k * 46), y0 = fy + 40 + (k - 1) * 34;
        const f = Kit.figure(st, "bandanese", { x: x0, y: y0, scale: 0.34, pose: "walk", variant: "male" });
        tl.fromTo(f.body, { opacity: 0 }, { opacity: 1, duration: 0.2 }, at(7.4 + k * 0.08));
        f.walk(tl, at(7.4 + k * 0.08), 1.05, { dx: -side * (230 - k * 10), fps: 7 });
        attackers.push(f);
      });
      const attackLabel = Kit.label(st.top, [fx, fy + 150], "The Bandanese attack the builders", { anchor: "middle", size: 22, haloColor: "sea" }); attackLabel.in(tl, at(7.9));
      // "builders" 8.7: the outline tears apart and lifts away; the builders go with it
      halves.forEach((h, i) => tl.to(h.i, { x: (i ? 26 : -26), rotation: i ? 7 : -7, transformOrigin: "50% 50%", duration: 0.3, ease: "power2.out" }, at(8.65)));
      lift(9.0, halves.map((h) => h.o).concat([fl]), { stagger: 0.05 });
      lift(8.95, builders, { stagger: 0.05 });
      lift(9.3, attackers, { stagger: 0.03 });
      lift(9.3, attackLabel);
      // 9.63: no king, only village councils of rich men
      const cx = 900, cy = 880;
      const mat = C3.obj(st, st.top, [
        { ellipse: [0, 0, 330, 78], fill: "ochre" }, { ellipse: [0, 0, 300, 64], stroke: "#8E6A2E", sw: 3, flat: true },
        { d: "M-270,-10 L270,-10 M-280,10 L280,10", stroke: "#9E7A3C", sw: 2, flat: true }], { x: cx, y: cy, scale: 1, paper: true });
      mat.place(tl, at(9.6), { from: "bottom", dist: 20 });
      const council = [];
      const ring = [[-190, -58, 0.56], [-64, -72, 0.56], [64, -72, 0.56], [190, -58, 0.56], [-300, 26, 0.64], [300, 26, 0.64]];
      ring.forEach(([dx, dy, s], i) => { const f = Kit.figure(st, "orangKaya", { x: cx + dx, y: cy + dy - 100 * s, scale: s }); f.place(tl, at(9.7 + i * 0.09), { from: "top", dist: 26 }); council.push(f); });
      // "no king" (10.4 - 10.7)
      const crown = C3.obj(st, st.top, C3.ART.crown(), { x: cx, y: cy - 300, size: 120 });
      crown.place(tl, at(10.4), { from: "top", dist: 30 });
      const strike = C3.drawStroke(st.top, "M" + (cx - 80) + "," + (cy - 240) + " L" + (cx + 80) + "," + (cy - 360), { color: C.red, width: 9 }, tl, at(10.7), 0.25);
      const nk = Kit.label(st.top, [cx + 120, cy - 300], "No king", { anchor: "start", size: 28, haloColor: "sea", color: "red" }); nk.in(tl, at(10.75));
      lift(13.4, [crown, strike, nk], { stagger: 0.04 });
      // "village" 14.2: village pins on the islands
      const vp = [];
      [["lonthor", -60, 10], ["lonthor", 70, 70], ["lonthor", 130, -50], ["neira", 0, 0], ["ai", 0, 0], ["run", 0, 0], ["lonthor", -10, 120]].forEach(([k, dx, dy], i) => {
        const b = C3.bbox(isl.islands[k]); const p = Kit.pin(st.svg, [b.cx + dx * 0.5, b.cy + dy * 0.4], "", { screen: true, r: 7 }); p.in(tl, at5(13.1 + i * 0.08)); vp.push(p);
      });
      // "known as the Orang Kaya" (17.3): the card stamps on, large
      const card = Kit.card(st, { x: 1120, y: 580, w: 700, big: "ORANG KAYA", small: "‘Rich men’ · village councils", bigSize: 84, bigColor: "red" });
      card.parts.small.style.fontSize = "26px";
      tl.fromTo(card.el, { opacity: 0, scale: 1.45, rotation: -5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 0.97, rotation: -2, duration: 0.16, ease: "power3.in" }, at(17.2));
      tl.to(card.el, { scale: 1, duration: 0.16, ease: "power2.out" }, at(17.36));
      // 19.29: the council lifts off
      lift(19.29, council.concat([mat, card.el], vp), { stagger: 0.02 });
      st.fadeOut(tl, at(19.5), 0.3);
""")

# ---------------------------------------------------------------- 3a: the Dutch, the VOC, owning the relay (23.6 - 44.9)
scene("c3-voc", 23.6, 44.9, e5=45.4, body=r"""
      const st = Kit.stage(root, { theme: "cream", date: "1599", active: 2, disclaimer: "Routes illustrative" });
      st.fadeIn(tl, 0, 0.4);
      // the world map waits, hidden, until the relay
      const map = Kit.flatMap(st.svg, { projection: "equirect", fitBounds: [[-25, -42], [145, 78]], land: "110m" });
      tl.fromTo(map.g, { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);
      tl.to(map.g, { opacity: 1, duration: 0.6, ease: "power1.inOut" }, at(37.5));
      // "came" 23.9: Dutch East Indiamen arrive under VOC flags (a paper sea strip at the foot of the frame)
      const sea = S("path", { d: "M-20,860 C400,846 900,872 1940,852 L1940,1100 L-20,1100Z", fill: Kit.paperFill(st.svg, C.sea), filter: Kit.filter(st.svg, "cut") }, st.top);
      tl.fromTo(sea, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }, at(23.75));
      const ships = [[0.62, 880, 820, 23.93], [0.5, 905, 1180, 24.2], [0.42, 915, 520, 24.45]].map(([s, y, xEnd, t]) => {
        const v = Kit.vehicle(st.top, "eastIndiaman", { scale: s });
        Kit.flag(v.body, "voc", { x: 4, y: -166, w: 64, pole: 0 });
        const r = Kit.route(st.svg, null, [[-200, y], [xEnd, y]], { greatCircle: false });
        Kit.ride(v, r, tl, at(t), 1.9, "power2.out", { draw: false });
        return v;
      });
      Kit.waveFlags(tl, 0, at(26.7));
      Kit.setDate(tl, at(25.75), "1602");
      lift(26.2, ships.concat([sea]), { stagger: 0.06 });
      // "founded" 26.7: the VOC logo, drawn like ink, seal stamped (~28.2), mirror flags rising and waving behind it
      const lw = S("g", null, st.top);
      const logo = Kit.vocLogo(lw, { x: 960, y: 560, size: 380, chamber: "A" });
      Kit.vocReveal(tl, at5(26.1), logo, { hold: 45.4 - 28.1 });
      const cap = Kit.label(st.top, [960, 832], "Dutch East India Company · 20 March 1602", { anchor: "middle", size: 28, haloColor: "bg" }); cap.in(tl, at(29.05));
      // 29.93: four powers stamp down around it as each is named
      const coin = Kit.cutout(st, "guilderCoin", { x: 1520, y: 380, size: 130 });
      const icons = [
        [C3.obj(st, st.top, C3.ART.swords(), { x: 400, y: 380, size: 150 }), "Wage war", 31.0],
        [C3.obj(st, st.top, C3.ART.treaty(), { x: 400, y: 650, size: 140 }), "Sign treaties", 32.0],
        [coin, "Mint coins", 33.2],
        [Kit.cutout(st, "fort", { x: 1520, y: 650, size: 150 }), "Build forts", 34.2]];  // v5 word times
      const iconLabels = [];
      icons.forEach(([o, name, t]) => {
        C3.stampDown(tl, o, at5(t));
        const l = Kit.label(st.top, [o.x, o.y + 112], name, { anchor: "middle", size: 24, haloColor: "bg" }); l.in(tl, at5(t + 0.08)); iconLabels.push(l);
      });
      const army = Kit.stamp(st, "A BUSINESS WITH ITS OWN ARMY", { x: 960, y: 950, rotate: -2, size: 30 }); army.in(tl, at(34.85));
      // 37.41: the icons lift off; the logo shrinks to the Banda end; the relay redraws
      lift(37.5, icons.map((i) => i[0]).concat(iconLabels, [cap, army]), { stagger: 0.04 });
      const bxy = map.project(Kit.places.banda), LX = bxy[0] + 70, LY = bxy[1] - 205, LS = 0.42;
      tl.fromTo(lw, { x: 0, y: 0, scale: 1, svgOrigin: "960 560" }, { x: LX - 960, y: LY - 560, scale: LS, svgOrigin: "960 560", duration: 1.0, ease: "power3.inOut" }, at(37.5));
      const relay = Kit.route(st.svg, map, Kit.routes.bandaVenice, { greatCircle: false, smooth: true, color: "red", width: 4 });
      const r0 = at(37.9), RD = 1.4;
      relay.drawOn(tl, r0, RD, "none");
      const pBanda = Kit.pin(map, Kit.places.banda, "Banda", { pos: "b" }); pBanda.in(tl, r0);
      const mids = ["malacca", "calicut", "aden", "alexandria", "venice"].map((k, i) => {
        const p = Kit.pin(map, Kit.places[k], k, { pos: k === "venice" ? "ul" : "dl", size: 20 });
        p.in(tl, r0 + RD * Kit.routeT(relay, Kit.places[k])); return p;
      });
      const rl = Kit.label(st.top, [900, 470], "The relay", { anchor: "middle", size: 26, haloColor: "sea", color: "red" }); rl.in(tl, at(39.35));
      // "it was to own it": the middle pins lift one by one, one orange line Banda -> Amsterdam ("own" 41.5)
      lift(39.6, mids, { stagger: 0.15 });
      lift(40.85, [relay, rl], { style: "fade" });
      const own = Kit.route(st.svg, map, Kit.routes.bandaAmsterdam, { greatCircle: false, smooth: true, color: C.orange, dash: false, width: 7 });
      own.drawOn(tl, at(40.5), 1.0, "power2.inOut");
      const pAms = Kit.pin(map, Kit.places.amsterdam, "Amsterdam", { pos: "r", color: C.orange }); pAms.in(tl, at(41.45));
      const ol = Kit.label(st.top, [700, 620], "One company, end to end", { anchor: "middle", size: 26, haloColor: "sea" }); ol.in(tl, at(41.55));
      // 44.1: the orange line lifts off before the cut to navy Banda
      Kit.exit(tl, at5(45.0), [own, pAms, pBanda, ol, logo], { style: "lift", stagger: 0.04 });  // held calm through the section gap
""")

# ---------------------------------------------------------------- 3b: Banda Neira, Ai, Run (44.4 - end), navy
scene("c3-banda", 44.4, None, s5=45.05, body=r"""
      const st = Kit.stage(root, { theme: "navy", date: "1609", active: 2, disclaimer: "Banda Islands · schematic · figures not to scale" });
      st.fadeIn(tl, 0, 0.28);
      S("rect", { x: -20, y: -20, width: 1960, height: 1120, fill: Kit.paperFill(st.svg, C.seaNavy) }, st.svg);
      const cam = S("g", { class: "c3-cam" }, st.svg);
      const isl = Kit.islands(cam, { center: [129.80, -4.535], scale: 12000, x: 960, y: 600, sea: false, labelSide: { run: "left", ai: "below", neira: "below", nailaka: "above" } });
      ["lonthor", "api", "neira", "ai", "run", "nailaka"].forEach((k) => isl.islands[k].label.in(tl, 0.05));
      const I = (k) => C3.bbox(isl.islands[k]);
      const ne = I("neira"), ai = I("ai"), ru = I("run");
      const FS = 0.36; // figure scale
      // camera: hold on Neira, pan west to Ai ("On another island" 55.6), settle on Run (73.06)
      const views = [[880 - ne.cx, 540 - ne.cy], [1380 - ai.cx, 470 - ai.cy], [760 - ru.cx, 650 - ru.cy]];
      const camP = { x: views[0][0], y: views[0][1] };
      const setCam = () => cam.setAttribute("transform", "translate(" + camP.x.toFixed(2) + "," + camP.y.toFixed(2) + ")");
      setCam();
      tl.fromTo(camP, { x: views[0][0], y: views[0][1] }, { x: views[1][0], y: views[1][1], duration: 1.5, ease: "power3.inOut", onUpdate: setCam, immediateRender: false }, at(55.6));
      tl.fromTo(camP, { x: views[1][0], y: views[1][1] }, { x: views[2][0], y: views[2][1], duration: 1.3, ease: "power3.inOut", onUpdate: setCam, immediateRender: false }, at5(74.2));  // lands on "Run" 75.5
      const vflag = (v) => Kit.flag(v.body, "voc", { x: 4, y: -166, w: 64, pole: 0 });
      // "1609" 44.7: Dutch ships anchor off Banda Neira
      [[ne.x0 - 120, ne.y1 + 70, 0.42], [ne.x0 - 10, ne.y1 + 130, 0.38]].forEach(([x, y, s], i) => {
        const v = Kit.vehicle(cam, "eastIndiaman", { x, y, scale: s }); vflag(v);
        v.place(tl, at(44.7 + i * 0.15), { from: "left", dist: 60 }); });
      // nutmeg trees, and a row of Dutchmen on the shore
      const trees = [-70, 0, 70].map((dx, i) => { const t = Kit.cutout(cam, "nutmegTree", { x: ne.cx + dx, y: ne.y0 + 10 - (i % 2) * 14, size: 100 }); t.place(tl, at(44.85 + i * 0.05), { from: "top", dist: 16 }); return t; });
      const dutch = [-120, -80, -40, 0, 40, 80, 120].map((dx, i) => { const f = Kit.figure(cam, "dutchman", { x: ne.cx + dx, y: ne.cy + 30 + Math.abs(dx) * 0.15, scale: FS, flagOnTop: i === 3 ? "voc" : null }); f.place(tl, at(45.1 + i * 0.06), { from: "bottom", dist: 20 }); return f; });
      // "Bandanese" 46.0: they close in from the trees
      const band = [[-1, 0], [-1, 1], [1, 0], [1, 1]].map(([s, k], i) => {
        const f = Kit.figure(cam, "bandanese", { x: ne.cx + s * (220 + k * 50), y: ne.cy + 10 + k * 26, scale: FS, pose: "walk" });
        tl.fromTo(f.body, { opacity: 0 }, { opacity: 1, duration: 0.2 }, at(46.0 + i * 0.06));
        f.walk(tl, at(46.0 + i * 0.06), 1.0, { dx: -s * 60, fps: 7 }); return f; });
      // "Forty" 49.4: several Dutchmen turn red and fall; counter to 46 by "Dutchmen died"
      const fallen = [[0, 49.4, "left"], [5, 49.65, "right"], [2, 49.9, "left"], [6, 50.15, "right"]];
      fallen.forEach(([i, t, dir]) => dutch[i].fall(tl, at(t), { dir }));
      const kc = Kit.card(st, { x: 120, y: 760, w: 420, eyebrow: "Banda Neira · 1609", big: "0", small: "Dutch killed", bigColor: "red" });
      kc.in(tl, at(49.4), "fadeUp");
      Kit.counter(kc.parts.big, 0, 46, { format: "int", tl, at: at(49.5), dur: 1.0, ease: "power2.out" });
      lift(51.4, fallen.map((f) => dutch[f[0]]), { stagger: 0.05 });
      lift(51.8, band, { stagger: 0.04 });
      lift(52.3, kc.el);
      // "held on" 52.8: the VOC flag plants on Banda Neira; "built a fort" 54.0: Fort Nassau rises under it
      const FX = ne.cx - 70, FY = ne.cy + 30;
      const fg = Kit.flag(cam, "voc", { x: FX + 6, y: FY - 120, w: 64, pole: 1.4 }); fg.place(tl, at(52.8), { from: "bottom", dist: 30 });
      const fort = Kit.cutout(cam, "fort", { x: FX, y: FY, size: 120 }); fort.place(tl, at(53.8), { from: "top", dist: 30 });
      Kit.label(cam, [FX - 74, FY + 8], "Fort Nassau · 1609", { anchor: "end", size: 22, haloColor: "sea" }).in(tl, at(54.3));
      lift(55.1, [1, 3, 4].map((i) => dutch[i]), { stagger: 0.04 });
      // "On another island" 55.6: pan west to Ai, where English traders buy nutmeg
      const post = C3.obj(st, cam, C3.ART.hut(), { x: ai.cx + 20, y: ai.cy - 20, size: 90 });
      post.place(tl, at(56.6), { from: "top", dist: 24 });
      const fx = ai.cx + 70, fy = ai.cy - 170;
      const engFlag = Kit.flag(cam, "england1616", { x: fx, y: fy, w: 76, pole: 1.6 });
      engFlag.place(tl, at(56.9), { from: "bottom", dist: 20 });
      const eng = Kit.figure(cam, "englishman", { x: ai.cx - 90, y: ai.cy + 30, scale: 0.44, flagOnTop: "england1616" });
      const isld = Kit.figure(cam, "bandanese", { x: ai.cx + 110, y: ai.cy + 30, scale: 0.44 });
      eng.place(tl, at(57.1), { from: "left", dist: 30 }); isld.place(tl, at(57.25), { from: "right", dist: 30 });
      const pl = Kit.label(cam, [ai.cx, ai.y1 + 70], "English traders still buy nutmeg on Ai", { anchor: "middle", size: 22, haloColor: "sea" }); pl.in(tl, at(57.9));
      const coin = C3.obj(st, cam, C3.ART.coin(), { x: ai.cx - 64, y: ai.cy + 20, size: 30 });
      tl.fromTo(coin.body, { opacity: 0, x: 0 }, { opacity: 1, x: 0, duration: 0.15 }, at(58.9));
      tl.to(coin.body, { x: 150 / coin.scale, duration: 0.6, ease: "power2.inOut" }, at(59.05));
      const sack = Kit.cutout(cam, "sack", { x: ai.cx + 84, y: ai.cy + 26, size: 40 });
      tl.fromTo(sack.body, { opacity: 0, x: 0 }, { opacity: 1, x: 0, duration: 0.15 }, at(59.7));
      tl.to(sack.body, { x: -140 / sack.scale, duration: 0.6, ease: "power2.inOut" }, at(59.85));
      // "the Dutch wanted it" 61.7: VOC ships wait off Ai's east shore; 1616 (65.1): they land
      const boats = [[ai.x1 + 60, ai.cy - 10, 0.34], [ai.x1 + 110, ai.cy + 110, 0.3]].map(([x, y, s], i) => {
        const v = Kit.vehicle(cam, "eastIndiaman", { x: x + 320, y, scale: s }); vflag(v);
        const r = Kit.route(cam, null, [[x + 320, y], [x, y]], { greatCircle: false });
        tl.fromTo(v.body, { opacity: 0 }, { opacity: 1, duration: 0.4 }, at(61.7 + i * 0.2));
        Kit.ride(v, r, tl, at(65.0 + i * 0.15), 1.3, "power2.out", { draw: false }); return v; });
      Kit.setDate(tl, at(65.0), "1616");
      lift(65.1, [eng, isld, coin, sack, pl], { stagger: 0.04 });
      const dLand = [0, 1].map((i) => { const f = Kit.figure(cam, "dutchman", { x: ai.x1 - 60 - i * 60, y: ai.cy + 20 + i * 20, scale: FS, flagOnTop: i ? null : "voc" }); f.place(tl, at(66.3 + i * 0.1), { from: "right", dist: 30 }); return f; });
      lift(66.6, engFlag);
      const vocAi = Kit.flag(cam, "voc", { x: fx, y: fy, w: 76, pole: 1.6 }); vocAi.place(tl, at(66.8), { from: "bottom", dist: 30 });
      // "About" 68.0: wave after wave of islanders flee west across the strait to Run; many drown
      const xs = ai.x0 - 50, ys = ai.cy - 10, xe = ru.cx + 70, ye = ru.cy - 20, full = 3.6;
      const WAVES = 7, PER = 5, swimmers = [];
      const sinkSet = [[1, 3], [0, 2, 4], [1, 4], [0, 2, 3], [1, 3], [0, 2, 4], [2, 3]];
      for (let w = 0; w < WAVES; w++) for (let k = 0; k < PER; k++) {
        const i = w * PER + k;
        const oy = (k - 2) * 62 + ((w % 2) ? 26 : 0), ox = (k % 2) * 26 + (w % 3) * 14;
        const t0 = at(67.4 + w * 0.32 + k * 0.05), sink = sinkSet[w].includes(k);
        const g = S("g", null, cam);
        const f = Kit.figure(g, "bandanese", { x: xs + ox, y: ys + oy, scale: 0.4, pose: "swim", variant: (i % 3 === 1) ? "female" : "male" });
        tl.fromTo(f.body, { opacity: 0 }, { opacity: 1, duration: 0.25 }, t0);
        const dx = xe - xs, dy = ye - ys, d1 = sink ? full * (0.32 + ((i * 7) % 5) * 0.07) : full;
        f.swim(tl, t0, d1, { dx: dx * d1 / full });
        tl.fromTo(g, { y: 0 }, { y: dy * d1 / full, duration: d1, ease: "none" }, t0);
        if (sink) {
          f.fall(tl, t0 + d1, { dir: "left" });
          tl.to(g, { y: "+=" + 22, duration: 0.7, ease: "power1.in" }, t0 + d1 + 0.4);
          Kit.exit(tl, t0 + d1 + 0.9, f, { style: "lift" });
        } else swimmers.push(f);
      }
      const dc = Kit.card(st, { x: 120, y: 760, w: 440, eyebrow: "Fleeing Ai for Run · 1616", big: "≈ 0", small: "Drowned", bigColor: "red" });
      dc.in(tl, at(68.3), "fadeUp");
      Kit.counter(dc.parts.big, 0, 400, { format: (v) => "≈ " + Math.round(v), tl, at: at(68.4), dur: 1.2, ease: "power2.out" });
      // the survivors are ashore on Run; the boats, Dutch and counter lift off as the camera settles
      lift(71.9, boats.concat(dLand, [dc.el]), { stagger: 0.04 });
      lift(74.0, swimmers, { stagger: 0.02 });
      // 73.06: Run, the outermost island; pin and label
      tl.to(isl.islands.run.label.el || isl.islands.run.label, { opacity: 0, duration: 0.3 }, at5(75.3));
      const pRun = Kit.pin(cam, [ru.cx, ru.cy], "RUN", { screen: true, pos: "l" }); pRun.in(tl, at5(75.5));
      const farL = Kit.label(cam, [ru.cx, ru.y1 + 34], "The farthest out", { anchor: "middle", size: 24, haloColor: "sea" }); farL.in(tl, at(73.65));
      // "English" 78.1: an English ship under a waving St George flag on the western horizon
      const es = Kit.vehicle(st.top, "englishShip", { scale: 0.5 });
      Kit.flag(es.body, "england1616", { x: 4, y: -192, w: 58, pole: 0 });
      const er = Kit.route(st.top, null, [[60, 330], [300, 336]], { greatCircle: false });
      tl.fromTo(es.body, { opacity: 0 }, { opacity: 1, duration: 0.35 }, at(78.1));
      Kit.ride(es, er, tl, at(78.1), 1.8, "power2.out", { draw: false });
      Kit.label(st.top, [190, 420], "English ship", { anchor: "middle", size: 22, haloColor: "sea" }).in(tl, at(78.45));
      Kit.waveFlags(tl, 0, DUR - 0.05);
""")

def main():
    comp = PROJ / "compositions"
    comp.mkdir(exist_ok=True)
    for f in comp.glob("*.html"):
        f.unlink()
    hosts = []
    for i, s in enumerate(SCENES):
        html = HEAD % s + s["body"] + TAIL % s
        (comp / (s["id"] + ".html")).write_text(html, encoding="utf-8")
        hosts.append(f'      <div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html"\n'
                     f'        data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="{i + 1}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index: {i + 1}"></div>')
    index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #E7DEC8; }}
      #root {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    (PROJ / "index.html").write_text(index, encoding="utf-8")
    print("wrote", len(SCENES), "scenes; total", TOTAL)

main()
