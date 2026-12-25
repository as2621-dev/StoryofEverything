"""How far would a GPS dot move if nobody corrected the satellite clocks for relativity?

Every satellite clock gains the same 38.6 microseconds a day. This places a receiver in Barbados, lets the clocks run
fast for a number of days, then solves for the position the way a receiver does.

Two cases:
  A. four or more satellites: the receiver solves for its place AND its own clock (how GPS really works)
  B. three satellites and a receiver clock assumed perfect (where the "11 km a day" figure would apply)

Simple model: circular orbits, no atmosphere, no eccentricity. Run: python check_relativity.py
"""
import math

C = 299_792_458.0            # speed of light, m/s
MU = 3.986004418e14          # Earth's gravity constant
OMEGA = 7.2921151467e-5      # Earth's spin, rad/s
A = 26_559_700.0             # GPS orbit radius, m
GAIN_PER_DAY = 38.6e-6       # seconds gained per day by an uncorrected clock
LAT, LON, R = math.radians(13.1), math.radians(-59.6), 6_371_000.0


def satellite(plane, slot, t):
    """Position of a satellite at time t, in a frame that does not turn with the Earth."""
    inc, node = math.radians(55), math.radians(60 * plane)
    u = math.radians(90 * slot + 15 * plane) + math.sqrt(MU / A**3) * t
    x, y = A * math.cos(u), A * math.sin(u)
    return (x * math.cos(node) - y * math.cos(inc) * math.sin(node),
            x * math.sin(node) + y * math.cos(inc) * math.cos(node),
            y * math.sin(inc))


def ground(t):
    lon = LON + OMEGA * t
    return (R * math.cos(LAT) * math.cos(lon), R * math.cos(LAT) * math.sin(lon), R * math.sin(LAT))


def solve(rows, rhs):
    """Least squares by the normal equations, with Gaussian elimination."""
    n = len(rows[0])
    m = [[sum(r[i] * r[j] for r in rows) for j in range(n)] + [sum(r[i] * b for r, b in zip(rows, rhs))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                f = m[k][i] / m[i][i]
                m[k] = [a - f * b for a, b in zip(m[k], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def fix(days, solve_clock, count):
    now = days * 86400.0
    gain = GAIN_PER_DAY * days
    here = ground(now)
    up = [h / R for h in here]
    signals = []
    for plane in range(6):
        for slot in range(4):
            sent = now
            for _ in range(6):                                   # when did this signal leave?
                s = satellite(plane, slot, sent)
                sent = now - math.dist(s, here) / C
            s = satellite(plane, slot, sent)
            height = sum((a - b) * u for a, b, u in zip(s, here, up)) / math.dist(s, here)
            if height > math.sin(math.radians(10)):
                stamp = sent + gain                              # the time the fast clock writes on it
                signals.append((height, plane, slot, stamp, C * (now - stamp)))
    signals.sort(reverse=True)
    signals = signals[:count] if count else signals
    guess, clock = [h * 0.99 for h in here], 0.0
    for _ in range(12):
        rows, rhs = [], []
        for _, plane, slot, stamp, measured in signals:
            s = satellite(plane, slot, stamp)                    # the receiver looks up the satellite at the stamped time
            d = math.dist(s, guess)
            row = [(g - a) / d for g, a in zip(guess, s)]
            rows.append(row + [1.0] if solve_clock else row)
            rhs.append(measured - d - clock)
        step = solve(rows, rhs)
        guess = [g + ds for g, ds in zip(guess, step)]
        clock += step[3] if solve_clock else 0.0
    believed = now + (-clock / C if solve_clock else 0.0)        # the time the receiver now thinks it is
    turn = OMEGA * (believed - now)                              # it turns the Earth by that time to draw the map
    x, y, z = guess
    x, y = x * math.cos(turn) + y * math.sin(turn), -x * math.sin(turn) + y * math.cos(turn)
    return math.dist((x, y, z), here), len(signals)


if __name__ == "__main__":
    for days in (0, 1, 7, 30):
        a, n = fix(days, True, None)
        b, k = fix(days, False, 3)
        print(f"{days:>2} days: clock error in distance {C * GAIN_PER_DAY * days / 1000:8.2f} km | "
              f"A. real method, {n} satellites: dot off by {a:7.3f} m | B. {k} satellites, no clock step: off by {b / 1000:8.2f} km")
