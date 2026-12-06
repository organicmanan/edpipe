"""Solution script for rc_phasor.py. Every number the scene shows is computed and asserted here.

Question: A 300 ohm resistor and a 2.5 uF capacitor are in series across an AC source
          v_S = 10 sin(1000 t) V. Find the impedance, the current, V_R, V_C and the phase angle.
Run it directly to see the checks pass:  python rc_phasor_solution.py
"""
import sympy as sp

R = sp.Integer(300)                 # ohm
C = sp.Rational(25, 10**7)          # farad (2.5 uF)
W = sp.Integer(1000)                # rad/s
VS = sp.Integer(10)                 # volt, peak

XC = 1 / (W * C)                    # capacitive reactance, ohm
Z = R - sp.I * XC                   # impedance, ohm  (Z = R - j/(wC))
Z_ABS = sp.Abs(Z)
I_PEAK = VS / Z_ABS                 # ampere, peak
VR = I_PEAK * R                     # volt, peak (in phase with the current)
VC = I_PEAK * XC                    # volt, peak (90 degrees behind the current)
PHI = sp.atan2(-XC, R)              # phase of Z: the source lags the current by |PHI|
PHI_DEG = float(sp.deg(PHI))

# Hand-checked values (a 3-4-5 triangle scaled by 100 ohm and by 2 volt).
assert XC == 400 and Z_ABS == 500 and Z == 300 - 400 * sp.I
assert I_PEAK == sp.Rational(1, 50) and VR == 6 and VC == 8
assert VR**2 + VC**2 == VS**2                       # the phasor sum closes
assert abs(PHI_DEG + 53.13) < 0.01

# Second check: add the two sine waves point by point; the sum must be the source wave.
t = sp.symbols("t", real=True)
i_t = I_PEAK * sp.sin(W * t - PHI)                  # current leads the source by |PHI|
vr_t, vc_t = R * i_t, VC * sp.sin(W * t - PHI - sp.pi / 2)
for tv in (0, 0.0007, 0.0031, 0.005):
    assert abs(float((vr_t + vc_t - VS * sp.sin(W * t)).subs(t, tv))) < 1e-9

# Plain floats / ints for the scene.
R_OHM, XC_OHM, Z_OHM = int(R), int(XC), int(Z_ABS)
C_UF, W_RAD = float(C * 10**6), int(W)
VS_V, VR_V, VC_V = int(VS), int(VR), int(VC)
I_MA = int(I_PEAK * 1000)
PHI_ABS_DEG = round(abs(PHI_DEG), 1)                # 53.1
PERIOD_MS = float(2 * sp.pi / W * 1000)             # 6.283 ms
PHI_RAD = float(PHI)                                # -0.927 rad
T_FLAT_MS = float((2 * sp.pi + PHI) / W * 1000)     # first time the V_R phasor points along +x
assert abs(PERIOD_MS - 6.283) < 1e-3 and abs(T_FLAT_MS - 5.356) < 1e-3

if __name__ == "__main__":
    print(f"X_C={XC_OHM} ohm  Z={Z}  |Z|={Z_OHM} ohm  I={I_MA} mA  V_R={VR_V} V  V_C={VC_V} V  phase={PHI_DEG:.2f} deg")
