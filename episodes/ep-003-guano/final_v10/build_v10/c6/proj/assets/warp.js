/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = {"c6a-rig": [[0.0, 0.0], [0.851, 0.931], [1.973, 2.36], [3.2, 3.37], [3.41, 4.07], [3.577, 4.315], [5.24, 6.257], [6.02, 7.41], [6.78, 7.93], [8.508, 9.781], [9.9, 10.672]], "c6a-split": [[0.0, 0.017], [0.491, 0.33], [1.812, 1.651], [2.28, 2.309], [3.66, 3.589], [5.016, 5.157], [5.45, 5.379], [6.077, 6.238], [7.1, 7.139], [7.559, 7.76], [8.5, 8.594]], "c6a-spend": [[0.0, -0.016], [1.321, 1.155], [2.342, 2.276], [2.63, 2.694], [3.16, 3.084], [4.103, 4.178], [4.163, 4.358], [4.363, 4.618], [4.623, 4.878], [4.95, 5.014], [5.824, 6.099], [6.084, 6.259], [7.54, 7.624], [8.7, 8.904], [9.567, 10.023], [10.808, 11.284], [11.23, 11.504], [12.049, 12.345], [14.013, 14.487], [14.335, 14.956], [14.596, 15.086], [14.778, 15.35], [17.9, 18.234]], "c6b-fund": [[0.0, 0.005], [0.891, 0.828], [3.13, 3.727], [3.955, 4.474], [4.416, 4.995], [4.74, 5.497], [5.28, 5.667], [7.44, 7.859], [8.121, 8.68], [8.401, 9.161], [10.382, 11.403], [13.564, 14.586], [13.624, 14.747], [14.504, 15.648], [14.76, 16.109], [15.49, 16.749], [16.565, 18.25], [17.12, 18.619], [18.006, 19.892], [18.847, 20.693], [21.37, 23.379], [21.708, 23.896], [22.889, 24.797], [23.729, 25.698], [25.0, 26.836]], "c6b-fair": [[0.0, -0.011], [1.14, 1.009], [1.91, 1.989], [6.0, 6.239], [7.384, 7.831], [7.764, 8.439], [8.224, 8.719], [9.004, 9.792], [9.67, 10.429], [10.685, 11.612], [11.82, 12.739], [12.47, 12.999], [12.766, 13.233], [14.267, 14.893], [14.887, 15.693], [16.43, 17.179], [16.648, 17.474], [16.768, 17.774], [17.008, 18.074], [18.509, 19.695], [19.089, 20.475], [22.8, 23.822]], "c6c-cost": [[0.0, 0.005], [0.671, 0.61], [1.714, 1.893], [2.44, 2.629], [3.47, 3.319], [4.101, 4.037], [4.161, 4.218], [5.02, 5.159], [5.886, 5.942], [6.929, 7.064], [8.482, 8.456], [8.8, 8.809]], "c6c-guards": [[0.0, -0.004], [0.215, 0.189], [0.925, 0.979], [2.085, 1.749], [3.205, 2.799], [5.435, 4.239], [5.605, 4.679], [5.961, 5.114], [7.403, 6.236], [7.723, 6.316], [7.983, 6.516], [9.985, 8.558], [10.555, 8.898], [12.788, 10.74], [13.525, 11.1], [14.83, 12.342], [15.225, 12.619], [16.091, 13.503], [17.275, 14.349], [17.593, 15.145], [17.873, 15.285], [19.095, 16.759], [20.0, 18.337]], "c6c-dusk": [[0.0, -0.002], [0.775, 1.35], [1.155, 1.881], [1.655, 2.281], [2.055, 2.462], [2.605, 2.93], [3.135, 3.66], [3.916, 4.543], [4.285, 5.1], [7.057, 7.566], [7.797, 8.467], [10.037, 10.668], [10.975, 11.78], [12.158, 13.01], [12.795, 13.391], [13.058, 13.731], [14.078, 14.692], [14.858, 15.813], [15.899, 16.733], [16.265, 17.18], [17.339, 17.874], [18.119, 18.595], [18.845, 19.45], [19.535, 20.0], [20.015, 20.63], [20.715, 21.2], [21.215, 21.8], [22.105, 22.43], [23.555, 23.85], [24.061, 24.5], [24.905, 25.14], [29.45, 29.817]]};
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
