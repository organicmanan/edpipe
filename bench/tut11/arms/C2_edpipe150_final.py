"""Tutorial Sheet 11: SSS and WSS processes (Probability and Random Processes, 15B11MA301). Cram.

Brief: mode cram, 720p, pace beginner, narration on, one video.
Baseline: mean of a discrete random variable and of a uniform distribution, basic integration
of sin and cos; nothing about random processes.
Goal: exam tomorrow; must solve questions like Q2 to Q7. Q1 and Q8 (definitions, proof) are out of scope.
Order: the sheet gives no marks, so the sheet's order Q2 to Q7. It is also the order of ideas:
the mean (Q2, Q3), then the link between two times (Q4 to Q6), then using a given R (Q7).

The method, shared by Q2 to Q5 (shown in S01, run by every question after):
  1 the mean at time t   2 changes with t? stop: not stationary   3 the link between two times
  4 only the gap? WSS. A part with t1 + t2 that no averaging removes: not WSS.
Dot labels stay in plain words until R and tau are taught (S03); then they gain their symbols in place.

Colours (whole video): teal = the random letter and every average taken over it; orange = the time
t (and t1, t2); gold = the mean curve and every mean; green = the boxed answer; grey cross = wrong move.
One curve bundle per question, drawn in white; emphasis is the sliding box (spot) or a dim, never colour.
Zones (every section): question band on top (dimmed while working); area().cols(0.42, 0.58):
picture left, working right; the dots in a strip under the question band, at the right.

Q2
Question (word for word from the sheet): In an experiment of two fair dice, the process {X(t)} is
  defined as X(t) = sin(pi t) if the experiment shows a prime sum, and X(t) = 2t + 1 otherwise. Find
  the mean of the process. Is the process stationary?
Answer (from the solution): E[X(t)] = (5/12) sin(pi t) + (7/12)(2t + 1) = (5 sin(pi t) + 14t + 7)/12;
  it depends on t, so not stationary (neither WSS nor SSS). Sheet: not stationary. Agrees.
New concepts: random process = a bundle of curves, one picked by chance (medium);
  mean of a process = average across the bundle at one fixed time (hard);
  stationary, SSS and WSS, and the four-dot test with its first stop (medium)
Budget: 20 + 10 (count prime sums, routine) + 60 + 120 + 60 = 270 s (window 90-270)
Picture: axes with the two possible curves, sin(pi t) and 2t + 1, left; the 6 by 6 dice grid of sums
  under them; a vertical slice line at one time t. Working right.
Colours: teal = the dice outcome and the chances 5/12, 7/12; orange = t; gold = the mean curve.
Wrong move: "two curves, so each has chance one half" - fails on the grid: 15 teal squares, 21 white.
Check: the gold mean curve at t = 0 sits at 7/12 and at t = 1 at 7/4: the slice moves, so does the mean.
-- cram --
Dots: the mean at time t | changes with t? stop | the link between two times | only the gap? WSS
Terms: random process (a bundle of possible curves, one picked by chance); mean of the process (at one
  fixed time, the average across the bundle); stationary (statistics do not drift with time); SSS,
  strict-sense (every statistic unchanged by a time shift); WSS, wide-sense (only the mean and the
  link between two times, which may depend only on the gap); prime (2, 3, 5, 7, 11 here).
Letters: t fixed (a time we choose); the dice sum random; X(t) random (the height of the picked curve).
Shortcuts: the mean at t is a chance-weighted sum of the heights, because exactly one curve is picked.
  A mean that changes with t rules out both WSS and SSS (both demand a constant mean).
Variants: X(t) = sin(pi t) only if the sum is 7: chance 6/36 = 1/6; mean (1/6) sin(pi t) +
  (5/6)(2t + 1): has t, not stationary.

Q3
Question: Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3
  with equal probabilities and random variable B taking values -1 and 1 with probabilities 1/4 and 3/4
  respectively. Test the process {X(t)} for stationarity.
Answer: E[X(t)] = 2 cos(lambda t) + (1/2) sin(lambda t): depends on t, not stationary. Sheet agrees.
New concepts: the mean of a sum of fixed waves times random letters: the waves come out, only A and
  B are averaged (light)
Budget: 20 + 10 (the bundle) + 10 (E[A]) + 10 (E[B]) + 30 + 10 (check) + 10 (key move, variants) = 100 s
  (window 30-120)
Picture: the bundle of four curves, one per (A, B) pair; the slice at t = 0.
Colours: teal = A, B and their means; orange = t; gold = the mean.
Wrong move: "B is -1 or 1, so its mean is 0" - fails: the chances 1/4 and 3/4 written under the two
  values, the +1 side three times as heavy.
Check: at t = 0 every curve starts at its A (1 or 3); the average start is 2, and the formula gives 2.
-- cram --
Dots: the same four; stops at dot 2.
Terms: none new (random process and mean re-said in one line).
Letters: lambda fixed (how fast the waves turn); t fixed; A and B random.
Shortcuts: E[cA + dB] = cE[A] + dE[B] for fixed c, d: always (cos and sin at a fixed t are fixed).
Variants: A = -1 or 1 equally: mean (1/2) sin(lambda t), still not stationary. If both means were 0,
  the test goes on to dot 3 (that is Q5).

Q4 (i)
Question: Test the random processes {X(t)} and {Y(t)} for WSS when: (i) X(t) = cos(lambda t + Y),
  where lambda is a constant and Y is uniform in (0, 2 pi).
Answer: E[X(t)] = 0; R(t1, t2) = (1/2) cos lambda(t1 - t2): only the gap, so WSS. Sheet agrees.
New concepts: the average of a function of a uniform letter: integrate it times the density 1/(2 pi)
  (medium); autocorrelation R(t1, t2) = E[X(t1) X(t2)] and the second half of the test, including
  a t1 + t2 part averaged away (hard)
Budget: 20 + 60 + 120 + 10 (product-to-sum, stated) + 10 (variant) = 220 s (window 60-195 at medium
  pace; aim under 195)
Picture: the bundle of sideways-shifted cos waves; two slice lines at t1 and t2.
Colours: teal = Y and the density; orange = t1, t2; gold = the mean.
Wrong move: "mean of a product = product of the means: 0 times 0, so R = 0" - fails at t1 = t2:
  X squared is never below 0 on the picture, so its average cannot be 0.
Check: at t1 = t2 the answer gives 1/2 cos 0 = 1/2, the value of the small case.
-- cram --
Dots: the four, all run.
Terms: WSS (re-said); density (the weight per unit of y; uniform on (0, 2 pi) gives 1/(2 pi));
  autocorrelation R (the mean of the product of the values at two times); tau (the gap t1 - t2).
Letters: lambda fixed; t, t1, t2 fixed; Y random (a random sideways shift of the whole wave).
Shortcuts: cos a cos b = (1/2)cos(a - b) + (1/2)cos(a + b): an identity, always true. E[UV] = E[U]E[V]
  needs U and V independent: X(t1), X(t2) share Y, so it fails here.
Variants: Y uniform in (0, pi): mean = -(2/pi) sin(lambda t): has t, stop at dot 2, not WSS.

Q4 (ii)
Question: (ii) Y(t) = X sin(lambda t), where lambda is a constant and X is uniform in (-1, 1).
Answer: E[Y(t)] = 0; R(t1, t2) = (1/3) sin(lambda t1) sin(lambda t2) = (1/6)[cos lambda(t1 - t2) -
  cos lambda(t1 + t2)]: has t1 + t2, so not WSS. Sheet agrees.
New concepts: a constant mean is only half the test; a t1 + t2 part with no random letter inside
  survives (light)
Budget: 20 + 5 x 10 (mean, E[X^2], R, product-to-sum, verdict) + 30 + 10 (variant) = 110 s (window 30-120)
Picture: the bundle of sine waves of random height X, all pinched to zero at the same times.
Colours: teal = X and E[X^2]; orange = t1, t2; gold = the mean.
Wrong move: "the mean is 0 for every t, so WSS" - fails on the bundle: pinched shut at one time,
  wide open at another, so the spread changes with t.
Check: at t1 = t2, R = (1/3) sin^2(lambda t): 0 at the pinch, largest midway, the bundle's spread.
-- cram --
Dots: the four, all run.
Terms: none new (R re-said in one line).
Letters: lambda fixed; t1, t2 fixed; X random (one draw, the height); Y(t) the process.
Shortcuts: E[c X] = c E[X] for fixed c (always); sin a sin b = (1/2)cos(a - b) - (1/2)cos(a + b) (identity).
Variants: X uniform in (0, 2): E[X] = 1, mean sin(lambda t): stop at dot 2, not WSS.

Q5
Question: Find auto correlation functions of the processes {X(t)} and {Y(t)} such that
  X(t) = A cos(lambda t) + B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t), where A and B
  are uncorrelated random variables taking value -4 and 4 with equal probabilities. Prove that {X(t)}
  and {Y(t)} are jointly WSS.
Answer: means 0; R_XX = R_YY = 16 cos lambda(t1 - t2); R_XY = 16 sin lambda(t1 - t2): all depend only
  on the gap, so jointly WSS. Sheet: 16 cos lambda(t1 - t2). Agrees.
New concepts: uncorrelated, E[AB] = E[A]E[B] (light); jointly WSS: each WSS and the cross-correlation
  E[X(t1)Y(t2)] depends only on the gap (medium)
Budget: 20 + 30 + 60 + 6 x 10 (means, expand, squares, cos rule, Y, sin rule) = 170 s (window 60-195)
Picture: a 2 by 2 grid of the four product terms (A A, A B, B A, B B), reused for Y and for the cross
  pair; the values -4 and 4 with their squares drawn beside it.
Colours: teal = A, B and their averages; orange = t1, t2; gold = means.
Wrong move: "same trick for A squared: E[A]E[A] = 0" - fails on the picture: both values -4 and 4
  square to 16, so A squared is always 16.
Check: at t1 = t2, R_XX = 16 cos 0 = 16; and X(0) = A, whose square is always 16.
-- cram --
Dots: the four, for X and for Y, then a fifth: the cross link only the gap? jointly WSS.
Terms: uncorrelated (E[AB] = E[A]E[B], that is the definition); jointly WSS; cross-correlation
  (the mean of X at t1 times Y at t2).
Letters: lambda fixed; t1, t2 fixed; A, B random, the same two in both processes.
Shortcuts: E[AB] = E[A]E[B] because A and B are uncorrelated (given), never for A with itself;
  cos a cos b + sin a sin b = cos(a - b), sin a cos b - cos a sin b = sin(a - b) (identities).
Variants: B = -2 or 2 instead: E[B^2] = 4, R_XX = 16 cos cos + 4 sin sin = 10 cos lambda(t1 - t2) +
  6 cos lambda(t1 + t2): not WSS.

Q6
Question: If X(t) = A sin(w t + theta) [printed as 'A sin w(wt + theta)', a typo: the printed answer
  needs sin(wt + theta)], where A and w are constants and theta is a random variable uniformly
  distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).
Answer: R_YY(t1, t2) = (A^4/8){2 + cos 2w(t1 - t2)}. Sheet agrees (with the typo read as sin(wt + theta)).
New concepts: power reduction, sin^2 a = 1/2 - (1/2)cos 2a (light); the square of a process: R of Y
  is a product of four sines, reduced term by term, every cos with theta inside averaged to 0 (medium)
Budget: 20 + 30 + 60 + 6 x 10 (typo, expand, lone cos, product-to-sum, collect, variant) = 170 s
  (window 60-195)
Picture: the bundle of shifted humps sin^2, height A^2; slices at t1 and t2.
Colours: teal = theta and averages over it; orange = t1, t2; gold = the mean.
Wrong move: "cos 2a cos 2b is a product of two zero-mean terms, so its mean is 0" - fails at t1 = t2:
  it becomes cos squared, never below 0, average 1/2.
Check: at t1 = t2 the answer gives 3A^4/8; sin^4 reduced the same way averages 3/8.
-- cram --
Dots: write Y(t1)Y(t2) | sin^2 to double angle | lone cos with theta: 0 | product to sum | keep the gap part
Terms: omega (the turning speed, written w on the sheet); power reduction.
Letters: A, omega fixed; t1, t2 fixed; theta random.
Shortcuts: a cos with theta inside averages to 0 because theta is uniform over a whole turn, so 2 theta
  and 4 theta go round whole turns too.
Variants: the mean of Y: A^2/2, no t.

Q7
Question: If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the
  variance of X(1), X(2) and X(3). Also compute the second order moment about origin of X(1) + X(2) + X(3).
Answer: Var = R(0) - 2^2 = 5 - 4 = 1 for each; E[(X1 + X2 + X3)^2] = 39 + 4e^(-1/10) + 2e^(-1/5)
  (about 44.26). Sheet agrees.
New concepts: R at gap 0 is E[X^2], variance = R(0) - mean^2 (light); the square of a sum is a grid of
  R at the gaps (medium)
Budget: 20 + 30 + 60 + 6 x 10 (graph, diagonal, gap 1, gap 2, add, variant) = 170 s (window 60-195)
Picture: the graph of R against the gap (5 at 0, sinking to 4); a 3 by 3 grid X_i X_j, cells
  labelled by their gap.
Colours: orange = times and gaps; gold = the mean 2; teal = R values carried from the graph.
Wrong move: "square of a sum = sum of squares: 15" - fails on the grid: only the 3 diagonal cells
  filled, 6 cells empty.
Check: cell count 3 (gap 0) + 4 (gap 1) + 2 (gap 2) = 9 = the whole grid.
-- cram --
Dots: R(0) = mean of X squared | variance = R(0) - mean squared | square the sum: a grid |
  each cell R at its gap | add
Terms: tau, |tau| (the gap and its size); second order moment about origin (mean of the square,
  nothing subtracted); variance (the spread around the mean: E[X^2] - mean^2, said in one clause).
Letters: t1, t2, tau fixed; X(1), X(2), X(3) random.
Shortcuts: E[X(t)^2] = R(0) because X(t) X(t) is the gap-0 case; same at every t because X is WSS.
Variants: E[(X(1) + X(3))^2] = 5 + 5 + 2(4 + e^(-1/5)) = 18 + 2e^(-1/5).
Toolkit (last section): the four dots; uniform average = integral times density; cos a cos b and
  sin a sin b to sums; sin^2 a = 1/2 - (1/2)cos 2a; E[X^2] = R(0); squared sum = grid of R.
"""
from edpipe_kit import *
from C2_edpipe150_final_solution import (
    N_ROLLS, N_PRIME, N_OTHER, P_PRIME, P_OTHER, MEAN2_T0, MEAN2_T1, N_SEVEN, P_SEVEN, P_NOT_SEVEN,
    EA3, EB3, R4I_HALF, EX2_4II, R4II_SIXTH, EX_V4II, SQ5, SQ5_VAR, R6_T0, R7_0, VAR7, DIAG7,
    GAP1_CELLS, GAP2_CELLS, CONST7, M2_7, CONST7_VAR,
)


