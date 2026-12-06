"""Solution script for the example lesson two_red_balls.py.

Sheet: A bag holds 3 red balls and 2 blue balls. Two balls are taken out, one after the other.
  Q1. The first ball is not put back. What is the probability that both balls are red?
  Q2. The first ball is put back. What is the probability that both balls are red?
  Q3. The first ball is not put back. What is the probability that both balls are blue?

Every number the lesson shows is computed here with exact fractions and checked a second way
(by listing every possible pair of balls). Run it directly to see the checks pass.
"""
from fractions import Fraction as F
from itertools import permutations, product


def tex(x):
    """A Fraction as LaTeX, e.g. \\frac{3}{10}."""
    return rf"\frac{{{x.numerator}}}{{{x.denominator}}}"


def chain(red, blue, wanted, put_back=False):
    """Chance of drawing the colours in `wanted` (e.g. "RR") in that order. Returns (factors, product)."""
    counts, factors = {"R": red, "B": blue}, []
    for colour in wanted:
        factors.append((counts[colour], counts["R"] + counts["B"]))
        if not put_back:
            counts[colour] -= 1
    total = F(1)
    for top, bottom in factors:
        total *= F(top, bottom)
    return factors, total


def by_listing(red, blue, wanted, put_back=False):
    """The same chance found by listing every equally likely ordered pair of balls."""
    balls = "R" * red + "B" * blue
    idx = range(len(balls))
    pairs = list(product(idx, repeat=2)) if put_back else list(permutations(idx, 2))
    good = sum(1 for a, b in pairs if balls[a] + balls[b] == wanted)
    return good, len(pairs)


# --- the question ---------------------------------------------------------
RED, BLUE = 3, 2
TOTAL = RED + BLUE
(f1, f2), ans = chain(RED, BLUE, "RR")            # f1 = (3, 5), f2 = (2, 4)
p_first, p_second = F(*f1), F(*f2)
unsimplified = (f1[0] * f2[0], f1[1] * f2[1])     # (6, 20), shown before simplifying
good_pairs, all_pairs = by_listing(RED, BLUE, "RR")
assert ans == F(3, 10)
assert F(good_pairs, all_pairs) == ans and (good_pairs, all_pairs) == unsimplified
assert 0 <= ans <= 1
divide_by = unsimplified[0] // ans.numerator      # 2: the number that simplifies 6/20 to 3/10
assert F(*unsimplified) == ans and unsimplified[1] // divide_by == ans.denominator

# --- second question: the first ball is put back -------------------
(v1a, v1b), v1 = chain(RED, BLUE, "RR", put_back=True)
assert v1 == F(9, 25) == F(*by_listing(RED, BLUE, "RR", put_back=True))

# --- third question: both blue, not put back -----------------------
(v2a, v2b), v2 = chain(RED, BLUE, "BB")
v2_unsimplified = (v2a[0] * v2b[0], v2a[1] * v2b[1])     # (2, 20), shown before simplifying
assert v2 == F(1, 10) == F(*by_listing(RED, BLUE, "BB")) == F(*v2_unsimplified)

# --- common mistakes (the lesson says the first one out loud in Q2) -------
wrong = p_first * p_first          # mistake 1: using the first chance twice
assert wrong == v1 and wrong != ans
added = p_first + p_second         # mistake 2: adding instead of multiplying
assert added > 1

if __name__ == "__main__":
    print("answer", ans, "| put back", v1, "| both blue", v2)
    print("all checks passed")
