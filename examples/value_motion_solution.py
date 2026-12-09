"""Numbers and arrays for value_motion.py: y = sin x on [0, 2*pi], its slope and the area under it.

Run it once (and again after any change) to write value_motion_trace.json:
    (. <skill>/scripts/_env.sh; PYTHONPATH=<skill>/scripts "$EDPIPE_PY" lessons/value_motion_solution.py)
The lesson imports the constants below, so every pause lands on an exact value.
"""
import numpy as np
import sympy as sp

x = sp.symbols("x")
f = sp.sin(x)
slope = sp.diff(f, x)                      # cos x
area = sp.integrate(f, (x, 0, x))          # 1 - cos x  (area from 0 up to x)

# The marked x values: where the sweeps stop. The lesson animates the tracker to these.
X_TOP = float(sp.pi / 2)                   # top of the hump
X_PI = float(sp.pi)                        # the curve is back at 0
X_END = float(2 * sp.pi)

# What the live numbers must show there (2 decimal places).
SLOPE_TOP, SLOPE_PI, SLOPE_END = 0, -1, 1
AREA_PI, AREA_END = 2, 0

# Samples for the shaded region and for np.interp. linspace includes both ends exactly.
XS = np.linspace(0, X_END, 121)
YS = np.sin(XS)
AREAS = 1 - np.cos(XS)


def slope_at(xv):
    """Closed form of the slope: use it when you have one."""
    return float(np.cos(xv))


# Every number the video says or shows.
assert sp.simplify(slope - sp.cos(x)) == 0
assert sp.simplify(area - (1 - sp.cos(x))) == 0
assert slope.subs(x, sp.pi / 2) == SLOPE_TOP
assert slope.subs(x, sp.pi) == SLOPE_PI
assert slope.subs(x, 2 * sp.pi) == SLOPE_END
assert area.subs(x, sp.pi) == AREA_PI
assert area.subs(x, 2 * sp.pi) == AREA_END
# The live numbers at the stops round to exactly these (no -0.00, no 1.99).
for got, want in [(slope_at(X_TOP), SLOPE_TOP), (slope_at(X_PI), SLOPE_PI), (slope_at(X_END), SLOPE_END),
                  (np.interp(X_PI, XS, AREAS), AREA_PI), (np.interp(X_END, XS, AREAS), AREA_END)]:
    assert f"{round(got, 2) + 0.0:.2f}" == f"{want:.2f}", (got, want)
assert np.allclose(np.gradient(YS, XS)[5:-5], np.cos(XS)[5:-5], atol=1e-3)

if __name__ == "__main__":
    import edpipe_trace
    edpipe_trace.save(__file__, x=XS, y=YS, area=AREAS)