def fr(q):
    """A fraction as the voice says it: '5 over 12'."""
    return f"{q.numerator} over {q.denominator}" if q.denominator != 1 else f"{q.numerator}"


Q2 = ("In an experiment of two fair dice, the process {X(t)} is defined as X(t) = sin(pi t) if the "
      "experiment shows a prime sum, and X(t) = 2t + 1 otherwise. Find the mean of the process. "
      "Is the process stationary?")
Q2_SHORT = "Q2. Two dice. X(t) = sin(pi t) if prime sum, else 2t + 1. Mean? Stationary?"
Q3 = ("Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3 with "
      "equal probabilities and random variable B taking values -1 and 1 with probabilities 1/4 and 3/4 "
      "respectively. Test the process {X(t)} for stationarity.")
Q3_SHORT = "Q3. X(t) = A cos(lambda t) + B sin(lambda t). A: 1, 3 equally; B: -1, 1 w.p. 1/4, 3/4."
Q4 = "Test the random processes {X(t)} and {Y(t)} for WSS when:"
Q4I = Q4 + (" (i) X(t) = cos(lambda t + Y), where lambda is a constant and Y is uniform in (0, 2 pi).")
Q4I_SHORT = "Q4(i). X(t) = cos(lambda t + Y), Y uniform (0, 2 pi). WSS?"
Q4II = Q4 + (" (ii) Y(t) = X sin(lambda t), where lambda is a constant and X is uniform in (-1, 1).")
Q4II_SHORT = "Q4(ii). Y(t) = X sin(lambda t), X uniform (-1, 1). WSS?"
Q5 = ("Find auto correlation functions of the processes {X(t)} and {Y(t)} such that X(t) = A cos(lambda t) "
      "+ B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t), where A and B are uncorrelated random "
      "variables taking value -4 and 4 with equal probabilities. Prove that {X(t)} and {Y(t)} are jointly WSS.")
