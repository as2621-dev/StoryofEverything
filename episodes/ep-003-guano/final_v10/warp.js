/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = /*MAP*/{};
  function at(p, x, a, b) {
    var n = p.length, i = 1;
    if (x <= p[0][a]) return p[0][b] + x - p[0][a];
    if (x >= p[n - 1][a]) return p[n - 1][b] + x - p[n - 1][a];
    while (p[i][a] < x) i++;
    return p[i - 1][b] + (x - p[i - 1][a]) * (p[i][b] - p[i - 1][b]) / (p[i][a] - p[i - 1][a]);
  }
  window.WARP = function (id, tl) {
    var p = MAP[id];
    if (!p) throw new Error("WARP: no time map for " + id);
    var to = function (x) { return Math.max(0, at(p, x, 0, 1)); };
    var starts = new Map();                                       // target -> v9 start times of its tweens
    (function list(parent, base) {
      parent.getChildren(false, true, true).forEach(function (c) {
        var s = base + c.startTime(); if (c.getChildren) return list(c, s);
        c.targets().forEach(function (t) { if (!starts.has(t)) starts.set(t, []); starts.get(t).push(s); });
      });
    })(tl, 0);
    (function walk(parent, base, nbase) {
      parent.getChildren(false, true, true).forEach(function (c) {
        var s = base + c.startTime(), n = to(s), D = c.getChildren ? 0 : c.totalDuration();
        if (c.getChildren) walk(c, s, n);
        if (D > 0) {
          var k = (to(s + D) - n) / D, t0 = c.targets()[0];
          if (D < 1.31) {
            k = Math.min(k, 1.35);                                  // a short move never drags; it just lands and waits
            if (k < 0.75) {                                         // nor does it snap, unless the same thing moves again right after
              var next = Infinity; c.targets().forEach(function (t) { starts.get(t).forEach(function (x) { if (x > s + 1e-4) next = Math.min(next, to(x)); }); });
              k = Math.max(k, Math.min(0.75, (next - n) / D));
            }
          }
          else if (c.vars.ease === "none" && c.vars.onUpdate && !(t0 instanceof Element) && !c._repeat) {
            var e = n + D * k;                                      // a clock: what it shows also stays on the words
            c.vars.ease = c._ease = function (u) { return u <= 0 ? 0 : u >= 1 ? 1 : Math.min(1, Math.max(0, (at(p, n + u * (e - n), 1, 0) - s) / D)); };
          }
          if (c._repeat > 0 && c._rDelay) c.repeatDelay(c._rDelay * k);
          c.duration(c.duration() * k);
        }
        c.startTime(n - nbase);
      });
    })(tl, 0, 0);
    return tl;
  };
})();
