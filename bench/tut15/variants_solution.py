"""Blind benchmark, sheet tut15 (Markov chains): exact answer key for bench/tut15/variants.md.

Run:  python bench/tut15/variants_solution.py      (asserts every answer, prints the key)
Never show this file or its output to whoever is being tested.

KEY maps answer id -> dict(skill, transfer, type, value). Types:
  frac  one exact number (Fraction)       vec  list of Fractions, in the state order of the question
  yn    True / False                      int  whole number        set  set of state labels (strings)
"""
import sys
from fractions import Fraction as F
from math import gcd

sys.dont_write_bytecode = True


# ---------- exact helpers (self-contained on purpose) ----------
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_pow(P, n):
    R = P
    for _ in range(n - 1):
        R = mat_mul(R, P)
    return R


def step(v, P):
    return [sum(v[i] * P[i][j] for i in range(len(P))) for j in range(len(P))]


def chain(rows):
    P = [[F(x) for x in r] for r in rows]
    assert all(sum(r) == 1 and all(x >= 0 for x in r) for r in P), "every row must sum to 1"
    return P


def stationary(P):
    """Solve pi P = pi, sum pi = 1 exactly; then verify pi P == pi exactly."""
    n = len(P)
    rows = [[P[j][i] - (1 if i == j else 0) for j in range(n)] + [F(0)] for i in range(n - 1)]
    rows.append([F(1)] * n + [F(1)])
    for c in range(n):
        p = next(r for r in range(c, n) if rows[r][c] != 0)   # StopIteration = pi not unique
        rows[c], rows[p] = rows[p], rows[c]
        rows[c] = [x / rows[c][c] for x in rows[c]]
        for r in range(n):
            if r != c and rows[r][c] != 0:
                f = rows[r][c]
                rows[r] = [a - f * b for a, b in zip(rows[r], rows[c])]
    pi = [rows[i][n] for i in range(n)]
    assert step(pi, P) == pi and sum(pi) == 1 and all(x >= 0 for x in pi)
    return pi