Q5_SHORT = "Q5. X = A cos + B sin, Y = B cos - A sin; A, B uncorrelated, -4 or 4. Jointly WSS?"
Q6 = ("If X(t) = A sin w(wt + theta), where A and w are constants and theta is a random variable uniformly "
      "distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).")
Q6_SHORT = "Q6. X(t) = A sin(wt + theta), theta uniform (-pi, pi). R of Y = X^2?"
Q7 = ("If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the variance of "
      "X(1), X(2) and X(3). Also compute the second order moment about origin of X(1) + X(2) + X(3).")
Q7_SHORT = "Q7. WSS, mean 2, R(tau) = 4 + e^(-|tau|/10). Var X(1..3)? E[(X1+X2+X3)^2]?"


class S01_Q2_MeanOfProcess(LessonScene):
    SECTION = "Q2: the mean of a process, and stationary"
    NEW = ["random process: a bundle of curves, one picked by chance",
           "mean of a process: the average across the bundle at one fixed time",
           "stationary: SSS and WSS, and the four-dot test with its first stop"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q2, short=Q2_SHORT, read=[
            "Question two. Two fair dice are rolled.",
            "If the sum is prime, X of t is sine of pi t. Otherwise, X of t is 2 t plus 1.",
            "Find the mean of the process. Is it stationary?"])
        # SHOW: axes appear left; the wave sin(pi t) and the line 2t + 1 drawn on them <- the two formulas in the question
        with self.voice("Draw both possible curves against time t. A wave, sine of pi t, and a straight line, 2 t plus 1."):
            pass
        # SHOW: a die icon beside the axes; the wave lights while the line dims, then back <- the question's "if prime ... otherwise"
        with self.voice("The dice are rolled once. The roll picks one of the two curves, and you keep that curve for all time."):
            pass
        # SHOW: label "random process = bundle of curves" under the axes <- the two curves
        with self.voice("That is a random process: not one curve, but a bundle of possible curves, one of them picked by chance."):
            pass
        # SHOW: label "t: fixed, you choose it" on the time axis; "random: the roll" by the die <- the axis, the die
        with self.voice("Time t is fixed: you choose it. The random part is the roll. So X of t is a random number."):
            pass
        # SHOW: word "stationary" appears in the dots strip, top right <- the sheet's question
        with self.voice("Stationary means the process looks the same whenever you start watching: its averages do not drift with time."):
            pass
        # SHOW: "SSS: all chances unchanged by a time shift" under it <- the sheet's title "SSS, WSS"
        with self.voice("The sheet's title names two kinds. Strict-sense, S S S: every chance and every average stays the same when you shift time."):
            pass
        # SHOW: "WSS: mean, and link between two times" under SSS <- the sheet's title
        with self.voice("Wide-sense, W S S: only two must stay. The mean, and the link between two times, which may depend only on the gap between them."):
            pass
        # SHOW: the four dots appear dim, in plain words <- the WSS line just written
        with self.voice("So the test is four dots. The mean. Does it change with t? The link between two times. Does it depend only on the gap?"):
            pass
        # SHOW: dot 2 gets its stop label "changes? stop: not stationary"
        with self.voice("Both kinds demand a constant mean. So if the mean changes with t, stop: not stationary, in either sense."):
            pass
        # SHOW: dot 1 lit; 6 by 6 grid of dice sums appears under the axes <- two dice, 6 faces each
        with self.voice(f"Dot one, the mean. For that I need the chance of each curve. Two dice give {N_ROLLS} equally likely rolls."):
            pass
        # SHOW: prime-sum squares fill teal, one sum value at a time <- the sums 2, 3, 5, 7, 11 in the grid
        with self.voice(f"The prime sums are 2, 3, 5, 7 and 11. Shade them: {N_PRIME} squares."):
            pass
        # SHOW (WRONG): "1/2" written on each curve <- the two curves
        with self.voice("Tempting: there are two curves, so each one has chance one half."):
            pass
        # SHOW (WRONG): spot on the grid, counts "15 teal, 21 white" written; the halves crossed out <- the shaded grid
        with self.voice(f"But count the grid: {N_PRIME} teal squares, {N_OTHER} white. Not an even split, so not one half each."):
            pass
        # SHOW: "P(wave) = 15/36 = 5/12", "P(line) = 7/12" carried from the grid to the curves <- the 15 and 21 squares
        with self.voice(f"The wave has chance {N_PRIME} over {N_ROLLS}, which is {fr(P_PRIME)}. The line has the rest, {fr(P_OTHER)}."):
            pass
        # SHOW: a vertical slice line at one time t across both curves <- the time axis
        with self.voice("Now the mean of the process at a time t. Stand at that one time, and average across the bundle."):
            pass
        # SHOW: slice slides to t = 0; the two heights 0 and 1 marked on it <- where the curves cross the slice
        with self.voice("Smallest case first: t equals 0. The wave is at height 0. The line is at height 1."):
            pass
        # SHOW: "5/12 x 0 + 7/12 x 1 = 7/12" built from the two heights and the two chances <- the marked heights, the chances on the curves
        with self.voice(f"Weight each height by its chance: {fr(P_PRIME)} times 0, plus {fr(P_OTHER)} times 1. Mean at 0: {fr(MEAN2_T0)}."):
            pass
        # SHOW: gold dot at height 7/12 on the slice <- the sum just written
        with self.voice("Mark it on the slice. It sits between the two heights, nearer the line, because the line is more likely."):
            pass
        # SHOW: slice slides back to a general t; heights relabel "sin(pi t)" and "2t + 1" <- the curves' formulas
        with self.voice("Now any time t. The wave is at sine pi t, and the line at 2 t plus 1."):
            pass
        # SHOW: the same weighted sum with the heights replaced in place <- the t = 0 line above it
        with self.voice(f"Same weights. The mean is {fr(P_PRIME)} sine pi t, plus {fr(P_OTHER)} times 2 t plus 1."):
            pass
        # SHOW: gold mean curve traced across the axes as the slice sweeps <- the formula just written
        with self.voice("Sweep the slice along, and the gold dot traces the mean curve. Look: it climbs."):
            pass
        # SHOW: dot 2 lit; the t's in the mean formula boxed in turn
        with self.voice("Dot two: does the mean change with t? Yes. It has t in it, and the curve climbs."):
            pass
        # SHOW: the mean line E[X(t)] = 5/12 sin(pi t) + 7/12 (2t + 1) boxed green, "not stationary" beside it; dots 3, 4 stay dim <- the formula above
        with self.voice("So stop here. The boxed line is the mean, and the process is not stationary: neither wide-sense nor strict-sense."):
            pass
        # SHOW (CHECK): slice to t = 1: heights 0 and 3; gold dot at 7/4, next to 7/12 from t = 0; tick <- the curves at t = 1
        with self.voice(f"Check: at t equals 1 the wave is at 0, the line at 3. Mean {fr(MEAN2_T1)}, not {fr(MEAN2_T0)}. It drifted."):
            pass
        # HOLD: the boxed mean, the climbing gold curve, the dots
        self.hold()
        # SHOW: key line under the answer "mean = average across the bundle, at one t"
        with self.voice("The whole question was: the mean of a process is an average across the bundle, at one fixed time."):
            pass
        # SHOW: twist row: "wave only if sum is 7": 6 squares of the grid boxed <- the grid's sum-7 diagonal
        with self.voice(f"Exam twist: the wave only when the sum is 7. That is {N_SEVEN} squares, so chance {fr(P_SEVEN)}."):
            pass
        # SHOW: twist mean "1/6 sin pi t + 5/6 (2t + 1)", "has t: not stationary"; dots done
        with self.voice(f"Mean: {fr(P_SEVEN)} sine pi t, plus {fr(P_NOT_SEVEN)} times 2 t plus 1. It still has t: not stationary."):
            pass


