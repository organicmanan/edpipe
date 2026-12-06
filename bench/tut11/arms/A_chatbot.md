You can do this in an hour. Every question on this sheet uses the same three tools, so learn those first (about 5 minutes) and the rest is mostly algebra.

## The 3 things you need

A **random process** X(t) is a random variable that also depends on time t. For every fixed t, X(t) is just an ordinary random variable.

**1. Mean:** μ(t) = E[X(t)]

**2. Autocorrelation:** R(t₁, t₂) = E[X(t₁) X(t₂)]

**3. The tests:**
- **WSS (wide-sense stationary)** needs both:
  - the mean is a **constant** (no t in it), and
  - R(t₁, t₂) depends **only on t₁ − t₂** (written τ), and not on t₁ and t₂ separately.
- **Stationary (SSS)** is stronger. So **if the mean depends on t, the process is not stationary, and you can stop there.** That's the quick kill used in Q2 and Q3.

Trig identities you'll need:
- cos a cos b + sin a sin b = cos(a − b)
- sin a cos b − cos a sin b = sin(a − b)
- cos a cos b = ½[cos(a − b) + cos(a + b)]
- sin²x = ½(1 − cos 2x)

One averaging fact: if θ is uniform over a full period (length 2π), then **E[cos(anything + θ)] = 0**. The cosine averages out over a whole cycle. The same holds for cos(… + 2θ) or cos(… + 4θ) when θ is uniform on (−π, π), because those also cover whole cycles.

---

## Q2: Two dice, prime sum

**Step 1: P(prime sum).** The prime sums are 2, 3, 5, 7, 11.
| Sum | 2 | 3 | 5 | 7 | 11 |
|---|---|---|---|---|---|
| Ways | 1 | 2 | 4 | 6 | 2 |

Total = 15 out of 36, so P(prime) = 15/36 = **5/12** and P(not prime) = **7/12**.

**Step 2: Mean.** X(t) takes one of two values, so:

E[X(t)] = (5/12)·sin(πt) + (7/12)·(2t + 1)

**Step 3: Verdict.** The mean changes with t, so the process is **not stationary**. ✅

---

## Q3: X(t) = A cos λt + B sin λt

- E[A] = ½(1) + ½(3) = **2**
- E[B] = ¼(−1) + ¾(1) = **½**

E[X(t)] = E[A] cos λt + E[B] sin λt = **2 cos λt + ½ sin λt**

This depends on t, so the process is **not stationary**. ✅

(Exam tip: show the mean, then write one line saying "the mean is a function of t, hence not stationary.")

---

## Q4 (i): X(t) = cos(λt + Y), Y uniform on (0, 2π)

**Mean:** Y is uniform over a full period, so E[cos(λt + Y)] = **0**, a constant. ✔

**Autocorrelation:**
R(t₁, t₂) = E[cos(λt₁ + Y) cos(λt₂ + Y)]
= ½ E[cos λ(t₁ − t₂) + cos(λ(t₁ + t₂) + 2Y)]
= ½ cos λ(t₁ − t₂) + 0

The second term averages to 0 because 2Y covers whole cycles. That leaves

**R = ½ cos λτ**, which depends only on τ = t₁ − t₂. ✔

Both conditions hold, so the process is **WSS**. ✅

## Q4 (ii): Y(t) = X sin λt, X uniform on (−1, 1)

**Mean:** E[X] = 0, so E[Y(t)] = 0, a constant. ✔ (This part passes.)

**Autocorrelation:** E[X²] = ∫₋₁¹ x²·(½) dx = **1/3**

R(t₁, t₂) = E[X²] sin λt₁ sin λt₂ = **(1/3) sin λt₁ sin λt₂**

This can't be written using only t₁ − t₂. For example, at t₁ = t₂ = t it gives (1/3) sin²λt, which changes with t. So the process is **not WSS**. ✅

Here the mean test passes and the autocorrelation test fails. Examiners like this case, so always check both conditions.

---

## Q5: Jointly WSS