def reach(P):
    n = len(P)
    R = [[i == j or P[i][j] > 0 for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                R[i][j] = R[i][j] or (R[i][k] and R[k][j])
    return R


def irreducible(P):
    return all(all(r) for r in reach(P))


def transient_states(P):
    """State i is transient iff it can reach some j that cannot come back (finite chain)."""
    R = reach(P)
    return {i for i in range(len(P)) if any(R[i][j] and not R[j][i] for j in range(len(P)))}


def period(P, s, upto=24):
    g, M = 0, P
    for n in range(1, upto + 1):
        if M[s][s] > 0:
            g = gcd(g, n)
        M = mat_mul(M, P)
    return g


def converges(P):
    """Does P^n settle? Compare two consecutive high powers (exact)."""
    A = mat_pow(P, 64)
    B = mat_mul(A, P)
    return all(abs(a - b) < F(1, 10**6) for ra, rb in zip(A, B) for a, b in zip(ra, rb))


KEY = {}
SKILLS = {
    "q1": "Q1 n-step transition probabilities",
    "q2": "Q2 random start, marginals, exact path",
    "q3": "Q3 words -> TPM -> steady state",
    "q4": "Q4 classify the states",
    "q5": "Q5 two-state chain",
    "q6": "Q6 steady state + justify",
}


def put(aid, typ, value, expect):
    """Record an answer; `expect` is the hand-checked literal, so a typo in a chain fails loudly."""
    assert value == expect, f"{aid}: computed {value}, expected {expect}"
    q = aid[:2]
    KEY[aid] = dict(skill=SKILLS[q], transfer="near" if aid[2] == "n" else "far", type=typ, value=value)


# ================= Q1: one step, n steps =================
P = chain([[F(1, 10), F(6, 10), F(3, 10)], [F(5, 10), F(2, 10), F(3, 10)], [F(3, 10), F(3, 10), F(4, 10)]])
put("q1n.a", "frac", P[1][0], F(1, 2))
put("q1n.b", "frac", mat_pow(P, 2)[2][0], F(3, 10))
assert mat_pow(P, 2)[2][0] == sum(P[2][k] * P[k][0] for k in range(3))        # second way: sum over middles

P = chain([[0, F(1, 2), F(1, 2), 0], [F(1, 4), 0, F(1, 4), F(1, 2)], [0, F(1, 3), F(1, 3), F(1, 3)],
           [F(1, 2), 0, 0, F(1, 2)]])
put("q1f.a", "frac", mat_pow(P, 2)[1][3], F(1, 3))
put("q1f.b", "frac", mat_pow(P, 3)[0][0], F(1, 4))
first3 = sum(P[0][k] * P[k][2] for k in range(4) if k != 2)                   # not in 3 at step 1, in 3 at step 2
put("q1f.c", "frac", first3, F(1, 8))

# ================= Q2: random start =================
P = chain([[F(1, 2), F(1, 2), 0], [F(1, 3), F(1, 3), F(1, 3)], [0, F(1, 4), F(3, 4)]])
s0 = [F(1, 2), F(1, 4), F(1, 4)]
x2 = step(step(s0, P), P)
assert x2 == step(s0, mat_pow(P, 2)) and sum(x2) == 1
put("q2n.i", "frac", x2[0], F(43, 144))
put("q2n.ii", "frac", s0[1] * P[1][0] * P[0][0] * P[0][1], F(1, 48))

P = chain([[0, F(1, 2), F(1, 2)], [F(1, 2), 0, F(1, 2)], [F(1, 4), F(1, 4), F(1, 2)]])
s0 = [F(1, 5), F(3, 5), F(1, 5)]
x1 = step(s0, P)
x3 = step(step(x1, P), P)
assert x3 == step(s0, mat_pow(P, 3)) and sum(x3) == 1
put("q2f.i", "frac", x3[0], F(11, 40))
put("q2f.ii", "frac", x1[1] * P[1][2] * P[2][2], F(3, 80))                    # X0 not given: start from P{X1=1}
put("q2f.iii", "frac", s0[0] * P[0][1] / x1[1], F(2, 3))                      # Bayes

# ================= Q3: words -> TPM -> steady state =================
# near: cities A, B, C. After A: B or C equally. After B: C three times as likely as A. After C: always A.
P = chain([[0, F(1, 2), F(1, 2)], [F(1, 4), 0, F(3, 4)], [1, 0, 0]])
pi = stationary(P)
put("q3n.pi", "vec", pi, [F(8, 19), F(4, 19), F(7, 19)])

# far: taxi zones N, E, W, staying is allowed.
P = chain([[F(1, 2), F(1, 4), F(1, 4)], [F(2, 3), 0, F(1, 3)], [F(1, 4), F(1, 4), F(1, 2)]])
pi = stationary(P)
put("q3f.pi", "vec", pi, [F(4, 9), F(1, 5), F(16, 45)])
put("q3f.days", "frac", 360 * pi[0], F(160))
put("q3f.return", "frac", 1 / pi[1], F(5))

# ================= Q4: classify =================
# near: players P, Q, R, S. P->Q always, Q->R always, R->S or P equally, S->P always.
P = chain([[0, 1, 0, 0], [0, 0, 1, 0], [F(1, 2), 0, 0, F(1, 2)], [1, 0, 0, 0]])
pi = stationary(P)
put("q4n.irreducible", "yn", irreducible(P), True)
put("q4n.period", "int", period(P, 0), 1)
assert [period(P, s) for s in range(4)] == [1, 1, 1, 1]                       # loops of length 3 and 4 through P
put("q4n.pi", "vec", pi, [F(2, 7), F(2, 7), F(2, 7), F(1, 7)])
put("q4n.return", "frac", 1 / pi[0], F(7, 2))

# far: states 1..4, reducible, closed class {3,4} of period 2.
P = chain([[F(1, 2), F(1, 2), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
put("q4f.irreducible", "yn", irreducible(P), False)
put("q4f.transient", "set", {str(i + 1) for i in transient_states(P)}, {"1", "2"})
put("q4f.period3", "int", period(P, 2), 2)
put("q4f.pi", "vec", stationary(P), [F(0), F(0), F(1, 2), F(1, 2)])
put("q4f.stay", "frac", mat_pow(P, 3)[0][0], F(1, 8))

# ================= Q5: two states =================
P = chain([[F(2, 5), F(3, 5)], [F(1, 5), F(4, 5)]])
put("q5n.pi", "vec", stationary(P), [F(1, 4), F(3, 4)])
put("q5n.periodic", "yn", period(P, 0) != 1, False)

P = chain([[0, 1], [F(1, 3), F(2, 3)]])
pi = stationary(P)
put("q5f.pi", "vec", pi, [F(1, 4), F(3, 4)])
put("q5f.periodic", "yn", period(P, 0) != 1, False)                           # trap: p11 = 0 but loops 2 and 3
put("q5f.three", "frac", mat_pow(P, 3)[0][0], F(2, 9))
put("q5f.return", "frac", 1 / pi[0], F(4))

# ================= Q6: steady state + justify =================
P = chain([[0, F(1, 2), F(1, 2)], [F(1, 3), 0, F(2, 3)], [F(3, 4), F(1, 4), 0]])
pi = stationary(P)
put("q6n.pi", "vec", pi, [F(4, 11), F(3, 11), F(4, 11)])
put("q6n.irreducible", "yn", irreducible(P), True)
put("q6n.aperiodic", "yn", period(P, 0) == 1, True)
put("q6n.return", "frac", 1 / pi[0], F(11, 4))

P = chain([[0, 1, 0], [F(1, 2), 0, F(1, 2)], [0, 1, 0]])
pi = stationary(P)
put("q6f.pi", "vec", pi, [F(1, 4), F(1, 2), F(1, 4)])
put("q6f.irreducible", "yn", irreducible(P), True)
put("q6f.aperiodic", "yn", period(P, 0) == 1, False)
put("q6f.period", "int", period(P, 0), 2)
put("q6f.nonnull", "yn", irreducible(P) and all(x > 0 for x in pi), True)     # finite + irreducible
put("q6f.limit", "yn", converges(P), False)                                   # P^n flips for ever
assert converges(chain([[F(2, 5), F(3, 5)], [F(1, 5), F(4, 5)]]))             # sanity: an aperiodic chain settles

# Justification lines are marked by hand: 1 bonus point each if the reason is named.
RUBRIC = {
    "q4n.why": "aperiodic because P returns to itself in 3 throws (P-Q-R-P) and in 4 (P-Q-R-S-P); gcd(3,4)=1",
    "q4f.why": "1 and 2 are transient: once the chain enters {3,4} it never comes back",
    "q5f.why": "not periodic although p11=0: returns to 1 in 2 steps and in 3 steps (2 has a self-loop)",
    "q6n.why": "every state reaches every other; returns in 2 and 3 steps; finite+irreducible => non-null persistent",
    "q6f.why": "returns only in an even number of steps (period 2), so pi exists but P^n does not converge",
}


def show(entry):
    v, t = entry["value"], entry["type"]
    if t == "vec":
        return ", ".join(str(x) for x in v)
    if t == "yn":
        return "yes" if v else "no"
    if t == "set":
        return ", ".join(sorted(v))
    return str(v)


if __name__ == "__main__":
    if "--answers" in sys.argv:            # machine-readable: the same format score.py reads
        for aid, e in KEY.items():
            print(f"{aid} = {show(e)}")
    else:
        print(f"tut15 answer key: {len(KEY)} auto-scored answers, all asserted\n")
        for aid, e in KEY.items():
            print(f"{aid:<18}{e['transfer']:<6}{e['type']:<6}{show(e)}")
        print("\nhand-marked reasons (bonus):")
        for rid, text in RUBRIC.items():
            print(f"{rid:<10}{text}")