class S02_Q3_MeanStops(LessonScene):
    SECTION = "Q3: the test stops at the mean"
    NEW = ["the mean of fixed waves times random letters: the waves come out, only A and B are averaged"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q3, short=Q3_SHORT, read=[
            "Question three. X of t is A cos lambda t, plus B sine lambda t.",
            "A is 1 or 3, equally likely. B is minus 1 with chance a quarter, and 1 with chance three quarters.",
            "Test the process for stationarity."])
        # SHOW: four curves drawn, one per (A, B) pair, each labelled with its pair; "lambda: fixed" by the formula <- A in {1, 3}, B in {-1, 1}
        with self.voice("Lambda is fixed: how fast the waves turn. A and B are random; each pair of values gives one of four curves."):
            pass
        # SHOW: the four dots from Q2 appear; dot 1 lit; cos(lambda t), sin(lambda t) boxed as fixed <- Q2's test, the formula
        with self.voice("Same four dots. Dot one, the mean at a fixed t. There, cos lambda t and sine lambda t are just fixed numbers."):
            pass
        # SHOW: E[X(t)] = cos(lambda t) E[A] + sin(lambda t) E[B] written under the formula <- the boxed fixed numbers
        with self.voice("A fixed number comes out of a mean, and a sum's mean is the sum of the means. Both always hold."):
            pass
        # SHOW: E[A] = 1/2 x 1 + 1/2 x 3 = 2 <- A's values and chances in the question
        with self.voice(f"Mean of A: half of 1 plus half of 3, which is {EA3}."):
            pass
        # SHOW (WRONG): "E[B] = 0" written beside the values -1 and 1 <- B's two values
        with self.voice("Tempting: B is minus 1 or 1, so its mean is 0."):
            pass
        # SHOW (WRONG): chances 1/4 and 3/4 written under -1 and 1; the +1 side drawn three times as heavy; "0" crossed out <- the question's 1/4, 3/4
        with self.voice("But B lands on 1 three times as often. The mean leans toward 1."):
            pass
        # SHOW: E[B] = 1/4 x (-1) + 3/4 x 1 = 1/2 <- B's values and chances
        with self.voice(f"Mean of B: a quarter of minus 1, plus three quarters of 1. That is {fr(EB3)}."):
            pass
        # SHOW: E[X(t)] = 2 cos(lambda t) + 1/2 sin(lambda t), the 2 and 1/2 carried in; dot 2 lit; boxed green with "not stationary" <- the two means
        with self.voice(f"The mean is {EA3} cos lambda t, plus {fr(EB3)} sine lambda t. Dot two: it has t. Stop: not stationary."):
            pass
        # SHOW (CHECK): slice at t = 0; the four curves start at 1, 1, 3, 3; gold dot at 2; tick <- the curves at t = 0
        with self.voice(f"Check at t equals 0: cos is 1 and sine is 0, so each curve starts at its A. Average {EA3}, as the formula says."):
            pass
        # HOLD: boxed mean, the dots
        self.hold()
        # SHOW: key line "fixed waves out; average only A and B"
        with self.voice("The whole question was: pull the fixed cos and sine out, and average only A and B."):
            pass
        # SHOW: twist row "A = -1 or 1 equally: E[A] = 0, mean = 1/2 sin(lambda t)"
        with self.voice(f"Twist: A is minus 1 or 1, equally likely. Mean 0, so X has mean {fr(EB3)} sine lambda t. Not stationary."):
            pass
        # SHOW: arrow from dot 2 to dot 3, "both means 0? go on (Q5)"; dots done
        with self.voice("If both means were 0, the mean would pass: go on to dot three, as in question five."):
            pass