A and B each take −4 or 4 with equal probability:
- E[A] = E[B] = 0
- E[A²] = E[B²] = 16
- Uncorrelated means E[AB] = E[A]E[B] = **0**

Write c₁ = cos λt₁, s₁ = sin λt₁, and the same for t₂.

**R_XX:**
E[(A c₁ + B s₁)(A c₂ + B s₂)] = 16 c₁c₂ + 16 s₁s₂ + 0 = **16 cos λ(t₁ − t₂)** ✅

**R_YY:**
E[(B c₁ − A s₁)(B c₂ − A s₂)] = 16 c₁c₂ + 16 s₁s₂ = **16 cos λ(t₁ − t₂)** ✅

**Cross-correlation R_XY:**
E[(A c₁ + B s₁)(B c₂ − A s₂)] = −16 c₁s₂ + 16 s₁c₂ = **16 sin λ(t₁ − t₂)**

**Verdict:**
- Both means are 0 (constant).
- R_XX and R_YY depend only on τ, so each process is WSS.
- R_XY also depends only on τ.

So X and Y are **jointly WSS**.

Pattern to remember: every term with AB vanishes, and the remaining terms combine into cos(t₁ − t₂) or sin(t₁ − t₂).

---

## Q6: Y(t) = X²(t), where X(t) = A sin(ωt + θ), θ uniform on (−π, π)

**Step 1: Square and simplify** using sin²x = ½(1 − cos 2x):

Y(t) = A² sin²(ωt + θ) = (A²/2)[1 − cos(2ωt + 2θ)]

**Step 2: Multiply Y(t₁) by Y(t₂).** Write C₁ = cos(2ωt₁ + 2θ) and C₂ = cos(2ωt₂ + 2θ):

R_YY = (A⁴/4) E[(1 − C₁)(1 − C₂)] = (A⁴/4)[1 − E[C₁] − E[C₂] + E[C₁C₂]]

**Step 3: Average each term.**
- E[C₁] = E[C₂] = 0 (whole cycles)
- E[C₁C₂] = ½ E[cos 2ω(t₁ − t₂) + cos(2ω(t₁ + t₂) + 4θ)] = ½ cos 2ω(t₁ − t₂)

**Step 4: Put it together.**

R = (A⁴/4)[1 + ½ cos 2ω(t₁ − t₂)]

**R(t₁, t₂) = (A⁴/8){2 + cos 2ω(t₁ − t₂)}** ✅

---

## Q7: Given E[X(t)] = 2 and R(τ) = 4 + e^(−|τ|/10)

**Variance:** Set τ = 0 to get E[X²] = R(0) = 4 + 1 = 5.

Var X(t) = E[X²] − (E[X])² = 5 − 4 = **1**

This is the same for X(1), X(2) and X(3), because a WSS process has the same variance at every time. ✅

**Second moment of the sum:** Expand the square:

E[(X₁ + X₂ + X₃)²] = E[X₁²] + E[X₂²] + E[X₃²] + 2(E[X₁X₂] + E[X₂X₃] + E[X₁X₃])

Each E[XᵢXⱼ] is just R(|i − j|):
- E[Xᵢ²] = R(0) = 5, three times, giving 15
- E[X₁X₂] = E[X₂X₃] = R(1) = 4 + e^(−1/10)
- E[X₁X₃] = R(2) = 4 + e^(−1/5)

Total = 15 + 2[(4 + e^(−1/10)) + (4 + e^(−1/10)) + (4 + e^(−1/5))]
= 15 + 24 + 4e^(−1/10) + 2e^(−1/5)

**= 39 + 4e^(−1/10) + 2e^(−1/5)** ✅

---

## How to spend your hour

1. **10 min:** Learn the WSS test and the trig identities above.
2. **20 min:** Redo Q4 and Q5 on paper without looking. These are the core exam pattern.
3. **15 min:** Redo Q6 (the squaring trick) and Q7. In Q7 the key move is "E[XᵢXⱼ] = R(gap)".
4. **10 min:** Q2 and Q3 are quick wins: compute the mean, see a t, and conclude "not stationary".

Good luck tomorrow. If any step doesn't click, ask about that one line.
