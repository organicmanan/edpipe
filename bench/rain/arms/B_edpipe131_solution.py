from fractions import Fraction as F
D = 100; VR = 8; RHO = F(1,2); H = F(8,5); WID = F(1,2); DEP = F(1,5)
A_TOP = WID*DEP; A_FR = H*WID
WALK, RUN = 2, 5
TOP_RATE = RHO*A_TOP*VR            # mL per s
COL = A_TOP*VR                     # m^3 column per s
def t(v): return F(D, v)
def top(v): return TOP_RATE*t(v)
def side(v, w): return RHO*A_FR*abs(v-w)*t(v)
def total(v, w): return top(v)+side(v, w)
TUNNEL_VOL = A_FR*D
TUNNEL = RHO*TUNNEL_VOL
WIND = 3; WEAK = F(1,2)
def sp(x):
    """A number as it is spoken: exact decimals plainly, others as 'about'."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    if x.denominator == 1:
        s = str(x.numerator)
    elif 10 % x.denominator == 0 or 100 % x.denominator == 0:
        s = f"{float(x):g}"
    else:
        s = f"about {float(x):.1f}"
    return ("minus " if neg else "") + s

W_STAR = A_TOP*VR/A_FR
FRONT_RATE = RHO*A_FR        # mL per metre of closing (per second per m/s)
WIND_RATE = RHO*A_FR*WIND    # 1.2 mL/s
assert TUNNEL == 40 and TOP_RATE == F(2,5) and WIND_RATE == F(6,5)
assert total(WALK,0) == 60 and total(RUN,0) == 48
assert total(WALK,-WIND) == 120 and total(RUN,-WIND) == 72
assert total(WALK,WIND) == 40 and total(WIND,WIND) == F(40,3) and total(RUN,WIND) == 24
assert total(RUN,WEAK) == 44 and total(WEAK,WEAK) == 80 and W_STAR == 1
for w in (0,-WIND,WIND,WEAK):
    for v in (WALK,RUN,10):
        if v > w:
            assert total(v,w) == TUNNEL + (TOP_RATE - RHO*A_FR*w)*t(v)
