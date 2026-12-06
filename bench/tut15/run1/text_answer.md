# Tutorial Sheet 15 (Markov Chains): Solutions

Basic facts used throughout:
- P(i,j) = probability of going from state i to state j in one step. Each row sums to 1.
- n-step probabilities come from the matrix power P^n (Chapman-Kolmogorov).
- Stationary distribution: solve pi P = pi with sum of pi = 1.

---

## Question 1

P =
| | 1 | 2 | 3 |
|---|---|---|---|
| 1 | 0.2 | 0.3 | 0.5 |
| 2 | 0.4 | 0.4 | 0.2 |
| 3 | 0.4 | 0.6 | 0 |

**(a)** One step from 1 to 3 is just the entry p13 = **0.5**.

**(b)** Two steps from 1 to 2: sum over the intermediate state k of p1k * pk2.

p12^(2) = p11 p12 + p12 p22 + p13 p32
= (0.2)(0.3) + (0.3)(0.4) + (0.5)(0.6)
= 0.06 + 0.12 + 0.30 = **0.48**

---

## Question 2

P =
[0.75 0.25 0 ]
[0.25 0.5 0.25]
[0 0.75 0.25]

with P(X0 = i) = 1/3 for i = 0, 1, 2.

**(i) P(X2 = 2).** First find the distribution of X1, which is (initial row vector) times P:

- P(X1=0) = (1/3)(0.75 + 0.25 + 0) = 1/3
- P(X1=1) = (1/3)(0.25 + 0.5 + 0.75) = 1/2
- P(X1=2) = (1/3)(0 + 0.25 + 0.25) = 1/6

Then P(X2 = 2) = P(X1=1)p12 + P(X1=2)p22 = (1/2)(0.25) + (1/6)(0.25) = 0.125 + 0.04167 = **0.1667**

**(ii) P(X0=2, X1=1, X2=2, X3=1).** Use the Markov property: start probability times the product of the one-step transitions.

= P(X0=2) * p21 * p12 * p21
= (1/3)(0.75)(0.25)(0.75)
= **0.046875 ≈ 0.0469**

---

## Question 3

States A, B, C.
- From A he always goes to B: P(A,B) = 1.
- From B he cannot stay in B, so he goes to A or C, and A is twice as likely as C: P(B,A) = 2/3, P(B,C) = 1/3.
- From C similarly: P(C,A) = 2/3, P(C,B) = 1/3.

P =
[0 1 0 ]
[2/3 0 1/3]
[2/3 1/3 0 ]

Stationary equations (pi = pi P):
- pi_A = (2/3) pi_B + (2/3) pi_C
- pi_B = pi_A + (1/3) pi_C
- pi_C = (1/3) pi_B

From the first, pi_A = (2/3)(1 - pi_A), so (5/3) pi_A = 2/3 and pi_A = 2/5 = 0.4.
From the third, pi_C = pi_B / 3. Since pi_B + pi_C = 0.6, we get (4/3) pi_B = 0.6, so pi_B = 0.45 and pi_C = 0.15.

**Answer: A = 40%, B = 45%, C = 15%.**

Note: the answer printed on the sheet, [40% 40% 15%], adds up to only 95%, so it is a typo. The probabilities must sum to 100%, and the correct value for B is 45%. (Check: the B equation gives 0.4 + 0.05 = 0.45.)

---

## Question 4

**Is it Markovian?** Yes. Who throws next depends only on who currently holds the ball, not on the earlier history. So the person holding the ball is the state of a Markov chain.

**TPM.** States P, Q, R.
- P always throws to Q: P(P,Q) = 1.
- Q always throws to R: P(Q,R) = 1.
- R throws to Q twice as often as to P: P(R,Q) = 2/3, P(R,P) = 1/3.

P =
| | P | Q | R |
|---|---|---|---|
| P | 0 | 1 | 0 |
| Q | 0 | 0 | 1 |
| R | 1/3 | 2/3 | 0 |

**Classification.**
- Irreducible: P → Q → R → P, so every state can reach every other state. There is one communicating class.
- Periodic or not: the cycle P→Q→R→P has length 3, and the cycle Q→R→Q has length 2. The gcd of 3 and 2 is 1, so the chain is aperiodic.
- Recurrent: the chain is finite and irreducible, so all states are positive recurrent (non-null persistent).
- Stationary distribution (as a check): pi_P = pi_R/3, pi_Q = pi_P + (2/3)pi_R, pi_R = pi_Q. This gives pi = (1/7, 3/7, 3/7), which is strictly positive.

An irreducible, aperiodic, positive recurrent state is ergodic, so **all states are ergodic**.

---

## Question 5

P =
[3/4 1/4]
[1/2 1/2]

Let pi = (pi1, pi2). From pi = pi P:

pi1 = (3/4) pi1 + (1/2) pi2, so (1/4) pi1 = (1/2) pi2, giving pi1 = 2 pi2.

With pi1 + pi2 = 1: 3 pi2 = 1, so

**pi = (2/3, 1/3).**

Check the second equation: pi2 = (1/4)(2/3) + (1/2)(1/3) = 1/6 + 1/6 = 1/3. ✓

**Periodicity.** The diagonal entry p11 = 3/4 > 0, so state 1 can return to itself in one step and has period 1. The chain is irreducible, so every state has the same period. **The chain is aperiodic** (period 1).

---

## Question 6

P =
[0 2/3 1/3]
[1/2 0 1/2]
[1/2 1/2 0 ]

**Steady state.** Solve pi = pi P:

- pi1 = (1/2) pi2 + (1/2) pi3
- pi2 = (2/3) pi1 + (1/2) pi3
- pi3 = (1/3) pi1 + (1/2) pi2

From the first equation, pi2 + pi3 = 1 - pi1, so pi1 = (1/2)(1 - pi1), and **pi1 = 1/3**.

Put this in the second equation, with pi3 = 2/3 - pi2:
pi2 = 2/9 + (1/2)(2/3 - pi2) = 2/9 + 1/3 - pi2/2
(3/2) pi2 = 5/9, so pi2 = 10/27.

Then pi3 = 2/3 - 10/27 = 8/27.

**pi = (9/27, 10/27, 8/27) = (1/3, 10/27, 8/27).**

Check the third equation: (1/3)(1/3) + (1/2)(10/27) = 3/27 + 5/27 = 8/27 ✓

**Irreducible?** Yes. 1→2, 2→3 and 3→1 are all possible (and 1→3, 2→1, 3→2 too), so every state is reachable from every other.

**Aperiodic?** Yes. State 1 returns to itself via 1→2→1 (length 2) and via 1→2→3→1 (length 3). The gcd of 2 and 3 is 1, so state 1 has period 1. Since the chain is irreducible, all states share this period.

**Non-null persistent?** Yes. A finite, irreducible chain is always positive recurrent. This is also confirmed by the existence of a strictly positive stationary distribution, where the mean return time to state i is 1/pi_i (3, 2.7, 3.375 steps for states 1, 2, 3).

So the chain is irreducible, aperiodic and non-null persistent (ergodic), and the steady state is the unique limiting distribution.
