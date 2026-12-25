/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = {"s1-map": [[0.0, 0.0], [0.96, 1.04], [1.3, 1.56], [2.31, 2.61], [3.922, 4.202], [4.58, 4.662], [5.62, 5.97], [6.2, 6.432]], "s1-mob": [[0.0, -0.014], [0.12, 0.137], [0.86, 0.727], [1.304, 1.21], [1.664, 1.65], [1.764, 1.91], [2.18, 2.407], [2.6, 3.167], [4.9, 5.757], [6.0, 7.079]], "s1-book": [[0.0, 0.011], [0.54, 0.66], [0.8, 1.07], [1.14, 1.23], [1.85, 2.046], [2.328, 2.427], [2.648, 2.767], [2.688, 2.927], [3.13, 3.47], [3.38, 3.65], [4.07, 4.46], [4.95, 5.3], [5.51, 5.988], [5.99, 6.108], [6.31, 6.45], [7.01, 6.96], [8.491, 8.489], [8.891, 8.81], [9.171, 8.91], [10.631, 10.169], [13.331, 13.239], [13.551, 13.579], [15.015, 14.879], [16.241, 15.689], [19.111, 19.049], [23.801, 24.172], [25.281, 25.663], [26.9, 26.925]], "s2-globe": [[0.0, -0.009], [0.751, 0.576], [1.132, 1.077], [2.192, 2.146], [2.712, 2.778], [3.041, 3.456], [3.561, 3.706], [6.751, 6.626], [7.491, 6.84], [8.054, 7.601], [10.015, 9.722], [10.955, 10.462], [11.355, 10.862], [11.621, 11.246], [12.541, 11.826], [13.661, 13.506], [14.261, 13.676], [15.1, 14.489]], "s3-peru": [[0.0, 0.005], [0.536, 0.524], [1.217, 1.345], [1.697, 2.165], [2.117, 2.605], [2.631, 2.956], [4.017, 4.546], [4.401, 5.346], [5.518, 6.407], [6.451, 7.566], [6.991, 7.986], [8.121, 9.229], [10.659, 11.429], [11.0, 11.815]], "s4-questions": [[0.0, -0.014], [0.319, 0.263], [1.999, 2.163], [3.009, 2.893], [5.239, 5.213], [5.789, 5.663], [6.284, 6.308], [9.679, 10.013], [10.668, 11.352], [12.84, 13.624], [13.679, 14.753], [14.469, 15.513], [16.389, 17.703], [17.385, 18.649], [18.929, 20.423], [19.968, 21.492], [20.268, 21.992], [20.509, 22.253], [23.01, 24.816]]};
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
