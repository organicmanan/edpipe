"""Solution script for circuit_opamp.py. Every number the scene shows is computed and checked here.

Question: In the inverting amplifier, Rin = 10 k and Rf = 47 k. The op-amp is ideal.
  (a) Find Vout when Vin = 0.5 V.   (b) Sketch vout(t) for vin(t) = 0.5 sin(2*pi*1000 t) V.

Hand model (ideal op-amp, negative feedback): no current into either input, and V- = V+.
Run directly to see the checks pass.
"""
from fractions import Fraction as F

import numpy as np
import sympy as sp

# ---- givens ---------------------------------------------------------------------------------
RIN, RF = F(10_000), F(47_000)
VIN = F(1, 2)                    # volts (DC value for part a, amplitude for part b)
FREQ = 1000                      # hertz

# ---- (a) virtual short + KCL at the inverting node -----------------------------------------
V_PLUS = F(0)                    # non-inverting input is grounded
V_MINUS = V_PLUS                 # virtual short: feedback holds V- at V+
I_IN = (VIN - V_MINUS) / RIN     # all of it must go through Rf (no current into the op-amp)
I_F = I_IN
VOUT = V_MINUS - I_F * RF
GAIN = -RF / RIN

# ---- checks ---------------------------------------------------------------------------------
_vm, _vo, _A = sp.symbols("vm vo A")
# finite-gain op-amp vo = A(0 - vm), KCL at the inverting node, then let A -> infinity
_s = sp.solve([sp.Eq((VIN - _vm) / RIN, (_vm - _vo) / RF), sp.Eq(_vo, -_A * _vm)], [_vm, _vo], dict=True)[0]
assert sp.limit(_s[_vo], _A, sp.oo) == sp.Rational(VOUT.numerator, VOUT.denominator)
assert sp.limit(_s[_vm], _A, sp.oo) == 0                  # the virtual short is a consequence
assert GAIN == F(-47, 10) and VOUT == F(-235, 100) and I_IN == F(50, 10**6)


# ---- (b) waveforms: functions the scene plots (time in milliseconds) -----------------------
def vin_t(t_ms):
    return float(VIN) * np.sin(2 * np.pi * FREQ * t_ms / 1000)


def vout_t(t_ms):
    return float(GAIN) * vin_t(t_ms)


VOUT_PEAK = abs(GAIN) * VIN
PERIOD_MS = 1000 / FREQ
assert abs(vout_t(0.25) - float(VOUT)) < 1e-12            # input peak -> output trough

T = dict(RIN="10", RF="47", VIN="0.5", I="50", VOUT=f"{float(VOUT):.2f}", GAIN=f"{float(GAIN):.1f}",
         PEAK=f"{float(VOUT_PEAK):.2f}")
assert float(T["RIN"]) * 1000 == RIN and float(T["RF"]) * 1000 == RF and float(T["VIN"]) == VIN
assert float(T["I"]) == I_IN * 10**6

if __name__ == "__main__":
    print(T, "all checks pass")
