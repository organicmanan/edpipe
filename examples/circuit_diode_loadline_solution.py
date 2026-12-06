"""Solution script for circuit_diode_loadline.py. Every number the scene shows is computed here.

Question: A source VS = 2 V drives a diode through R = 100 ohm. The diode obeys
I = IS*(exp(V/VT) - 1) with IS = 1 pA, VT = 25 mV. Find the operating point (VD, ID).

Two curves, one unknown point: the load line I = (VS - V)/R (the resistor + source) and the diode
curve. Q is where they cross; there is no closed form, so it is solved numerically (bisection).
Run directly to see the checks pass.
"""
import numpy as np

IS, VT, R, VS = 1e-12, 0.025, 100.0, 2.0
VS_SWEEP = (1.0, 3.0)            # the scene slides VS between these to show Q moving


def diode_i(v):
    """Diode current in amps at voltage v."""
    return IS * (np.exp(v / VT) - 1)


def load_i(v, vs=VS):
    """Current the source + resistor can supply when the diode sits at voltage v."""
    return (vs - v) / R


def q_point(vs=VS):
    """(VD, ID): bisection on f(v) = diode_i(v) - load_i(v), which rises monotonically through 0."""
    lo, hi = 0.0, vs
    for _ in range(80):
        mid = (lo + hi) / 2
        if diode_i(mid) - load_i(mid, vs) > 0:
            hi = mid
        else:
            lo = mid
    v = (lo + hi) / 2
    return v, load_i(v, vs)


VD, ID = q_point()
V_INTERCEPT, I_INTERCEPT = VS, VS / R        # where the load line meets the axes

# ---- checks ---------------------------------------------------------------------------------
assert abs(diode_i(VD) - load_i(VD)) < 1e-9                       # Q is on both curves
_v = 0.6                                                          # second method: Newton
for _ in range(50):
    _v -= (diode_i(_v) - load_i(_v)) / (IS / VT * np.exp(_v / VT) + 1 / R)
assert abs(_v - VD) < 1e-9
assert abs(VD - 0.584) < 1e-3 and abs(ID * 1e3 - 14.16) < 0.01    # hand-checked: 0.584 V, 14.2 mA
assert abs(VD + ID * R - VS) < 1e-9                               # KVL closes
(_va, _ia), (_vb, _ib) = q_point(VS_SWEEP[0]), q_point(VS_SWEEP[1])
assert _ib / _ia > 5 and _vb - _va < 0.06     # current changes a lot, the diode voltage barely

T = dict(VS=f"{VS:g}", R=f"{R:g}", VD=f"{VD:.3f}", ID=f"{ID * 1e3:.1f}", IMAX=f"{I_INTERCEPT * 1e3:g}",
         VR=f"{VS - VD:.3f}")

if __name__ == "__main__":
    print(T, q_point(1.0), q_point(3.0), "all checks pass")
