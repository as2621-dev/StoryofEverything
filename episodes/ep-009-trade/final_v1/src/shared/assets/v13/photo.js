/* ep-007 final version: a photo of an earlier part of the story. window.PHOTO(parent, "the pool"[, {w, h, size}]) -> { in: the picture (0, 0 is its middle, w x h, everything outside is cut off), at(x, y, {s, r, o}) } */
(function () {
  "use strict"; var S = V4.S, n = 0;
  window.PHOTO = function (parent, name, o) {
    o = Object.assign({ w: 332, h: 420, size: 46 }, o || {}); var st = V4.stageOf(parent), g = S("g", null, parent), W = o.w + 52, H = o.h + 104, id = "ph-" + st.ctx.id + "-" + (++n), q; S("path", { d: V4.rr(-W / 2, -H / 2, W, H, 6), fill: Kit.paperFill(st.svg, "#FBF7EC"), filter: Kit.filter(st.svg, "lift2") }, g);
    S("rect", { x: -o.w / 2, y: -o.h / 2, width: o.w, height: o.h }, S("clipPath", { id: id }, st.ctx.defs)); q = S("g", { transform: "translate(0,-26)" }, g); V4.txt(g, name, { y: H / 2 - 28, size: o.size, fill: "#4A3A2E" });
    return { g: g, in: S("g", { "clip-path": "url(#" + id + ")" }, q), w: o.w, h: o.h, at: function (x, y, a) { V4.xf(g, x, y, a || {}); return this; } };
  };
})();
