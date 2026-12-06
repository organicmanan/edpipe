# Tutorial 11 doubt replay: blind grades for X, Y, Z

Scale: 2 = answered before or at the moment the doubt arises, in beginner words. 1 = late, implicit, or still needs a follow-up question. 0 = not answered.
Only narration (`self.voice`, `read=`) and `# SHOW:` lines were credited for X.py and Z.py. Docstrings earned nothing.

Doubt | X | X quote | Y | Y quote | Z | Z quote
--- | --- | --- | --- | --- | --- | ---
D01 | 1 | "That means the process looks the same at every time" (never says strict-sense / SSS) | 1 | "Stationary (SSS) is stronger" (names it, never says what it means) | 1 | "same mean, same spread, same everything" (never says strict-sense / SSS)
D02 | 2 | "a bundle of possible curves, one picked by chance" | 2 | "a random variable that also depends on time t" | 2 | "outcome is a whole function of time is called a random process"
D03 | 2 | "multiply its value at t1 by its value at t2" | 2 | "Autocorrelation: R(t₁, t₂) = E[X(t₁) X(t₂)]" | 2 | "average of X at t1 times X at t2 is called autocorrelation"
D04 | 2 | "sine of lambda t plus 2 pi, minus sine of lambda t" | 0 | (one line: "full period, so E = 0"; no steps) | 1 | "All four points turn together ... still balance" (picture steps, no integral)
D05 | 2 | "Lambda and t are fixed numbers. So every average is over Y." | 1 | "if θ is uniform over a full period" (implicit, no integral) | 1 | "The real Y uses every angle, evenly. Same balance." (implicit)
D06 | 2 | "A constant mean would prove nothing yet; then steps three and four." | 2 | "WSS ... needs both" | 2 | "It asks two things. One: the mean is constant."
D07 | 2 | "runs these four steps, each saying when to stop" | 2 | "if the mean depends on t ... you can stop there" | 2 | "show the mean is constant. Then multiply first ... only the gap"
D08 | 2 | "minus 1 over 4 plus 3 over 4, which is 1 over 2" | 2 | "E[B] = ¼(−1) + ¾(1) = ½" | 2 | "a quarter of minus 1, plus three quarters of 1"
D09 | 2 | "Four terms: A squared, B squared, and two with A times B" (computed only then) | 1 | "E[A²] = E[B²] = 16" (listed before the product that needs it) | 1 | "The other two hold A squared and B squared" (squares computed 6 beats earlier)
D10 | 2 | "Steps three and four get explained in question four." (nothing computed early) | 0 | (Q5 front-loads E[A²], E[AB] with no reason) | 0 | (Q5 front-loads squares and E[AB] with no reason)
D11 | 2 | "it is the average of cos y over one full turn" | 1 | "The cosine averages out over a whole cycle." (no integral) | 1 | "Their average is 0. Left and right balance." (no integral)
D12 | 2 | "Step one, the mean ... density 1 over 2 pi. Integrate" | 1 | "E[X²] = ∫₋₁¹ x²·(½) dx" (late, Q4ii, another quantity) | 1 | "average x squared against the flat density: integrate" (late, Q4ii)
D13 | 2 | "every average here is over the dice, never over t" | 1 | "For every fixed t, X(t) is just an ordinary random variable." | 1 | "at one fixed time, X is just an ordinary random variable"
D14 | 2 | "a mean with t proves not stationary" | 2 | "if the mean depends on t ... not stationary, and you can stop" | 2 | "If t is still in it, the process is not stationary."
D15 | 2 | "the autocorrelation is 1 over 2 cos lambda times t1 minus t2" | 2 | "R = ½ cos λτ" | 2 | "R of t1, t2 is one half, times cos of lambda times"
D16 | 2 | "R depends only on tau, with no t1 plus t2 anywhere" | 2 | "depends only on τ = t₁ − t₂. ✔ Both conditions hold" | 2 | "Only the gap. Test two passed."
D17 | 2 | "If both kinds appear, the answer is not WSS." | 1 | "not on t₁ and t₂ separately" (mixed case never shown) | 1 | "R depends on the times themselves" (mixed case never shown)
D18 | 2 | "link between two times depends only on the gap between them" | 2 | "depends only on t₁ − t₂ ... not on t₁ and t₂ separately" | 2 | "multiply the values, and average. That must depend only on the gap"
D19 | 2 | "Jointly WSS means three things. X is WSS, Y is WSS, and" | 1 | "R_XY also depends only on τ." (only in the final verdict) | 1 | "Jointly WSS needs one thing more" (said after R_XX, R_YY are done)
D20 | 2 | "A is minus 4 or 4 equally, so its average is 0" | 2 | "E[A] = E[B] = 0" | 2 | "Each is symmetric about 0, so the mean ... both 0"
D21 | 2 | "Both means are 0. No t: pass." | 1 | "Both means are 0 (constant)." (only in the verdict) | 1 | "Only the gap, and the mean is constant. X is WSS." (purpose said late)
D22 | 2 | "This works only because the sheet says uncorrelated." | 1 | "Uncorrelated means E[AB] = E[A]E[B]" (condition not stressed) | 2 | "Means multiply only when the two values are unrelated."
D23 | 2 | "That is 0 times 0, so both A B terms vanish." | 2 | "E[AB] = E[A]E[B] = 0" (under E[A] = E[B] = 0) | 2 | "equals mean of A times mean of B. Here, 0 times 0."
D24 | 2 | "Jointly WSS means three things." | 1 | "R_XY also depends only on τ." (requirement implied by verdict) | 2 | "Jointly WSS needs one thing more"
D25 | 2 | "We want R of Y. ... Squaring R is wrong." | 2 | "Multiply Y(t₁) by Y(t₂)" (works on Y directly) | 2 | "The shortcut fails. Square first, then average."
D26 | 2 | "Tau is the gap between two times, a fixed number." | 2 | "depends only on t₁ − t₂ (written τ)" | 2 | "Call the gap tau." / "Tau is the gap."
D27 | 1 | "Its mean is 4, so subtract 4 squared." (first moment implicit; third never) | 0 | (second moment not even defined) | 1 | "The mean of S is 2 plus 2 plus 2, so 6." (implicit; third never)
D28 | 2 | "each cell averages to R at that cell's gap" | 2 | "Each E[XᵢXⱼ] is just R(|i − j|)" | 2 | "its average is R at the gap between them"
D29 | 1 | "a square of a sum is every term times every term" (never named as the key idea) | 2 | "In Q7 the key move is 'E[XᵢXⱼ] = R(gap)'" | 2 | "A squared sum is a grid of R at the gaps."
D30 | 2 | "it comes straight out. Only A and B stay inside." | 0 | (constants pulled out of E with no reason anywhere) | 2 | "fixed numbers come outside a mean"
D31 | 1 | "cos a cos b is half of cos of a minus b" (given one at a time, never listed) | 2 | "Trig identities you'll need:" (list up front) | 1 | "the high school identity for cos of a minus b" (one at a time)

