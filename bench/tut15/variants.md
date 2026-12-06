# Markov chains sheet (tut15): unseen variants

Closed book. No answers are in this file. 12 questions, two per question of the sheet: **n** = near
transfer (same shape, new numbers), **f** = far transfer (same skill, new structure). Note your
start and stop time. Write each answer next to its id in an answer file
(`python bench/score.py bench/tut15 --template` prints a blank one).

Answer formats: a number as an exact fraction (`3/10`) or a decimal with 3+ places; a distribution
as fractions in the state order given (`1/4, 3/4`); `yes` / `no`; a set of states as `1, 2`.
Lines marked *why* are one-sentence reasons, marked by hand.

## Q1. One step, n steps

**q1n.** States 1, 2, 3. Rows of the TPM: `0.1 0.6 0.3 / 0.5 0.2 0.3 / 0.3 0.3 0.4`.
- `q1n.a` Chance of going from 2 to 1 in one step.
- `q1n.b` Chance of going from 3 to 1 in exactly two steps.

**q1f.** States 1, 2, 3, 4. Rows of the TPM: `0 1/2 1/2 0 / 1/4 0 1/4 1/2 / 0 1/3 1/3 1/3 / 1/2 0 0 1/2`.
- `q1f.a` Chance of going from 2 to 4 in exactly two steps.
- `q1f.b` Chance of being back in 1 after exactly three steps, starting in 1.
- `q1f.c` Starting in 1, chance that the chain is in 3 for the first time at step 2.

## Q2. A random start, then one exact path

**q2n.** States 0, 1, 2. Rows of P: `1/2 1/2 0 / 1/3 1/3 1/3 / 0 1/4 3/4`.
Start: P{X0=0} = 1/2, P{X0=1} = 1/4, P{X0=2} = 1/4.
- `q2n.i` P{X2 = 0}
- `q2n.ii` P{X0 = 1, X1 = 0, X2 = 0, X3 = 1}

**q2f.** States 0, 1, 2. Rows of P: `0 1/2 1/2 / 1/2 0 1/2 / 1/4 1/4 1/2`.
Start: P{X0=0} = 1/5, P{X0=1} = 3/5, P{X0=2} = 1/5.
- `q2f.i` P{X3 = 0}
- `q2f.ii` P{X1 = 1, X2 = 2, X3 = 2}  (nothing is said about X0)
- `q2f.iii` P{X0 = 0 | X1 = 1}

## Q3. Words to TPM to steady state

**q3n.** A courier works in city A, B or C and never stays in the same city two days running.
After A she is equally likely to go to B or C. After B, C is three times as likely as A.
After C she always goes to A.
- `q3n.pi` Long-run fraction of days in A, B, C.

**q3f.** A taxi waits in zone N, E or W, one fare per hour, and may stay in its zone.
From N: stays with chance 1/2, otherwise E or W equally likely. From E: never stays, and N is twice
as likely as W. From W: stays with chance 1/2, otherwise N or E equally likely.
- `q3f.pi` Steady-state distribution over N, E, W.
- `q3f.days` Out of 360 hours in the long run, the expected number spent in N.
- `q3f.return` Mean number of hours between two visits to E.

## Q4. Classify the states

**q4n.** Four players pass a ball. P always throws to Q. Q always throws to R. R throws to S or to P
with equal chance. S always throws to P.
- `q4n.irreducible` Is the chain irreducible?
- `q4n.period` Period of state P.   *why* (`q4n.why`)
- `q4n.pi` Steady-state distribution over P, Q, R, S.
- `q4n.return` Mean number of throws for the ball to come back to P.

**q4f.** States 1, 2, 3, 4. Rows of P: `1/2 1/2 0 0 / 0 0 1 0 / 0 0 0 1 / 0 0 1 0`.
- `q4f.irreducible` Is the chain irreducible?
- `q4f.transient` Which states are transient?   *why* (`q4f.why`)
- `q4f.period3` Period of state 3.
- `q4f.pi` The stationary distribution over 1, 2, 3, 4 (solve pi P = pi).
- `q4f.stay` Starting in 1, chance of still being in 1 after three steps.

## Q5. Two states

**q5n.** States 1, 2. `P = [2/5 3/5; 1/5 4/5]`.
- `q5n.pi` Stationary distribution.
- `q5n.periodic` Is the chain periodic?

**q5f.** States 1, 2. `P = [0 1; 1/3 2/3]`.
- `q5f.pi` Stationary distribution.
- `q5f.periodic` Is the chain periodic?   *why* (`q5f.why`)
- `q5f.three` P{X3 = 1 | X0 = 1}
- `q5f.return` Mean number of steps to come back to state 1.

## Q6. Steady state, then justify

**q6n.** States 1, 2, 3. `P = [0 1/2 1/2; 1/3 0 2/3; 3/4 1/4 0]`.
- `q6n.pi` Steady-state distribution.
- `q6n.irreducible` Irreducible?
- `q6n.aperiodic` Aperiodic?   *why, and why non-null persistent* (`q6n.why`)
- `q6n.return` Mean recurrence time of state 1.

**q6f.** States 1, 2, 3. `P = [0 1 0; 1/2 0 1/2; 0 1 0]`.
- `q6f.pi` The distribution that solves pi P = pi.
- `q6f.irreducible` Irreducible?
- `q6f.aperiodic` Aperiodic?
- `q6f.period` Period of state 1.
- `q6f.nonnull` Are the states non-null persistent?
- `q6f.limit` Does P^n converge to a limit as n grows?   *why* (`q6f.why`)
