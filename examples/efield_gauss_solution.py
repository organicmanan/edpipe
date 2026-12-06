"""Solution script for efield_gauss.py. Field lines, flux-line counts and the flux numbers.

Question: Point charges +2 nC and -1 nC sit 4 cm apart. What is the net electric flux through a
          closed surface around (a) the +2 nC charge, (b) the -1 nC charge, (c) both, (d) neither?
The picture is drawn in scene units (1 unit = 1 cm); 8 field lines are drawn per nanocoulomb.
Run it directly to see the checks pass:  python efield_gauss_solution.py
"""
import numpy as np

EPS0 = 8.8541878128e-12                      # F/m
Q_NC = (2, -1)                               # the two charges, in nC
POS = (np.array([-2.0, 0.0]), np.array([2.0, 0.0]))   # scene units (cm)
LINES_PER_NC = 8
DS = 0.04                                    # RK4 step along the line, in cm
FRAME = (15.0, 9.0)                          # integrate well past the visible frame (wide loops come back)


def e_field(p):
    """Direction-only field of the point charges at p (units do not matter for the line shape)."""
    return sum(q * (p - c) / np.linalg.norm(p - c) ** 3 for q, c in zip(Q_NC, POS))


def field_line(start, ds=DS, max_steps=6000, r_stop=0.16):
    """Integrate dp/ds = E/|E| with RK4 from `start`. Stops at a negative charge or the frame edge.
    Returns (points, index of the charge it ended on or None)."""
    unit = lambda p: e_field(p) / np.linalg.norm(e_field(p))
    pts, p = [start], start
    for _ in range(max_steps):
        k1 = unit(p); k2 = unit(p + ds / 2 * k1); k3 = unit(p + ds / 2 * k2); k4 = unit(p + ds * k3)
        p = p + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(p)
        for i, (q, c) in enumerate(zip(Q_NC, POS)):
            if q < 0 and np.linalg.norm(p - c) < r_stop:
                return np.array(pts), i
        if abs(p[0]) > FRAME[0] or abs(p[1]) > FRAME[1]:
            break
    return np.array(pts), None


def seed_lines(r_seed=0.16):
    """Seed LINES_PER_NC * q lines evenly on a small circle around every positive charge."""
    out = []
    for q, c in zip(Q_NC, POS):
        n = LINES_PER_NC * q if q > 0 else 0
        for k in range(n):
            a = 2 * np.pi * (k + 0.5) / n          # half-step offset: no line sits on the axis
            out.append(field_line(c + r_seed * np.array([np.cos(a), np.sin(a)])))
    return out


def crossings(pts, centre, radius):
    """Where one field line crosses the circle |p - centre| = radius: list of (point, +1 out / -1 in)."""
    inside = np.linalg.norm(pts - centre, axis=1) < radius
    flips = np.diff(inside.astype(int))             # -1: went out, +1: came in
    return [(pts[i], -int(flips[i])) for i in np.nonzero(flips)[0]]


LINES = seed_lines()                                  # list of (points, end index)
N_LINES = len(LINES)
N_END_NEG = sum(end == 1 for _, end in LINES)
N_ESCAPE = N_LINES - N_END_NEG

# Gaussian surfaces: name -> (centre, radius, enclosed charge in nC).
SURFACES = {
    "plus": (POS[0], 1.2, Q_NC[0]),
    "minus": (POS[1], 1.2, Q_NC[1]),
    "both": (np.array([0.0, 0.0]), 3.4, sum(Q_NC)),
    "none": (np.array([-2.0, 2.1]), 0.9, 0),
}
CROSS = {}                                            # name -> crossings, ordered around the surface
for name, (c, r, _) in SURFACES.items():
    hits = [h for p, _ in LINES for h in crossings(p, c, r)]
    CROSS[name] = sorted(hits, key=lambda h: -np.arctan2(*(h[0] - c)[::-1]))
COUNTS = {k: (sum(s == 1 for _, s in v), sum(s == -1 for _, s in v)) for k, v in CROSS.items()}
NET = {k: o - i for k, (o, i) in COUNTS.items()}
FLUX = {k: q * 1e-9 / EPS0 for k, (_, _, q) in SURFACES.items()}     # N m^2 / C

# Hand checks. 16 lines leave +2 nC; the -1 nC charge can only take 8, so 8 escape.
assert N_LINES == 16 and N_END_NEG == 8 and N_ESCAPE == 8
assert COUNTS["plus"] == (16, 0) and COUNTS["minus"] == (0, 8)
assert NET == {"plus": 16, "minus": -8, "both": 8, "none": 0}
assert COUNTS["none"][0] == COUNTS["none"][1] > 0            # what goes in comes out
# The picture's rule: net lines = LINES_PER_NC * enclosed charge, for every surface.
assert all(NET[k] == LINES_PER_NC * q for k, (_, _, q) in SURFACES.items())
assert abs(FLUX["plus"] - 225.9) < 0.05 and abs(FLUX["minus"] + 112.9) < 0.05
assert abs(FLUX["both"] - 112.9) < 0.05 and FLUX["none"] == 0

if __name__ == "__main__":
    print("lines", N_LINES, "end on -q", N_END_NEG, "escape", N_ESCAPE)
    print("out/in", COUNTS, "net", NET)
    print("flux", {k: round(v, 1) for k, v in FLUX.items()})