## Totals

Material | Total / 62 | Zeros | Ones | Twos
--- | --- | --- | --- | ---
X | 58 | 0 | 4 | 27
Y | 43 | 4 | 11 | 16
Z | 48 | 1 | 12 | 18

X zeros: none. X ones: D01, D27, D29, D31.
Y zeros: D04, D10, D27, D30.
Z zeros: D10.

## Three most damaging gaps per material

### X
1. D01: "strict-sense" / SSS is never said. The sheet's own title uses SSS, and the viewer is never told that Q2's "stationary" is that term.
2. D31: the identities appear one by one in a corner. There is no spoken or shown list of "these are the five this sheet needs".
3. D29 and D27: Q7 ends on the variant with no one-line statement of the key idea, and "first or third moment instead" is never addressed (the first moment appears only inside the variance variant; nothing says a third moment cannot be found from the mean and R).

### Y
1. D04, D05, D11, D12, D13: the Q4(i) mean is one line, "full period, so 0". There is no integral, no density, no statement of which letter is averaged, so the whole cluster of mean-integral doubts stays open.
2. D30: constants leave E[...] in every question with no rule stated. Nothing ever says which letters are random and which are fixed.
3. D09, D10, D19, D21, D24: Q5 computes E[A²], E[AB] before any product needs them and says what "jointly WSS" requires only in the final verdict. Purpose always arrives after the working.

### Z
1. D04, D05, D11, D12: the Q4(i) mean is done only by the circle picture. The integral with density 1/(2π) is never written, so a learner cannot reproduce the exam step or see which variable is integrated.
2. D09, D10: Q5 computes E[A²], E[B²], E[AB] at the start, before the product that needs them, with no reason given.
3. D17 and D31: Q4(ii) stops at (1/3) sin sin, so the "t1 − t2 term plus t1 + t2 term" case never appears, and the identities are never collected.

## Correctness

No material states a mathematical error as true. Every final answer matches the sheet, and every spot-check value was recomputed (X: 7/12, 19/12, −(2/π) sin λt, 1/6[cos − cos], 12.5/3.5 split for B = ±3, 2 + 2e^(−1/10); Z: 19/12, sin⁴ average 3/8, 44.26 − 36).

Imprecise statements, not errors:
- X, Q4(i): "Splitting the average of a product needs independent factors." Uncorrelated is enough; independent is sufficient, not necessary. X itself uses "uncorrelated" correctly in Q5.
- X, Q2 and Q3: "A constant mean would prove nothing yet; then steps three and four." Steps three and four establish WSS, not strict stationarity; the two are run together.
- Z, Q6: "A cosine still holding theta averages to 0." True here because 2θ and 4θ cover whole turns; false as a general rule (X's variant with Y on (0, π) shows the exception).
- Y, top: "E[cos(anything + θ)] = 0" needs "anything" to be free of θ; the Q4/Q6 uses are correct.

## Judgement calls

- D01: all three got 1. X and Z explain full stationarity and WSS well but never attach the name strict-sense; Y attaches the name and explains nothing.
- D19, D21 (Z): the answer is correct and in plain words but comes after the R_XX / R_YY working, not when "jointly WSS" is first read. Scored 1 as late.
- D10: X scored 2 because it computes each quantity only when a step needs it, so the doubt has no cause. Y and Z both front-load Q5.
- D25 (Y): scored 2 because Y never detours through R of X.
- D03, D18, D23 (Y): a definition written in symbols carries the same content as the same definition spoken, so Y scores the same as Z on these. D22 stays split: X and Z say "only" when uncorrelated, Y does not.
- D05: Y and Z both only imply that the average runs over the random angle and neither writes the integral, so both score 1. D04 stays split: Z gives a stepwise argument, Y gives one line.
