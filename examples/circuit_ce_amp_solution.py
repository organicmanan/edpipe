"""Solution script for circuit_ce_amp.py. Every number the scene shows is computed and checked here.

Question: A voltage-divider-biased common-emitter amplifier has VCC = 15 V, R1 = 47 k, R2 = 10 k,
RC = 4.7 k, RE = 1 k (fully bypassed by CE), load RL = 10 k, beta = 100. Take VBE = 0.7 V, VT = 25 mV.
  (a) Find the operating point IB, IC, VCE.   (b) Find the mid-band voltage gain Av = vout / vin.

Hand models: VBE = 0.7 V constant, IC = beta*IB, coupling/bypass capacitors are AC shorts, ro = infinity.
Run directly (python circuit_ce_amp_solution.py) to see the checks pass.
"""
from fractions import Fraction as F

import sympy as sp

# ---- givens (exact, SI units: volts, ohms) -------------------------------------------------
VCC, VBE, VT, BETA = F(15), F(7, 10), F(25, 1000), 100
R1, R2, RC, RE, RL = F(47_000), F(10_000), F(4_700), F(1_000), F(10_000)

# ---- (a) DC: Thevenin of the divider, then the base loop -----------------------------------
VTH = VCC * R2 / (R1 + R2)                    # open-circuit base voltage
RTH = R1 * R2 / (R1 + R2)                     # R1 || R2
IB = (VTH - VBE) / (RTH + (BETA + 1) * RE)    # KVL: VTH = IB*RTH + VBE + (beta+1)*IB*RE
IC = BETA * IB
IE = (BETA + 1) * IB
VE = IE * RE
VB = VE + VBE
VC = VCC - IC * RC
VCE = VC - VE
I_R1 = (VCC - VB) / R1                        # divider current (drives the dot speed on R1)

# ---- (b) small signal: hybrid-pi parameters at that operating point ------------------------
GM = IC / VT                                  # slope of the IC-VBE exponential at Q
RPI = BETA / GM                               # = VT / IB
RLOAD = RC * RL / (RC + RL)                   # RC || RL, what the collector current source drives
AV = -GM * RLOAD                              # vout = -(gm*vpi)*(RC||RL), vpi = vin
RIN = 1 / (1 / R1 + 1 / R2 + 1 / RPI)         # R1 || R2 || rpi, seen by the source

# ---- checks: a second method, and hand-checked values --------------------------------------
_ib, _vb = sp.symbols("ib vb")
_sol = sp.solve([sp.Eq((VCC - _vb) / R1, _vb / R2 + _ib),            # KCL at the base node
                 sp.Eq(_vb, VBE + (BETA + 1) * _ib * RE)], [_ib, _vb], dict=True)[0]
assert sp.nsimplify(_sol[_ib]) == sp.Rational(IB.numerator, IB.denominator)
assert sp.nsimplify(_sol[_vb]) == sp.Rational(VB.numerator, VB.denominator)
assert abs(float(VTH) - 2.632) < 1e-3 and abs(float(RTH) - 8246) < 1
assert abs(float(IB) * 1e6 - 17.68) < 0.01           # 17.68 uA
assert abs(float(IC) * 1e3 - 1.768) < 0.001          # 1.768 mA
assert abs(float(VCE) - 4.90) < 0.01                 # 4.90 V
assert VCE > F(2, 10) and VB - VC < F(5, 10)         # forward-active, as the model assumed
assert abs(float(GM) * 1e3 - 70.7) < 0.1             # 70.7 mS
assert abs(float(RPI) - 1414) < 1                    # 1.41 k
assert abs(float(RLOAD) - 3197) < 1                  # 3.20 k
assert abs(float(AV) + 226.1) < 0.1                  # -226


# ---- formatting helpers the scene uses (so no number is typed there) -----------------------
def num(x, digits=3):
    """A value as a short decimal string with `digits` significant figures, e.g. 17.7 or 4.90."""
    s = f"{float(x):.{digits}g}"
    if "e" in s:
        s = f"{float(x):.0f}"
    if "." in s and len(s.replace(".", "").replace("-", "").lstrip("0")) < digits:
        s += "0" * (digits - len(s.replace(".", "").replace("-", "").lstrip("0")))
    return s


def kohm(r, digits=3):
    return num(r / 1000, digits)


T = dict(                                     # ready-to-show strings
    VCC=num(VCC, 2), VBE=num(VBE, 1), beta=str(BETA),
    R1=kohm(R1, 2), R2=kohm(R2, 2), RC=kohm(RC, 2), RE=kohm(RE, 1), RL=kohm(RL, 2),
    VTH=num(VTH), RTH=kohm(RTH), IB=num(IB * 10**6), IC=num(IC * 1000), IE=num(IE * 1000),
    VB=num(VB), VE=num(VE), VC=num(VC), VCE=num(VCE), VT=num(VT * 1000, 2),
    GM=num(GM * 1000), RPI=kohm(RPI), RLOAD=kohm(RLOAD), AV=num(AV), bRE=kohm((BETA + 1) * RE),
)

if __name__ == "__main__":
    for k, v in T.items():
        print(f"{k:6s} {v}")
    print("all checks pass")