class S03_Q4_RandomPhase(LessonScene):
    SECTION = "Q4 (i): random phase, the full test"
    NEW = ["the average of a function of a uniform letter: integrate it times the density",
           "autocorrelation R(t1, t2) = E[X(t1) X(t2)] and the second half of the test"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q4I, short=Q4I_SHORT, read=[
            "Question four, part one. X of t is cos of lambda t plus Y.",
            "Lambda is a constant, and Y is uniform between 0 and 2 pi. Test for W S S."])
        # SHOW: the four dots, WSS line above them <- S01
        with self.voice("Recall W S S: a constant mean, and a link between two times that depends only on the gap."):
            pass
        # SHOW: one cos wave; then copies slide sideways into a bundle; Y tinted teal <- the question's "+ Y"
        with self.voice("Lambda is fixed. Y is random: it shifts the whole wave sideways, every shift equally likely."):
            pass
        # SHOW: dot 1 lit; slice line at one time t; flat density bar of height 1/(2 pi) over 0 to 2 pi <- "uniform in (0, 2 pi)"
        with self.voice("Dot one, the mean at fixed t. Uniform on 0 to 2 pi: a flat weight, the density, 1 over 2 pi."):
            pass
        # SHOW: rule "average of g(Y) = integral of g(y) x density dy"
        with self.voice("To average anything in Y, integrate it times the density over all of Y's values."):
            pass
        # SHOW: E[X(t)] = (1/2pi) integral from 0 to 2pi of cos(lambda t + y) dy; "dy" boxed, "t fixed" <- the rule, the density bar, the question's formula
        with self.voice("So the mean is 1 over 2 pi times the integral of cos of lambda t plus y, over y. t stays fixed."):
            pass
        # SHOW: integral becomes [sin(lambda t + y)] from 0 to 2pi = 0 <- the integral above
        with self.voice("Cos integrates to sine. Over a full turn, sine ends where it started: the integral is 0."):
            pass
        # SHOW: dot 2 lit; "mean = 0, no t: pass"
        with self.voice("Mean 0, no t. Dot two passes; go on."):
            pass
        # SHOW: dot 3 lit; two slice lines at t1 and t2; dot 3 gains "R(t1, t2) = E[X(t1) X(t2)]" <- the time axis, the two slices
        with self.voice("Dot three, the link between times t1 and t2. Autocorrelation R: the mean of X at t1 times X at t2."):
            pass
        # SHOW: the two slices merge into one: t1 = t2; R(t, t) = E[cos^2(lambda t + Y)] <- the merged slice
        with self.voice("Smallest case first: t1 equals t2. Then R is just the mean of X squared."):
            pass
        # SHOW: side card "cos^2 u = 1/2 + 1/2 cos 2u"; under it R(t, t) = 1/2 + 1/2 E[cos(2 lambda t + 2Y)] <- the line above
        with self.voice("An identity: cos squared is one half, plus half a cos of double the angle."):
            pass
        # SHOW: the 2Y term -> 0, crossed; R(t, t) = 1/2 <- the line above
        with self.voice(f"That cos has 2 Y inside. As Y goes round once, 2 Y goes round twice: average 0. So R is {fr(R4I_HALF)}."):
            pass
        # SHOW (WRONG): slices split again; "R = E[X(t1)] E[X(t2)] = 0 x 0 = 0" written <- the two means 0
        with self.voice("Tempting: mean of a product is the product of means. Zero times zero: R is zero."):
            pass
        # SHOW (WRONG): slices merge again; the squared heights on the slice drawn as bars, all at or above 0, next to R(t, t) = 1/2; the 0 crossed out <- the merged slice, the small case
        with self.voice(f"But the small case gave {fr(R4I_HALF)}, not 0. Splitting needs values that tell nothing about each other. Both share Y."):
            pass
        # SHOW: product written: cos(lambda t1 + Y) cos(lambda t2 + Y) <- the two slices
        with self.voice("So write the product of the two cosines, at t1 and t2."):
            pass
        # SHOW: identity "cos a cos b = 1/2 cos(a - b) + 1/2 cos(a + b)" on the side card
        with self.voice("As a sum: cos a cos b is half cos of a minus b, plus half cos of a plus b. An identity."):
            pass
        # SHOW: a - b term: the two Y's cancel, leaving lambda(t1 - t2) <- the product above
        with self.voice("In a minus b, the Y's cancel: lambda times t1 minus t2. No random letter."):
            pass
        # SHOW: a + b term: lambda(t1 + t2) + 2Y, the 2Y in teal <- the product above
        with self.voice("In a plus b, they add: lambda times t1 plus t2, plus 2 Y. Still random."):
            pass
        # SHOW: average over Y: first term stays (no Y), second term -> 0, crossed out <- the 2Y
        with self.voice("Average over Y. The first part has no Y: it stays. The second has 2 Y inside: average 0."):
            pass
        # SHOW: R(t1, t2) = 1/2 cos lambda(t1 - t2) <- the surviving term
        with self.voice(f"So R of t1 and t2 is {fr(R4I_HALF)} cos of lambda times t1 minus t2."):
            pass
        # SHOW: dot 4 lit; "t1 - t2" boxed, labelled "tau = gap"; answer boxed green: "mean 0, R = 1/2 cos(lambda tau): WSS"
        with self.voice("Dot four: only t1 minus t2, the gap, called tau. Constant mean, R on the gap only: W S S."):
            pass
        # SHOW (CHECK): set the gap to 0 in the boxed R: 1/2 cos 0 = 1/2, matching the small case; tick <- the small-case line
        with self.voice(f"Check: gap 0 gives cos 0, which is 1, so R is {fr(R4I_HALF)}: the small case."):
            pass
        # HOLD: boxed answer, the four dots
        self.hold()
        # SHOW: key line "t1 + t2 part had Y inside: averaged away"
        with self.voice("The whole question: the t1 plus t2 part had Y inside, so averaging removed it."):
            pass
        # SHOW: twist row "Y uniform (0, pi)": density 1/pi, half a turn; mean "-(2/pi) sin(lambda t): has t, stop"
        with self.voice("Twist: Y uniform on 0 to pi, half a turn. Mean: minus 2 over pi, sine lambda t. Has t: not W S S."):
            pass


