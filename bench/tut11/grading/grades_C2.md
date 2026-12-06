# Doubt replay grades: X.py against tut11 doubts

Narration (`self.voice`, `read=`) and `# SHOW:` only. Docstring ignored.

| id | score | quote (max 12 words) / reason |
|---|---|---|
| D01 | 2 | S01: "Strict-sense, S S S: every chance and every average stays the same" (WSS in the next line) |
| D02 | 2 | S01: "a bundle of possible curves, one of them picked by chance" |
| D03 | 2 | S03: "Autocorrelation R: the mean of X at t1 times X at t2." |
| D04 | 2 | S03: "Cos integrates to sine. Over a full turn, sine ends where it started" (rule, set-up, antiderivative, limits all shown) |
| D05 | 1 | S03: "the integral of cos of lambda t plus y, over y. t stays fixed." Variable is named; why there is no 1/lambda is never said. |
| D06 | 1 | S03: "Mean 0, no t. Dot two passes; go on." Never says that Y vanishing is not the criterion (t is); "constant mean is only half the test" arrives only in S04. |
| D07 | 2 | S01: "if the mean changes with t, stop: not stationary, in either sense." (four dots stated before any use) |
| D08 | 2 | S02: "Mean of A: half of 1 plus half of 3" (and B with 1/4, 3/4) |
| D09 | 2 | S02: "Dot two: it has t. Stop: not stationary." Mean squares are never computed in Q3; cross term shown as the middle cells in S05. |
| D10 | 2 | S05: "I need three averages: A squared, B squared, and A B." Nothing is computed ahead of need. |
| D11 | 2 | S03: "To average anything in Y, integrate it times the density" |
| D12 | 2 | S03: "So the mean is 1 over 2 pi times the integral" |
| D13 | 2 | S01: "Stand at that one time, and average across the bundle." plus S03 "t stays fixed" |
| D14 | 2 | S01: "The mean. Does it change with t? The link between two times." |
| D15 | 2 | S03: "R of t1 and t2 is 1 over 2 cos of lambda times t1 minus t2" |
| D16 | 2 | S03: "Constant mean, R on the gap only: W S S." |
| D17 | 2 | S04: "The t1 plus t2 part has no random letter to average away." |
| D18 | 2 | S03: "Recall W S S: a constant mean, and a link ... only on the gap." |
| D19 | 2 | S05: "All three depend only on the gap: jointly W S S." |
| D20 | 2 | S05: "mean of A is half of minus 4 plus half of 4, so 0." |
| D21 | 2 | S05: "both processes have mean 0. Dot two passes." |
| D22 | 2 | S03: "Splitting needs values that tell nothing about each other. Both share Y." plus the A-squared wrong move in S05 |
| D23 | 1 | S05: "So the mean of A B is 0 times 0." The zero is shown to come from the zero means, but it is never said that uncorrelated alone does not give 0 (e.g. Q3's A, B would give 2 x 1/2). |
| D24 | 2 | S05: "each is W S S, and the cross-correlation ... is gap-only." |
| D25 | 2 | S06: "R of Y is the mean of Y at t1 times Y at t2." R of X is never computed, so the confusion cannot arise. |
| D26 | 2 | S03: "only t1 minus t2, the gap, called tau." (re-said at the top of S07) |
| D27 | 0 | Only the second moment is defined; first/third moment variant never mentioned. |
| D28 | 2 | S07: "Each cell's mean is R at the gap between its two times." |
| D29 | 2 | S07: "a squared sum is a grid of R at the gaps." |
| D30 | 2 | S02: "pull the fixed cos and sine out, and average only A and B." (every section labels fixed vs random letters) |
| D31 | 1 | S07: "the two trig rewrites" - late, not named aloud; the card omits cos(a-b), sin(a-b) (Q5) and cos^2 (Q4). |

**Total: 56 / 62**

**Zeros: 1** (D27). Ones: D05, D06, D23, D31.

## Three most damaging gaps

1. **D27 (other moments).** Q7 defines only "second moment about the origin". A first-moment variant (E[X1+X2+X3] = 6, just add the means) or the fact that a third moment cannot be got from the mean and R alone is never said. One line would close it.
2. **D23 (uncorrelated is not "E[AB] = 0").** Q5 has zero means, so E[AB] = 0 x 0 hides the difference. A beginner leaves believing "uncorrelated, so the cross cells vanish" always. The Q5 key line reinforces it: "uncorrelated kills the middle cells". No twist with a non-zero mean.
3. **D05 / D06 (roles of y, t, lambda in the mean integral).** "Over y, t stays fixed" names the variable but does not say why no 1/lambda appears (y has coefficient 1; lambda t is a constant offset), and does not say that Y vanishing is automatic after averaging and that the test is whether t is left.

(D31 is the fourth: the toolkit card says "the two trig rewrites" while the sheet used five identities.)

## Mathematical errors stated as true

None found. All numbers checked: 15/36 prime sums, means 7/12 and 7/4; E[A] = 2, E[B] = 1/2; Q4(i) R = 1/2 cos lambda(t1-t2), twist mean -(2/pi) sin(lambda t); Q4(ii) E[X^2] = 1/3, R = 1/6 cos(-) - 1/6 cos(+); Q5 R_XX = R_YY = 16 cos, R_XY = 16 sin lambda(t1-t2), signs of all grid cells; Q6 A^4/8 (2 + cos 2w(t1-t2)), 3/8 at gap 0; Q7 Var 1, 39 + 4e^(-1/10) + 2e^(-1/5) ~ 44.26, twist 18 + 2e^(-1/5).

Imprecisions (not errors):
- S03 "Splitting needs values that tell nothing about each other": independence is sufficient, not necessary; the exact condition is uncorrelated, which S05 then uses.
- S01 "Both kinds demand a constant mean": true for SSS only when the mean exists.
