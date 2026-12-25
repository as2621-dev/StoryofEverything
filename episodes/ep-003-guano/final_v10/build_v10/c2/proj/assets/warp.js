/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = {"soil": [[0.0, 0.0], [0.891, 0.911], [1.111, 1.3], [1.63, 1.88], [3.194, 3.155], [3.254, 3.355], [3.494, 3.636], [4.93, 5.12], [5.276, 5.64], [6.478, 6.862], [8.201, 8.185], [8.281, 8.644], [8.4, 8.829]], "fields": [[0.0, -0.013], [0.301, 0.218], [0.381, 0.677], [0.481, 0.837], [0.882, 1.36], [1.72, 2.177], [2.34, 2.487], [3.35, 3.497], [4.03, 3.747], [4.86, 4.677], [5.45, 5.037], [5.852, 5.507], [6.793, 6.288], [8.57, 7.977], [9.32, 8.527], [9.799, 9.153], [11.2, 10.604]], "census": [[0.0, -0.014], [0.781, 0.795], [2.24, 1.976], [3.57, 3.404], [4.728, 5.181], [5.99, 6.764], [8.81, 9.574], [9.076, 10.009], [10.55, 11.644], [11.8, 12.973]], "waterloo": [[0.0, 0.008], [0.801, 0.86], [1.162, 1.1], [1.702, 1.641], [2.864, 3.043], [3.77, 3.969], [4.17, 4.259], [5.569, 5.947], [7.212, 7.349], [8.49, 8.229], [11.28, 10.974], [12.43, 11.885], [13.991, 13.346], [14.371, 13.766], [14.551, 14.106], [15.3, 14.9]], "atlantic": [[0.0, 0.003], [1.392, 1.479], [1.673, 1.92], [3.1, 3.359]], "islands": [[0.0, -0.012], [1.374, 1.374], [1.434, 1.614], [1.614, 1.814], [4.17, 4.302], [5.376, 5.776], [5.54, 6.122], [6.16, 6.412], [7.557, 7.896], [8.08, 8.632], [14.217, 14.85]]};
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