class S04_Q4_RandomHeight(LessonScene):
    SECTION = "Q4 (ii): constant mean, still not WSS"
    NEW = ["a constant mean is only half the test: a t1 + t2 part with no random letter inside survives"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q4II, short=Q4II_SHORT, read=[
            "Part two. Y of t is X times sine lambda t.",
            "Lambda is a constant, and X is uniform between minus 1 and 1. Test for W S S."])
        # SHOW: bundle of sine waves of different heights, all crossing zero together; labels "X: random number", "lambda: fixed" <- X between -1 and 1
        with self.voice("X is one random number; lambda is fixed. Each X stretches the same sine: all curves cross zero together."):
            pass
        # SHOW: the four dots; dot 1 lit; mean = sin(lambda t) E[X] = 0 <- the formula, X uniform on (-1, 1)
        with self.voice("Dot one. Sine lambda t is fixed, so it comes out. X is uniform on minus 1 to 1: mean 0."):
            pass
        # SHOW (WRONG): "mean 0 for every t -> WSS" written by the dots <- the 0 just found
        with self.voice("So Y has mean 0 at every time. Tempting: constant mean, so W S S."):
            pass
        # SHOW (WRONG): spot on the pinch, then on a wide-open time; the claim crossed out <- the bundle
        with self.voice("But look at the bundle: squeezed shut here, wide open there. The spread changes with t."):
            pass
        # SHOW: dot 2 passes; dot 3 lit; Y(t1) Y(t2) = X^2 sin(lambda t1) sin(lambda t2), the sines labelled fixed <- the formula at two times
        with self.voice("That only passes dot two. Dot three: Y at t1 times Y at t2 is X squared times two fixed sines."):
            pass
        # SHOW: E[X^2] = integral from -1 to 1 of x^2 x 1/2 dx = 1/3; then R = 1/3 sin(lambda t1) sin(lambda t2) <- density 1 over the width 2, the line above
        with self.voice(f"Mean of X squared: x squared times density one half, from minus 1 to 1: {fr(EX2_4II)}. R is {fr(EX2_4II)} sine sine."):
            pass
        # SHOW: identity "sin a sin b = 1/2 cos(a - b) - 1/2 cos(a + b)" on the side card, under Q4(i)'s
        with self.voice("Turn the product into a sum: sine a sine b is half cos of a minus b, minus half cos of a plus b."):
            pass
        # SHOW: R = 1/6 cos lambda(t1 - t2) - 1/6 cos lambda(t1 + t2) <- R above, the side card, 1/3 x 1/2
        with self.voice(f"So R is {fr(R4II_SIXTH)} cos lambda times t1 minus t2, minus {fr(R4II_SIXTH)} cos lambda times t1 plus t2."):
            pass
        # SHOW: dot 4 lit; the t1 + t2 term boxed; answer boxed green: "not WSS"
        with self.voice("Dot four. The t1 plus t2 part has no random letter to average away. Not gap-only: not W S S."):
            pass
        # SHOW (CHECK): t1 = t2 in R: 1/3 sin^2(lambda t), drawn as an envelope over the bundle: 0 at the pinch; tick <- the bundle
        with self.voice(f"Check: t1 equals t2 gives {fr(EX2_4II)} sine squared lambda t: zero at the pinch, widest midway, like the bundle."):
            pass
        # HOLD: boxed verdict, the bundle with its envelope
        self.hold()
        # SHOW: key line "constant mean: only half the test"
        with self.voice("The whole question: a constant mean is only half the test. Always go on to R."):
            pass
        # SHOW: twist row "X uniform (0, 2): E[X] = 1, mean sin(lambda t): stop"
        with self.voice(f"Twist: X uniform from 0 to 2. Mean {EX_V4II}, so Y has mean sine lambda t. Stop at dot two: not W S S."):
            pass


class S05_Q5_JointlyWSS(LessonScene):
    SECTION = "Q5: two processes, jointly WSS"
    NEW = ["uncorrelated: E[AB] = E[A] E[B]",
           "jointly WSS: each is WSS, and the cross-correlation depends only on the gap"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q5, short=Q5_SHORT, read=[
            "Question five. X of t is A cos lambda t plus B sine lambda t.",
            "Y of t is B cos lambda t minus A sine lambda t.",
            "A and B are uncorrelated, each minus 4 or 4 with equal chance.",
            "Find the autocorrelations, and prove X and Y are jointly W S S."])
        # SHOW: labels "lambda: fixed", A and B teal "random, shared" <- the question
        with self.voice("Lambda is fixed. A and B are random, the same two in both processes."):
            pass
        # SHOW: the four dots, then a fifth dim dot "cross link: only the gap?"; dot 1 lit; value card "-4, 4" left; E[A] = 0, E[B] = 0 <- the values -4, 4 with chance 1/2 each
        with self.voice("Same four dots, plus a fifth for the pair. Dot one: mean of A is half of minus 4 plus half of 4, so 0."):
            pass
        # SHOW: E[X(t)] = 0, E[Y(t)] = 0; dot 2 passes
        with self.voice("Same for B, so both processes have mean 0. Dot two passes."):
            pass
        # SHOW: dot 3 lit; 2 by 2 grid: A^2 c1c2 | AB c1s2 / BA s1c2 | B^2 s1s2 <- X(t1) times X(t2) multiplied out
        with self.voice("Dot three. R of X: multiply X at t1 by X at t2, giving four cells."):
            pass
        # SHOW: the cos and sin factors dim as fixed; A^2, AB, B^2 lit
        with self.voice("The cos and sine are fixed. I need three averages: A squared, B squared, and A B."):
            pass
        # SHOW: "uncorrelated: E[AB] = E[A] E[B]" under the grid <- the question's word
        with self.voice("Uncorrelated means: the mean of A B equals the mean of A times the mean of B."):
            pass
        # SHOW: E[AB] = 0 x 0 = 0; the two off-diagonal cells fade <- E[A], E[B] above
        with self.voice("So the mean of A B is 0 times 0. The two middle cells vanish."):
            pass
        # SHOW (WRONG): "E[A^2] = E[A] E[A] = 0" written on the A^2 cell <- the 0 means
        with self.voice("Tempting: the same trick for A squared. Mean of A times mean of A: zero."):
            pass
        # SHOW (WRONG): spot on the value card, -4 and 4 both arrow to 16; the 0 crossed out <- the value card
        with self.voice("But minus 4 and 4 both square to 16: A squared is always 16, never 0."):
            pass
        # SHOW: E[A^2] = 16, E[B^2] = 16 in the diagonal cells <- the value card
        with self.voice(f"So A squared and B squared both average {SQ5}. R of X is {SQ5} cos cos, plus {SQ5} sine sine."):
            pass
        # SHOW: side card "cos a cos b + sin a sin b = cos(a - b)"; R_XX = 16 cos lambda(t1 - t2) <- the line above
        with self.voice(f"Cos a cos b plus sine a sine b is cos of a minus b. R of X: {SQ5} cos lambda times t1 minus t2."):
            pass
        # SHOW: dot 4 lit; "only the gap: X is WSS"
        with self.voice("Only the gap: X is W S S."):
            pass
        # SHOW: the same grid refilled for Y: B^2 c1c2 | -BA c1s2 / -AB s1c2 | A^2 s1s2; the two minus signs on the A^2 cell cancel <- Y(t1) times Y(t2)
        with self.voice("Y has the same cells, A and B swapped. The A squared cell has two minus signs, so it is plus. Middle cells vanish."):
            pass
        # SHOW: R_YY = 16 cos lambda(t1 - t2) <- the diagonal cells, the side card
        with self.voice(f"Same result: {SQ5} cos lambda times t1 minus t2. Y is W S S too."):
            pass
        # SHOW: fifth dot lit: "jointly WSS: each WSS, and the cross link only the gap"
        with self.voice("Jointly W S S: each is W S S, and the cross-correlation, the mean of X at t1 times Y at t2, is gap-only."):
            pass
        # SHOW: grid refilled for X(t1) Y(t2): AB c1c2 | -A^2 c1s2 / B^2 s1c2 | -BA s1s2; the two A B corner cells fade; -16 c1 s2 + 16 s1 c2 left <- X(t1) times Y(t2)
        with self.voice(f"Here the A B cells sit in the corners, and vanish. Left: minus {SQ5} cos t1 sine t2, plus {SQ5} sine t1 cos t2."):
            pass
        # SHOW: side card "sin a cos b - cos a sin b = sin(a - b)"; R_XY = 16 sin lambda(t1 - t2) <- the line above
        with self.voice(f"Sine a cos b minus cos a sine b is sine of a minus b. So it is {SQ5} sine lambda times t1 minus t2."):
            pass
        # SHOW: answer boxed green: R_XX = R_YY = 16 cos lambda(t1 - t2), R_XY = 16 sin lambda(t1 - t2), "jointly WSS"
        with self.voice("All three depend only on the gap: jointly W S S."):
            pass
        # SHOW (CHECK): t1 = t2 = 0 in R_XX: 16 cos 0 = 16; X(0) = A, spot on the value card's 16; tick <- the value card
        with self.voice(f"Check: at t1 equals t2 equals 0, R of X is {SQ5}. X of 0 is A, whose square is always {SQ5}."):
            pass
        # HOLD: the boxed answer, the five dots
        self.hold()
        # SHOW: key line "uncorrelated kills the middle; equal squares fold into the gap"
        with self.voice("The whole question: uncorrelated kills the middle cells; equal squares fold into the gap."):
            pass
        # SHOW: twist row "B = -2 or 2: E[B^2] = 4" <- value card with -2, 2
        with self.voice(f"Exam twist: B is minus 2 or 2. B squared is {SQ5_VAR}, so R of X is {SQ5} cos cos plus {SQ5_VAR} sine sine."):
            pass
        # SHOW: twist R_XX = 16 cos cos + 4 sin sin, "no fold: not WSS"
        with self.voice("Unequal squares do not fold into the gap: not W S S."):
            pass


