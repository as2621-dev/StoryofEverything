/* v10: moves every cue of a v9 scene onto the same word of the final narration.
 * MAP: scene id -> [[v9 scene second, v10 scene second], ...], written by final_v10/retime.py; straight lines between the points.
 * WARP(id, tl) goes over the scene's finished timeline once: each tween gets a new start and length, so it stays an ordinary timeline. */
(function () {
  "use strict";
  var MAP = {"peril": [[0.0, 0.0], [0.837, 0.817], [1.467, 1.727], [2.077, 2.057], [2.797, 2.887], [3.907, 3.797], [4.602, 4.558], [6.265, 6.099], [8.247, 8.287], [9.347, 9.197], [10.39, 9.88], [11.567, 10.921], [12.497, 11.341], [12.647, 11.781], [13.254, 12.281], [14.015, 13.081], [14.796, 13.642], [17.547, 16.383], [17.747, 16.423], [18.477, 16.983], [18.86, 17.523], [19.621, 18.004], [20.587, 19.192], [21.903, 20.365], [22.207, 20.832], [22.764, 21.065], [24.946, 23.267], [25.567, 23.527], [25.907, 23.787], [26.757, 24.812], [27.757, 25.622], [28.4, 26.32]], "air": [[0.0, 0.0], [0.837, 0.817], [1.467, 1.727], [2.077, 2.057], [2.797, 2.887], [3.907, 3.797], [4.602, 4.558], [6.265, 6.099], [8.247, 8.287], [9.347, 9.197], [10.39, 9.88], [11.567, 10.921], [12.497, 11.341], [12.647, 11.781], [13.254, 12.281], [14.015, 13.081], [14.796, 13.642], [17.547, 16.383], [17.747, 16.423], [18.477, 16.983], [18.86, 17.523], [19.621, 18.004], [20.587, 19.192], [21.903, 20.365], [22.207, 20.832], [22.764, 21.065], [24.946, 23.267], [25.567, 23.527], [25.907, 23.787], [26.757, 24.812], [27.757, 25.622], [28.697, 26.642], [29.507, 27.362], [36.827, 34.682], [38.307, 36.202], [38.697, 36.442], [42.287, 40.105], [42.937, 40.425], [44.871, 42.296], [45.647, 42.916], [46.993, 44.515], [48.495, 46.037], [49.237, 46.658], [49.667, 46.798], [51.147, 48.305], [52.057, 49.375], [52.76, 49.799], [53.761, 50.679], [54.922, 52.12], [58.267, 55.465], [62.129, 58.562], [64.157, 60.471], [64.787, 61.381], [67.287, 64.151], [68.399, 65.487], [69.537, 66.531], [70.503, 67.568], [71.447, 68.351], [72.306, 69.369], [73.898, 70.981], [74.038, 71.402], [74.578, 71.923], [74.778, 72.324], [75.459, 73.185], [75.659, 73.546], [76.58, 74.467], [76.66, 74.648], [77.08, 75.149], [77.281, 75.329], [77.767, 75.5], [78.407, 76.45], [79.723, 77.834], [80.844, 78.976], [82.845, 80.819], [83.726, 81.42], [84.207, 82.021], [86.388, 84.242], [86.809, 84.763], [88.297, 85.663], [89.817, 87.292], [90.638, 87.965], [91.339, 88.726], [93.204, 90.387], [93.945, 91.347], [96.72, 94.183]]};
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
