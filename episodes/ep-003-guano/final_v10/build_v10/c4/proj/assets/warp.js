/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = {"c4a-spend": [[0.0, 0.0], [1.214, 1.294], [1.553, 1.523], [2.893, 3.013], [3.795, 4.213], [4.236, 4.483], [4.876, 5.301], [6.537, 6.944], [7.658, 8.246], [7.838, 8.566], [9.4, 10.129], [9.643, 10.493], [10.16, 10.87], [12.011, 12.682], [12.571, 13.283], [12.711, 13.672], [14.211, 15.032], [14.921, 15.832], [15.892, 16.725], [15.972, 17.045], [16.072, 17.165], [17.151, 17.992], [17.271, 18.272], [17.632, 18.706], [18.091, 19.082], [18.381, 19.572], [19.151, 20.312], [20.111, 20.912], [23.034, 23.75], [24.191, 24.652], [24.414, 24.951], [25.854, 26.092], [26.834, 27.032], [27.671, 27.532], [28.061, 28.102], [30.041, 29.952], [31.876, 31.816], [32.956, 32.716], [34.8, 34.596]], "c4b-pardo": [[0.0, -0.014], [0.757, 0.758], [1.816, 1.657], [2.76, 2.661], [4.021, 3.802], [4.666, 4.267], [5.126, 4.967], [8.107, 7.388], [8.466, 7.917], [9.99, 9.257], [10.15, 9.571], [10.526, 9.997], [12.856, 12.307], [13.995, 13.197], [15.878, 15.019], [15.936, 15.167], [17.9, 17.39]], "c4c-loans": [[0.0, -0.01], [1.049, 1.178], [2.641, 2.669], [3.179, 2.898], [3.479, 3.718], [3.742, 3.99], [5.324, 5.091], [6.439, 6.071], [8.559, 7.712], [9.248, 8.512], [12.451, 11.454], [15.374, 14.575], [15.489, 14.828], [16.9, 16.188]], "c4e-fall": [[0.0, 0.006], [0.737, 0.717], [1.605, 1.398], [3.145, 2.896], [3.645, 3.301], [4.355, 3.702], [5.691, 4.884], [6.032, 5.244], [7.6, 7.31]], "c4f-president": [[0.0, 0.006], [1.007, 1.333], [2.477, 2.214], [2.607, 2.474], [2.849, 2.754], [4.11, 3.855], [5.911, 5.696], [6.377, 5.956], [7.947, 7.353], [8.633, 8.257], [10.417, 9.793], [12.367, 11.953], [13.717, 12.84], [13.837, 13.14], [14.678, 13.883], [16.7, 16.163]], "c4i-bare": [[0.0, -0.009], [0.815, 0.91], [1.287, 1.05], [2.929, 2.557], [3.635, 2.778], [4.265, 3.38], [5.033, 3.601], [7.1, 5.909]], "c4h-crash": [[0.0, -0.016], [1.575, 1.742], [2.976, 2.843], [3.395, 3.342], [3.965, 3.672], [7.255, 7.112], [8.959, 8.526], [10.1, 9.747], [10.635, 10.162], [11.701, 11.248], [12.555, 12.222], [14.755, 14.182], [16.224, 15.77], [16.635, 16.412], [17.825, 17.451], [18.165, 17.902], [20.65, 20.449]]};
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