class S06_Q6_SquaredWave(LessonScene):
    SECTION = "Q6: the autocorrelation of a squared wave"
    NEW = ["power reduction: sine squared is one half minus half cos of the double angle",
           "the square of a process: R of Y is a product of four sines, reduced term by term"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q6, short=Q6_SHORT, read=[
            "Question six. X of t is A sine of omega t plus theta.",
            "A and omega are constants. Theta is uniform between minus pi and pi.",
            "Find the autocorrelation of Y of t, which is X squared."])
        # SHOW: printed "A sin w(wt + theta)" in the band struck through; "A sin(wt + theta)" written above <- the sheet
        with self.voice("The sheet prints an extra omega in front: a typo. Its printed answer needs sine of omega t plus theta."):
            pass
        # SHOW: labels "A, omega: fixed", "theta: random shift" (teal) <- the question
        with self.voice("A, the height, and omega, the turning speed, are fixed. Theta, a random shift over one whole turn, is the only random letter."):
            pass
        # SHOW: bundle of shifted humps A^2 sin^2, between 0 and A^2 <- X squared
        with self.voice("Y squares each shifted wave, so every curve is a row of humps between 0 and A squared."):
            pass
        # SHOW: five dots appear dim; dot 1 lit: Y(t1) Y(t2) = A^4 sin^2 a sin^2 b, with a, b defined <- R = E[Y(t1) Y(t2)]
        with self.voice("R of Y is the mean of Y at t1 times Y at t2. Call the two angles a and b."):
            pass
        # SHOW: "a = omega t1 + theta, b = omega t2 + theta"; A^4 pulled out front
        with self.voice("That is A to the 4, times sine squared a, times sine squared b. A to the 4 is fixed, so it comes out."):
            pass
        # SHOW: dot 2 lit; side card "sin^2 a = 1/2 - 1/2 cos 2a"
        with self.voice("A squared sine is awkward to average. Rewrite it: sine squared a is one half, minus half cos 2 a. Always true."):
            pass
        # SHOW: product = 1/4 (1 - cos 2a - cos 2b + cos 2a cos 2b) <- the two rewritten squares multiplied
        with self.voice("Multiply the two: a quarter of 1, minus cos 2 a, minus cos 2 b, plus cos 2 a cos 2 b."):
            pass
        # SHOW: dot 3 lit; "1" stays; cos 2a and cos 2b each -> 0 <- 2 theta inside each
        with self.voice("Average over theta, term by term. The 1 stays. Cos 2 a has 2 theta, which goes round twice: average 0."):
            pass
        # SHOW: cos 2b -> 0 too
        with self.voice("The same for cos 2 b."):
            pass
        # SHOW (WRONG): "cos 2a cos 2b -> 0 x 0 = 0" written <- the two zeros just found
        with self.voice("Tempting: cos 2 a cos 2 b is a product of two parts that each average to zero, so it is zero too."):
            pass
        # SHOW (WRONG): slices merge to t1 = t2: cos^2 2a drawn, never below 0; the 0 crossed out <- the merged slice
        with self.voice("But at t1 equals t2 it becomes cos squared, which is never negative and averages one half. Both factors share theta."):
            pass
        # SHOW: dot 4 lit; side card from Q4: cos a cos b to sum; 1/2 cos(2a - 2b) + 1/2 cos(2a + 2b)
        with self.voice("So turn it into a sum, as in question four: half cos of the difference, plus half cos of the sum."):
            pass
        # SHOW: 2a - 2b = 2 omega (t1 - t2): theta cancels; stays <- a, b definitions
        with self.voice("In 2 a minus 2 b, theta cancels. That leaves 2 omega times t1 minus t2, a fixed number. It stays."):
            pass
        # SHOW: 2a + 2b has 4 theta: -> 0, crossed <- a, b definitions
        with self.voice("2 a plus 2 b has 4 theta inside. It goes round whole turns, so it averages to 0."):
            pass
        # SHOW: dot 5 lit; collect: 1/4 (1 + 1/2 cos 2 omega (t1 - t2)) <- the surviving terms
        with self.voice("Collect what survived: a quarter, times 1 plus one half cos 2 omega times t1 minus t2."):
            pass
        # SHOW: A^4 back in front; = A^4/8 (2 + cos 2 omega (t1 - t2)), boxed green <- the line above
        with self.voice("Put A to the 4 back and tidy: A to the 4 over 8, times 2 plus cos 2 omega times t1 minus t2."):
            pass
        # SHOW (CHECK): gap 0: A^4/8 x 3 = 3/8 A^4; beside it sin^4 reduced the same way averages 3/8; tick <- the box, the side card
        with self.voice(f"Check at gap 0: the box gives {fr(R6_T0)} A to the 4. Sine to the 4, reduced alike, gives {fr(R6_T0)} too."):
            pass
        # HOLD: the boxed R of Y, the five dots
        self.hold()
        # SHOW: key line "squares to double angles; theta inside -> 0; the gap survives"
        with self.voice("The whole question: squares into double angles; any cos with theta inside averages to 0; the gap part survives."):
            pass
        # SHOW: twist row "mean of Y = A^2 E[sin^2] = A^2/2: no t" <- the side card
        with self.voice("Twist: the mean of Y. Sine squared averages one half, so the mean is A squared over 2, with no t."):
            pass


