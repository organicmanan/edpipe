"""Numbers and arrays for value_motion.py: y = sin x on [0, 2*pi], its slope and the area under it.

Run it once (and again after any change) to write value_motion_trace.json:
    (. <skill>/scripts/_env.sh; PYTHONPATH=<skill>/scripts "$EDPIPE_PY" lessons/value_motion_solution.py)
"""
import numpy as np
import sympy as sp

N = 121                                    # samples across [0, 2*pi]; the tracker runs 0 .. N-1
x = sp.symbols("x")
f = sp.sin(x)
slope = sp.diff(f, x)                      # cos x
area = sp.integrate(f, (x, 0, x))          # 1 - cos x  (area from 0 up to x)

XS = np.linspace(0, 2 * np.pi, N)
YS = np.sin(XS)
SLOPES = np.cos(XS)
AREAS = 1 - np.cos(XS)

I_TOP = (N - 1) // 4                       # x = pi/2, the top of the hump
I_PI = (N - 1) // 2                        # x = pi, where the curve comes back to 0

# Every number the video says or shows.
assert sp.simplify(slope - sp.cos(x)) == 0
assert sp.simplify(area - (1 - sp.cos(x))) == 0
assert slope.subs(x, 0) == 1
assert slope.subs(x, sp.pi / 2) == 0
assert slope.subs(x, sp.pi) == -1
assert area.subs(x, sp.pi) == 2
assert area.subs(x, 2 * sp.pi) == 0
assert np.isclose(XS[I_TOP], np.pi / 2) and np.isclose(XS[I_PI], np.pi)
assert np.allclose(np.gradient(YS, XS)[5:-5], SLOPES[5:-5], atol=1e-3)

if __name__ == "__main__":
    import edpipe_trace
    edpipe_trace.save(__file__, x=XS, y=YS, slope=SLOPES, area=AREAS, i_top=I_TOP, i_pi=I_PI)