class S07_Q7_SquaredSum(LessonScene):
    SECTION = "Q7: variance and the square of a sum"
    NEW = ["R at gap 0 is the mean of X squared; variance is that minus the mean squared",
           "the square of a sum is a grid of R at the gaps"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q7, short=Q7_SHORT, read=[
            "Question seven. X of t is W S S, with mean 2.",
            "R of tau is 4 plus e to the minus absolute tau over 10.",
            "Find the variance of X at 1, 2 and 3, and the second moment about the origin of their sum."])
        # SHOW: "tau = t1 - t2, the gap; |tau| its size" by the formula <- the question's R
        with self.voice("Tau is the gap between the two times; absolute tau is its size. W S S lets R depend on tau alone."):
            pass
        # SHOW: graph of R against the gap: 5 at 0, sinking toward 4 <- R(tau) = 4 + e^(-|tau|/10)
        with self.voice(f"Draw R against the gap. At gap 0: 4 plus e to the 0, which is {R7_0}. It sinks toward 4."):
            pass
        # SHOW: five dots appear dim; dot 1 lit: "R(0) = E[X^2]" <- R's definition, X(t) X(t)
        with self.voice(f"Variance needs the mean of X squared. X times X is the gap-0 case of R, so it is R of 0: {R7_0}."):
            pass
        # SHOW: dot 2 lit: Var = 5 - 2^2 = 1 <- the 5, the question's mean 2
        with self.voice(f"Variance, the spread around the mean, is the mean of the square minus the square of the mean. {R7_0} minus 2 squared is {VAR7}."):
            pass
        # SHOW: "Var X(1) = Var X(2) = Var X(3) = 1" boxed green
        with self.voice(f"W S S means R of 0 is the same at every time. So X at 1, 2 and 3 all have variance {VAR7}."):
            pass
        # SHOW: "second moment about origin = E[(X1 + X2 + X3)^2]"
        with self.voice("The second moment about the origin is just the mean of the square, with nothing subtracted."):
            pass
        # SHOW: dot 3 lit; reduced case: 2 by 2 grid X1X1, X1X2 / X2X1, X2X2 <- (X1 + X2) squared
        with self.voice("Smallest case first: X1 plus X2, squared. Every term times every term: a 2 by 2 grid."):
            pass
        # SHOW: grid grows to 3 by 3 with X3's row and column <- X1 + X2 + X3
        with self.voice("Add X3: a 3 by 3 grid, nine cells."):
            pass
        # SHOW (WRONG): only the diagonal cells filled with 5; "= 15" written <- R(0) = 5
        with self.voice(f"Tempting: the square of a sum is the sum of the squares. {R7_0} plus {R7_0} plus {R7_0}: {DIAG7}."):
            pass
        # SHOW (WRONG): the six empty off-diagonal cells spot-lit; "15" crossed out <- the grid
        with self.voice("But that fills only the 3 cells on the diagonal. Six cells are still empty."):
            pass
        # SHOW: dot 4 lit; each cell labelled with its gap: 0 on the diagonal, 1 next to it, 2 in the corners <- the times 1, 2, 3
        with self.voice("The mean of the grid is the sum of the cell means. Each cell's mean is R at the gap between its two times."):
            pass
        # SHOW: diagonal cells get 5 <- the graph at gap 0
        with self.voice(f"Gap 0 on the diagonal: three cells of {R7_0}, so {DIAG7}."):
            pass
        # SHOW: gap-1 cells get 4 + e^(-1/10); graph point at gap 1 marked <- the graph at gap 1
        with self.voice(f"Gap 1: X1 with X2, and X2 with X3, each both ways. {GAP1_CELLS} cells, each 4 plus e to the minus one tenth."):
            pass
        # SHOW: corner cells get 4 + e^(-1/5); graph point at gap 2 marked <- the graph at gap 2
        with self.voice(f"Gap 2: X1 with X3, both ways. {GAP2_CELLS} cells, each 4 plus e to the minus one fifth."):
            pass
        # SHOW: dot 5 lit: 15 + 16 + 4e^(-1/10) + 8 + 2e^(-1/5) <- the three cell groups
        with self.voice(f"Add the nine cells: {DIAG7}, plus {GAP1_CELLS * 4} plus 4 e to the minus a tenth, plus {GAP2_CELLS * 4} plus 2 e to the minus a fifth."):
            pass
        # SHOW: = 39 + 4e^(-1/10) + 2e^(-1/5) ≈ 44.26, boxed green <- the line above
        with self.voice(f"Total: {CONST7} plus 4 e to the minus one tenth, plus 2 e to the minus one fifth. About {M2_7}."):
            pass
        # SHOW (CHECK): cell counts 3 + 4 + 2 = 9 written under the grid; tick <- the labelled grid
        with self.voice("Check on the grid: 3 cells at gap 0, 4 at gap 1, 2 at gap 2. That is all 9 cells."):
            pass
        # HOLD: the grid, the graph's marked points, the boxed answers
        self.hold()
        # SHOW: key line "squared sum = grid of R at the gaps"
        with self.voice("The whole question was: a squared sum is a grid of R at the gaps."):
            pass
        # SHOW: twist row: 2 by 2 grid for X(1) + X(3): two 5s, two cells at gap 2
        with self.voice(f"Twist: X at 1 plus X at 3. Two cells of {R7_0}, two at gap 2: {CONST7_VAR} plus 2 e to the minus one fifth."):
            pass
        # SHOW: Toolkit card (method): the four dots; uniform average; product to sum; sin^2 to double angle; E[X^2] = R(0); squared sum = grid
        with self.voice("The toolkit for tomorrow, on one card: the four dots, the uniform average, the two trig rewrites, and the grid of R."):
            pass
        # HOLD: the toolkit card
        self.hold()
