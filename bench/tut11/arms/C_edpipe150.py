"""Tutorial Sheet 11: SSS and WSS processes, Q2 to Q7 (cram).

Brief: mode cram, 720p, pace beginner, narration on, one video.
Baseline: mean of a discrete random variable and of a uniform distribution, basic integration of
sin and cos; nothing about random processes.
Goal: exam tomorrow; must solve questions like Q2 to Q7. Q1 and Q8 (definitions, proof) are out of scope.
Order: sheet order. Each question adds one step to the same four-dot test, so the order is the method.

The shared method (TEST_DOTS, on the board from Q2):
  1. find the mean E[X(t)]
  2. has it got t? stop: not stationary
  3. find the autocorrelation E[X(t1) X(t2)]
  4. only t1 - t2? WSS. Any t1 + t2 or a lone t? not WSS
Toolkit (note, on the revision sheet at the end, never up front):
  cos a cos b = 1/2[cos(a-b) + cos(a+b)];  sin a sin b = 1/2[cos(a-b) - cos(a+b)];
  sin^2 x = (1 - cos 2x)/2;  cos(c + kY) averages to 0 when kY covers whole turns;
  E[AB] = E[A]E[B] only when A, B uncorrelated;  Var = E[X^2] - (E X)^2;  R(0) = E[X^2].

Q2
Question (word for word from the sheet): In an experiment of two fair dice, the process {X(t)} is
  defined as X(t) = sin(pi t) if the experiment shows a prime sum, and X(t) = 2t + 1 otherwise.
  Find the mean of the process. Is the process stationary?
Answer (from C_edpipe150_solution.py): E[X(t)] = (5/12) sin(pi t) + (7/12)(2t + 1); depends on t,
  so not stationary (sheet: not stationary).
New concepts: random process = a bundle of curves, one per outcome (medium);
  mean of a process = average across the bundle at one fixed t (light);
  stationary = no average drifts with t; a mean with t proves "not stationary" (light)
  Budget: 20 + 10 (count prime sums) + 10 (weights) + 60 + 30 + 30 + 10 (variant) = 170 s
  (mean of a process counted light: the viewer owns the mean of a discrete random variable)
Picture: the 6x6 dice grid (left of area()), the two curves sin(pi t) and 2t+1 on one pair of axes
  (right); a vertical slice at a fixed t. Question band on top; dots in a column at the far right;
  the mean line written under the axes.
Colours: teal = the wave sin(pi t), its prime cells and its weight 5/12; orange = the line 2t + 1,
  its non-prime cells and its weight 7/12; white = the mean.
Wrong move: "two curves, so half and half" -> fails: the grid shows 15 prime cells and 21 others.
Check: the slice at t = 0 gives mean 7/12, the slice at t = 1/2 gives 19/12: the mean moves.
-- cram --
Dots: TEST_DOTS (Q2 stops at dot 2).
Terms: random process (a bundle of possible curves, one chosen by chance); mean of the process
  (at one fixed t, the probability-weighted average across the curves); stationary (the process
  looks the same at every time: no average drifts as t moves); prime sum (2, 3, 5, 7, 11).
Letters: t fixed (the time we choose); the dice outcome random; X(t) random (it is the outcome's curve at t).
Shortcuts: "a mean that depends on t proves not stationary" holds always; the converse is false:
  a constant mean proves nothing yet.
Variants: (a) "prime sum" replaced by "sum 7": chance 1/6, mean (1/6) sin(pi t) + (5/6)(2t + 1),
  has t, not stationary. (b) mean at t = 1/2: 19/12.

Q3
Question: Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3
  with equal probabilities and random variable B taking values -1 and 1 with probabilities 1/4 and
  3/4 respectively. Test the process {X(t)} for stationarity.
Answer: E[X(t)] = 2 cos(lambda t) + (1/2) sin(lambda t); depends on t, not stationary (sheet: not stationary).
New concepts: a fixed number comes out of the average, E[A cos(lambda t)] = cos(lambda t) E[A] (light)
  Budget: 20 + 10 (the bundle) + 10 (E[A]) + 10 (E[B]) + 10 (stop) + 30 + 20 (two variants) = 110 s
Picture: the four curves, one per (A, B) pair (right); two small probability bar charts for A and B
  (left). The mean line under the curves.
Colours: purple = A and E[A]; green = B and E[B]; white = the mean.
Wrong move: "B is -1 or 1, so E[B] = 0" -> fails: B's bar chart has 3/4 on +1 and 1/4 on -1.
Check: mean 2 at t = 0, mean 1/2 at lambda t = pi/2, read off two slices of the four curves.
-- cram --
Dots: TEST_DOTS, stop at dot 2.
Terms: none new beyond Q2.
Letters: A, B random (picked once, then fixed for the whole curve); lambda, t fixed.
Shortcuts: E[sum] = sum of E: needs no condition; a fixed factor comes out of E because it does not
  change from outcome to outcome.
Variants: (a) B = -1 or 1 equally: E[B] = 0, mean 2 cos(lambda t), still has t, not stationary.
  (b) if E[A] = E[B] = 0 too, the mean is constant: go on to dot 3, as in Q5.

Q4 (i)
Question: Test the random process {X(t)} for WSS when X(t) = cos(lambda t + Y), where lambda is a
  constant and Y is uniform in (0, 2 pi).
Answer: E[X(t)] = 0; R(t1, t2) = (1/2) cos lambda(t1 - t2): WSS (sheet: WSS).
New concepts: autocorrelation R(t1, t2) = E[X(t1) X(t2)] (medium); WSS = constant mean and R through
  the gap tau = t1 - t2 only (medium); cos(c + Y) averages to 0 when Y covers whole turns (medium)
  Budget: 20 + 10 (set up the mean integral) + 10 (product-to-sum) + 60 + 60 + 60 + 10 (variant) = 230 s
Picture: the bundle of shifted cosines over t (right); for the hard step, one cos y curve over one
  full turn 0..2 pi with its area above and below the axis shaded (left). Working under the picture.
Colours: blue = the random letter Y and everything it shifts; yellow = the gap t1 - t2 / tau;
  red = the t1 + t2 part.
Wrong move: "E[cos(lt1+Y) cos(lt2+Y)] = E[cos(lt1+Y)] E[cos(lt2+Y)] = 0 x 0 = 0" -> fails: at t1 = t2
  the product is cos squared, never below the axis, so its average cannot be 0.
Check: at t1 = t2, R = 1/2, and the squared cosine on the picture swings between 0 and 1 around 1/2.
-- cram --
Dots: TEST_DOTS, all four.
Terms: WSS (constant mean, and the link between two times depends only on their gap);
  autocorrelation (multiply the values at two times, average over the random letter);
  tau (the gap t1 - t2); density of a uniform on (0, 2 pi) is 1/(2 pi) (owned).
Letters: Y random; lambda, t, t1, t2 fixed.
Shortcuts: E[UV] = E[U] E[V] only for independent U, V: these share Y, so not here.
  cos(c + kY) averages to 0 because kY covers whole turns of the circle.
Variants: Y uniform in (0, pi): mean = -(2/pi) sin(lambda t), has t, not WSS.

Q4 (ii)
Question: Test the random process {Y(t)} for WSS when Y(t) = X sin(lambda t), where lambda is a
  constant and X is uniform in (-1, 1).
Answer: mean 0 (passes); R = (1/3) sin(lt1) sin(lt2) = (1/6)[cos lambda(t1 - t2) - cos lambda(t1 + t2)]:
  not WSS (sheet: not WSS).
New concepts: the awkward case: a constant mean but an R with t1 + t2 -> not WSS (light)
  Budget: 20 + 10 (the bundle) + 10 (mean) + 10 (E[X^2]) + 10 (identity) + 10 (R) + 30 + 10 (variant) = 110 s
Picture: the bundle: sin(lambda t) stretched by heights X in (-1, 1) (right). Working left.
Colours: blue = X and E[X], E[X^2]; yellow = the gap term; red = the t1 + t2 term.
Wrong move: "the mean is constant, so WSS" -> fails on the bundle: at t = 0 every curve is at 0,
  a quarter turn later they spread from -1 to 1; the spread drifts.
Check: same gap 0 at two places: R = 0 at t = 0, R = 1/3 at lambda t = pi/2.
-- cram --
Dots: TEST_DOTS, all four; dot 4 has both kinds of term.
Terms: none new; "both kinds of term" = not WSS.
Letters: X random (not the X of part i); lambda, t fixed. Y(t) here is a process, not part i's Y.
Shortcuts: sin(lambda t) is fixed, so it comes out of E.
Variants: X uniform in (0, 1): E[X] = 1/2, mean (1/2) sin(lambda t), stop at dot 2, not WSS.

Q5
Question: Find auto correlation functions of the processes {X(t)} and {Y(t)} such that
  X(t) = A cos(lambda t) + B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t), where A and B
  are uncorrelated random variables taking value -4 and 4 with equal probabilities. Prove that {X(t)}
  and {Y(t)} are jointly WSS.
Answer: R_XX = R_YY = 16 cos lambda(t1 - t2) (sheet); R_XY = E[X(t1) Y(t2)] = 16 sin lambda(t1 - t2);
  means 0: jointly WSS.
New concepts: uncorrelated: E[AB] = E[A] E[B] (light); jointly WSS: both WSS and the cross-correlation
  depends only on the gap (medium)
  Budget: 20 + 10 (means) + 10 (expand) + 10 (cos difference) + 10 (R_YY) + 10 (R_XY) + 10 (sin difference)
  + 30 + 60 + 20 (variant) = 190 s
Picture: A's two values -4 and 4 on a number line with their squares landing on 16 (left);
  the 2x2 expansion grid of X(t1) X(t2) (right). Working under it.
Colours: purple = A, E[A], E[A^2]; green = B; yellow = the gap.
Wrong move: "E[A] = 0, so E[A^2] = 0" -> fails: -4 and 4 both square onto 16 on the number line.
Check: gap 0: R_XX = 16; at t = 0, X = A and A^2 = 16.
-- cram --
Dots: JOINT_DOTS = means; has t? stop; R_XX and R_YY; cross R_XY; only the gap? jointly WSS.
Terms: uncorrelated (the average of A B equals average of A times average of B);
  cross-correlation (X at t1 times Y at t2, averaged); jointly WSS.
Letters: A, B random; lambda, t1, t2 fixed.
Shortcuts: E[AB] = E[A]E[B] = 0 because A and B are uncorrelated, and only then.
  cos cos + sin sin = cos of the difference; sin cos - cos sin = sin of the difference (identities, always).
Variants: B takes -3 and 3: R_XX = 16 cos cos + 9 sin sin = 12.5 cos lambda(t1 - t2) + 3.5 cos lambda(t1 + t2):
  not WSS.

Q6
Question: If X(t) = A sin w(wt + theta), where A and w are constants and theta is a random variable
  uniformly distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).
  (Typo: the printed answer needs X(t) = A sin(wt + theta). Said in the video.)
Answer: R_YY(t1, t2) = (A^4/8){2 + cos 2w(t1 - t2)} (sheet).
New concepts: R of a square is not R squared: average the product, never square an average (light);
  remove the square first, sin^2 x = (1 - cos 2x)/2 (light)
  Budget: 20 + 10 (typo) + 10 (the bundle) + 10 (R of X, from Q4) + 10 (multiply out)
  + 10 (single cosines vanish) + 10 (product term) + 10 (assemble) + 30 + 30 + 20 (two variants) = 170 s
Picture: the bundle of Y curves A^2 sin^2(wt + theta): every curve sits on or above the axis (right).
Colours: blue = theta; yellow = the gap; red = the t1 + t2 / 4 theta part.
Wrong move: "R_Y = (R_X)^2 = (A^4/8)(1 + cos 2w tau)" -> fails: it hits 0 where cos 2w tau = -1, but
  every Y curve is above the axis, so the average of a product of two Y values is positive.
Check: the answer's smallest value is A^4/8 > 0, as the curves demand; at gap 0 it is 3A^4/8 = E[Y^2]
  (direct: A^4 E[sin^4] = 3A^4/8).
-- cram --
Dots: SQUARE_DOTS = remove the square; multiply out; average each term; read off the gap.
Terms: none new (autocorrelation from Q4).
Letters: theta random; A, omega, t1, t2 fixed.
Shortcuts: cos(c + 2 theta), cos(c + 4 theta) average to 0 because theta covers one full turn.
Variants: (a) theta uniform in (0, 2 pi): still one full turn, same answer. (b) E[Y(t)] = A^2/2,
  constant, and R through tau only: Y is WSS.

Q7
Question: If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the
  variance of X(1), X(2) and X(3). Also compute the second order moment about origin of X(1) + X(2) + X(3).
Answer: Var = 5 - 4 = 1 each; E[(X1 + X2 + X3)^2] = 39 + 4e^(-1/10) + 2e^(-1/5) (about 44.26) (sheet).
New concepts: R(0) = E[X^2] (light); variance = E[X^2] - (mean)^2 (light); the square of a sum is a
  3x3 grid of R at each gap (medium)
  Budget: 20 + 10 (R(0) = 5) + 10 (the three gaps) + 10 (add) + 30 + 30 + 60 + 20 (variant) = 190 s
Picture: the 3x3 grid, rows and columns X(1), X(2), X(3); each cell X(i) X(j), then R at gap |i - j|.
Colours: white = gap 0 (diagonal); yellow = gap 1; orange = gap 2.
Wrong move: "square each term: 3 x 5 = 15" -> fails: the grid has 9 cells, not 3.
Check: each cell is at least 4 = 2 x 2 (mean squared), so the total must be at least 36: 44.26 is.
-- cram --
Dots: MOMENT_DOTS = R at gap 0 = E[X^2]; variance = that minus mean squared; grid of the square;
  add the grid.
Terms: tau (the gap, from Q4); variance (how far X spreads round its mean); second order moment about
  origin (the average of the square, measured from 0); e^(-x) (exponential, read off a calculator).
Letters: X(1), X(2), X(3) random; tau, the times and the mean 2 fixed.
Shortcuts: E[X(i) X(j)] = R(|i - j|) because X is WSS; Var = E[X^2] - (E X)^2 always.
Variants: Var[X(1) + X(2)] = 10 + 2(4 + e^(-1/10)) - 16 = 2 + 2e^(-1/10) (about 3.81).
"""
from edpipe_kit import *
from C_edpipe150_solution import (
    PRIME_SUMS, N_PRIME, N_ALL, P_WAVE, P_LINE, M2_T0, M2_THALF, P_SEVEN,
    EA3, EB3, PB_NEG, PB_POS, M3_T0, M3_QUARTER,
    R4I_HALF, R4I_T0,
    EX2_4II, R4II_SIXTH, R4II_AT0, R4II_ATQ,
    A5, A5SQ, B5_VAR, B5_VAR_SQ,
    M7, R7_0, VAR7, M7_DIAG, M7_SUM, V7_SUM2,
)


def said(f):
    """A Fraction as it is spoken: '5 over 12', or a whole number."""
    return f"{f.numerator}" if f.denominator == 1 else f"{f.numerator} over {f.denominator}"


TEST_DOTS = ["find the mean", "has it got t? stop", "find the autocorrelation",
             "only t1 - t2? WSS"]
JOINT_DOTS = ["the means", "has it got t? stop", "R of X, R of Y", "cross: X(t1) Y(t2)",
              "only t1 - t2? jointly WSS"]
SQUARE_DOTS = ["remove the square", "multiply out", "average each term", "read off the gap"]
MOMENT_DOTS = ["R(0) = average of X squared", "variance = that - mean squared",
               "square of the sum: a grid", "add the grid"]

Q2 = ("2. In an experiment of two fair dice, the process {X(t)} is defined as X(t) = sin(pi t) if the "
      "experiment shows a prime sum, and X(t) = 2t + 1 otherwise. Find the mean of the process. "
      "Is the process stationary?")
Q2_SHORT = "Q2. Two dice: X(t) = sin(pi t) if prime sum, else 2t + 1. Mean? Stationary?"
Q3 = ("3. Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3 with "
      "equal probabilities and random variable B taking values -1 and 1 with probabilities 1/4 and 3/4 "
      "respectively. Test the process {X(t)} for stationarity.")
Q3_SHORT = "Q3. X(t) = A cos(lambda t) + B sin(lambda t). Stationary?"
Q4I = ("4. Test the random processes {X(t)} and {Y(t)} for WSS when: (i) X(t) = cos(lambda t + Y), where "
       "lambda is a constant and Y is uniform in (0, 2 pi).")
Q4I_SHORT = "Q4(i). X(t) = cos(lambda t + Y), Y uniform in (0, 2 pi). WSS?"
Q4II = ("4. (ii) Y(t) = X sin(lambda t), where lambda is a constant and X is uniform in (-1, 1).")
Q4II_SHORT = "Q4(ii). Y(t) = X sin(lambda t), X uniform in (-1, 1). WSS?"
Q5 = ("5. Find auto correlation functions of the processes {X(t)} and {Y(t)} such that X(t) = A cos(lambda t) "
      "+ B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t), where A and B are uncorrelated random "
      "variables taking value -4 and 4 with equal probabilities. Prove that {X(t)} and {Y(t)} are jointly WSS.")
Q5_SHORT = "Q5. X = A cos + B sin, Y = B cos - A sin. R's? Jointly WSS?"
Q6 = ("6. If X(t) = A sin w(wt + theta), where A and w are constants and theta is a random variable uniformly "
      "distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).")
Q6_SHORT = "Q6. X(t) = A sin(wt + theta), Y = X^2. R of Y?"
Q7 = ("7. If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the variance "
      "of X(1), X(2) and X(3). Also compute the second order moment about origin of X(1) + X(2) + X(3).")
Q7_SHORT = "Q7. WSS, mean 2, R(tau) = 4 + e^(-|tau|/10). Var X(1..3)? E[(X1+X2+X3)^2]?"


class S01_Q2_Dice(LessonScene):
    SECTION = "Q2: two dice, mean and stationary"
    NEW = ["random process: a bundle of curves, one per outcome",
           "mean of a process: average across the bundle at one fixed t",
           "stationary: no average drifts with t"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q2, short=Q2_SHORT, read=[
            "Question two. Roll two fair dice. If the sum is prime, X of t is sine of pi t.",
            "Otherwise X of t is 2 t plus 1. Find the mean of the process. Is it stationary?"])
        # SHOW: the 6 by 6 dice grid appears, left <- the two fair dice in the question
        with self.voice("Draw the dice first. Thirty six equally likely outcomes, one cell each."):
            pass
        # SHOW: one cell with sum 7 lit teal; the wave sin(pi t) drawn on the axes, right <- "sin(pi t) if prime"
        with self.voice("Say the dice show 7, a prime. Then X of t is sine of pi t at every time: this whole wave."):
            pass
        # SHOW: one cell with sum 8 lit orange; the line 2t + 1 drawn on the same axes <- "2t + 1 otherwise"
        with self.voice("Say they show 8, not prime. Then X of t is 2 t plus 1: this straight line."):
            pass
        # SHOW: label "random process: a bundle of curves" beside the two curves
        with self.voice("So one roll picks one whole curve. A random process is exactly this: "
                        "a bundle of possible curves, one picked by chance."):
            pass
        # SHOW: label "t: fixed, we choose it" on the time axis; "random: the dice" on the grid
        with self.voice("t is fixed: we choose the time. The dice are the random part, "
                        "so every average here is over the dice, never over t."):
            pass
        # SHOW: the four dots appear dim, far right <- TEST_DOTS
        with self.voice("Every question on this sheet runs these four steps, each saying when to stop. "
                        "Steps three and four get explained in question four."):
            pass
        # SHOW: dot 1 lit; a vertical slice at one t crosses the wave and the line <- the two curves
        with self.voice("Step one, the mean. Fix one time t and slice down through the bundle. "
                        "The slice hits the wave or the line."):
            pass
        # SHOW: label "mean = average across the slice" beside the slice
        with self.voice("The mean of the process is the average across that slice, "
                        "each curve weighted by how likely it is."):
            pass
        # SHOW (WRONG): "1/2 sin(pi t) + 1/2 (2t+1)" written under the axes <- the two curves
        with self.voice("Tempting: two curves, so half and half."):
            pass
        # SHOW (WRONG): the prime cells in the grid turn teal, the rest orange; the 1/2's crossed out <- the grid
        with self.voice(f"But count the grid. The prime sums {', '.join(map(str, PRIME_SUMS[:-1]))} and "
                        f"{PRIME_SUMS[-1]} fill only {N_PRIME} of the {N_ALL} cells. Not half."):
            pass
        # SHOW: 15/36 -> 5/12 under the teal cells, 21/36 -> 7/12 under the orange <- the cell counts
        with self.voice(f"So the wave has chance {said(P_WAVE)}, and the line has the rest, {said(P_LINE)}."):
            pass
        # SHOW: E[X(t)] = 5/12 sin(pi t) + 7/12 (2t + 1) written <- the two weights and the two curves
        with self.voice(f"Mean: {said(P_WAVE)} times sine pi t, plus {said(P_LINE)} times 2 t plus 1."):
            pass
        # SHOW: dot 2 lit; label "stationary: nothing drifts with t" by dot 2
        with self.voice("Now the question asks: stationary? That means the process looks the same at every time. "
                        "No average drifts as t moves."):
            pass
        # SHOW: the t's in the mean boxed one at a time
        with self.voice("So step two asks: has the mean got t in it? Yes."):
            pass
        # SHOW: the slice slides right; a white dot for the mean rides up with it <- the mean line
        with self.voice("Our mean changes as t moves, so the process is not stationary. Stop here."):
            pass
        # SHOW: dots 3 and 4 stay dim; small "only if the mean passes" beside them
        with self.voice("The rule: a mean with t proves not stationary. A constant mean would prove nothing yet; "
                        "then steps three and four."):
            pass
        # SHOW: the answer boxed: "E[X(t)] = ... ; not stationary" <- the mean line
        with self.voice("Answer: the mean is this formula, and the process is not stationary, "
                        "because the mean depends on t."):
            pass
        # SHOW (CHECK): slices at t = 0 and t = 1/2, mean values 7/12 and 19/12 written at them; tick
        with self.voice(f"Check on the picture. At t zero the mean is {said(M2_T0)}. "
                        f"At t one half it is {said(M2_THALF)}. It moved."):
            pass
        # HOLD: the boxed answer, dots 1 and 2 lit
        self.hold()
        # SHOW: variant line under the answer: "sum 7: 1/6 sin(pi t) + 5/6 (2t+1)" <- 6 cells of sum 7
        with self.voice(f"Exam twist: if the rule were sum equals 7, six cells, the chance is {said(P_SEVEN)}. "
                        "The mean still has t. Not stationary."):
            pass


class S02_Q3_TwoCoins(LessonScene):
    SECTION = "Q3: A cos + B sin, stationary?"
    NEW = ["a fixed number comes out of the average"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q3, short=Q3_SHORT, read=[
            "Question three. X of t is A cos lambda t plus B sin lambda t.",
            "A is 1 or 3, equally likely. B is minus 1 with chance one quarter, "
            "1 with chance three quarters.",
            "Test the process for stationarity."])
        # SHOW: bar charts for A and B appear, left <- the values and chances in the question
        with self.voice("A and B are random: picked once, then held for the whole curve. "
                        "Lambda and t are fixed numbers."):
            pass
        # SHOW: the four curves, one per (A, B) pair, right <- the bar charts
        with self.voice("Two values of A, two of B: a bundle of four curves."):
            pass
        # SHOW: the four dots appear, dot 1 lit <- TEST_DOTS from question two
        with self.voice("Same four steps as question two. Step one, the mean."):
            pass
        # SHOW: E[X(t)] = E[A cos(lambda t)] + E[B sin(lambda t)] written
        with self.voice("The average of a sum splits into a sum of averages. That needs no condition."):
            pass
        # SHOW: cos(lambda t) slides out in front of E[ ]; same for sin(lambda t): E[A] cos + E[B] sin
        with self.voice("At our fixed t, cos lambda t is one number on every curve, so it comes straight out. "
                        "Only A and B stay inside."):
            pass
        # SHOW: E[A] = (1 + 3)/2 = 2 under A's bar chart <- A's two bars
        with self.voice(f"Average of A: 1 and 3, equally likely, so {EA3}. Easy."):
            pass
        # SHOW (WRONG): "E[B] = 0" written under B's chart <- B's values -1 and 1
        with self.voice("Tempting: B is minus 1 or 1, so its average is 0."):
            pass
        # SHOW (WRONG): B's bars boxed: 1/4 on -1, 3/4 on +1; "E[B] = 0" crossed out
        with self.voice("But look at the bars. They are not equal: three quarters of the weight sits on plus 1."):
            pass
        # SHOW: E[B] = -1(1/4) + 1(3/4) = 1/2 <- B's two bars
        with self.voice(f"So the average of B is minus {said(PB_NEG)} plus {said(PB_POS)}, which is {said(EB3)}."):
            pass
        # SHOW: E[X(t)] = 2 cos(lambda t) + 1/2 sin(lambda t) <- E[A] and E[B] slide into place
        with self.voice(f"Mean: {EA3} cos lambda t, plus {said(EB3)} sin lambda t."):
            pass
        # SHOW: dot 2 lit; the t's boxed; the answer boxed "not stationary"
        with self.voice("Step two: has it got t? Yes. Stop: not stationary."):
            pass
        # SHOW (CHECK): slices of the four curves at t = 0 and at lambda t = pi/2; means 2 and 1/2; tick
        with self.voice(f"Check on the bundle: at t zero the mean is {M3_T0}. At lambda t equal pi over 2, "
                        f"it is {said(M3_QUARTER)}. It drifts."):
            pass
        # HOLD: the boxed answer
        self.hold()
        # SHOW: variant line: "B = -1, 1 equally: E[B] = 0, mean 2 cos(lambda t)"
        with self.voice(f"Exam twist: B is minus 1 or 1 equally. Its average is 0, "
                        f"so the mean is {EA3} cos lambda t. Still t: not stationary."):
            pass
        # SHOW: second variant: "E[A] = E[B] = 0 -> mean constant -> dot 3"
        with self.voice("If A also averaged 0, the mean would be constant. Then do not stop: "
                        "go on to step three, as in question five."):
            pass


class S03_Q4_ShiftedCos(LessonScene):
    SECTION = "Q4(i): cos(lambda t + Y), WSS?"
    NEW = ["autocorrelation: the average of X(t1) times X(t2)",
           "WSS: constant mean, autocorrelation through the gap only",
           "cos(c + Y) averages to 0 when Y covers whole turns"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q4I, short=Q4I_SHORT, read=[
            "Question four, part one. X of t is cos of lambda t plus Y.",
            "Lambda is a constant, and Y is uniform between 0 and 2 pi. Test X for wide-sense stationarity."])
        # SHOW: label "WSS = wide-sense stationary" under the question
        with self.voice("Wide-sense stationary, WSS for short, is a lighter test than stationary. "
                        "It checks only two things."):
            pass
        # SHOW: two lines under it: "1. mean constant", "2. link between two times: gap only"
        with self.voice("One, the mean is a constant. Two, the link between two times depends only "
                        "on the gap between them, not on where they are."):
            pass
        # SHOW: the four dots, dim <- TEST_DOTS; dot 4 now reads its full rule
        with self.voice("Our four dots test exactly these. Steps one and two check the mean; "
                        "steps three and four check the link."):
            pass
        # SHOW: the bundle of shifted cosines, right; Y coloured blue <- cos(lambda t + Y), Y in (0, 2 pi)
        with self.voice("Y is the random one. Each Y slides the cosine sideways, "
                        "so the bundle is every shift up to one full turn."):
            pass
        # SHOW: "lambda, t: fixed" label on the time axis
        with self.voice("Lambda and t are fixed numbers. So every average here is over Y."):
            pass
        # SHOW: dot 1 lit; E[X(t)] = (1/(2 pi)) integral_0^{2 pi} cos(lambda t + y) dy written
        with self.voice("Step one, the mean. Y is uniform on 0 to 2 pi: density 1 over 2 pi. "
                        "Integrate cos lambda t plus y, times that."):
            pass
        # SHOW: a cos y curve over 0..2 pi appears left, alone <- the integral with t = 0
        with self.voice("Start with the simplest time, t equal to 0. Then it is the average of cos y "
                        "over one full turn."):
            pass
        # SHOW: area above the axis shaded, then area below shaded the same size
        with self.voice("The part above the axis and the part below are the same size. They cancel. "
                        "The average is 0."):
            pass
        # SHOW: the curve slides sideways by lambda t; the window 0..2 pi stays put <- lambda t
        with self.voice("Now any t. Lambda t only slides the curve sideways."):
            pass
        # SHOW: the window still holds one full turn; shading above and below again equal
        with self.voice("The window still holds exactly one full turn, so above and below still cancel."):
            pass
        # SHOW: the integral evaluated: sin(lambda t + 2 pi) - sin(lambda t) = 0 <- the integral above
        with self.voice("By integration: sine of lambda t plus 2 pi, minus sine of lambda t. "
                        "Sine repeats every 2 pi, so that is 0."):
            pass
        # SHOW: a slice across the bundle at one t; its dots spread evenly round 0
        with self.voice("On the bundle: slice at any time, and the values spread evenly around 0."):
            pass
        # SHOW: "E[X(t)] = 0" boxed; dot 2 ticks
        with self.voice("So the mean is 0 at every time. No t. Step two passes, so we go on."):
            pass
        # SHOW: dot 3 lit; two slices at t1 and t2 on one curve, their two values marked <- the bundle
        with self.voice("Step three, the autocorrelation. Pick two times, t1 and t2. "
                        "On each curve, multiply its value at t1 by its value at t2."):
            pass
        # SHOW: R(t1, t2) = E[cos(lambda t1 + Y) cos(lambda t2 + Y)] written <- the two slices
        with self.voice("Then average that product over Y. It says how the value at one time "
                        "is tied to the value at the other."):
            pass
        # SHOW (WRONG): "= E[cos(..t1..)] E[cos(..t2..)] = 0 x 0 = 0" written <- the mean just found
        with self.voice("Tempting: split it into two averages. Each one is 0, so the answer is 0."):
            pass
        # SHOW (WRONG): t2 slides onto t1; the product curve becomes cos squared, all above the axis; split crossed out
        with self.voice("But both factors use the same Y. Put t1 equal to t2: the product is a square, "
                        "never negative, so its average cannot be 0."):
            pass
        # SHOW: label "split only if independent" by the crossed line
        with self.voice("Splitting the average of a product needs independent factors. "
                        "These share Y, so we may not split."):
            pass
        # SHOW: identity cos a cos b = 1/2 [cos(a - b) + cos(a + b)] written in the toolkit corner
        with self.voice("Instead, turn the product into a sum. cos a cos b is half of cos of a minus b, "
                        "plus cos of a plus b."):
            pass
        # SHOW: a - b = lambda(t1 - t2) under the identity, yellow <- the two angles
        with self.voice("Here a minus b is lambda times t1 minus t2. The Y's cancel, "
                        "so this part is a fixed number."):
            pass
        # SHOW: 1/2 cos lambda(t1 - t2) slides out of the average
        with self.voice("A fixed number comes out of the average unchanged: half cos lambda times t1 minus t2."):
            pass
        # SHOW: a + b = lambda(t1 + t2) + 2Y, red <- the two angles
        with self.voice("And a plus b is lambda times t1 plus t2, plus 2 Y. That part still has Y in it."):
            pass
        # SHOW: the 0..2 pi window: 2Y makes two full turns; above and below cancel; the red term -> 0
        with self.voice("As Y runs once round, 2 Y runs twice round: whole turns again, so it averages to 0."):
            pass
        # SHOW: R(t1, t2) = 1/2 cos lambda(t1 - t2) written <- the two parts
        with self.voice(f"So the autocorrelation is {said(R4I_HALF)} cos lambda times t1 minus t2."):
            pass
        # SHOW: dot 4 lit; t1 - t2 relabelled tau in place, yellow
        with self.voice("Step four. Call the gap t1 minus t2 tau. R depends only on tau, "
                        "with no t1 plus t2 anywhere."):
            pass
        # SHOW: answer boxed: "mean 0, R = 1/2 cos(lambda tau): WSS"
        with self.voice("Answer: the mean is constant and R depends only on the gap. X is WSS."):
            pass
        # SHOW (CHECK): t1 = t2 on the picture: the squared cosine, swinging 0 to 1 round the line 1/2; tick
        with self.voice(f"Check with t1 equal to t2: R is {said(R4I_T0)}. The squared cosine swings "
                        f"from 0 to 1, evenly around one half. Agrees."):
            pass
        # HOLD: the boxed answer, all four dots lit
        self.hold()
        # SHOW: variant line: "Y in (0, pi): mean = -(2/pi) sin(lambda t): not WSS"
        with self.voice("Exam twist: Y uniform on 0 to pi, half a turn. Nothing cancels: "
                        "the mean is minus 2 over pi sin lambda t. Not WSS."):
            pass


class S04_Q4_StretchedSine(LessonScene):
    SECTION = "Q4(ii): X sin(lambda t), WSS?"
    NEW = ["mean passes but R has t1 + t2: not WSS"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q4II, short=Q4II_SHORT, read=[
            "Part two. Y of t is X times sin lambda t. Lambda is a constant, X is uniform between minus 1 and 1.",
            "Is it WSS?"])
        # SHOW: the bundle: one sine wave at heights X from -1 to 1, right; X coloured blue
        with self.voice("X is the random one: it stretches one sine wave to a random height. "
                        "This Y is a new process, not part one's Y."):
            pass
        # SHOW: dots, dot 1 lit; E[Y(t)] = sin(lambda t) E[X] = 0 <- X uniform on (-1, 1), centred on 0
        with self.voice("Same four steps. Mean: sin lambda t is fixed and comes out. "
                        "X is centred on 0, so the mean is 0."):
            pass
        # SHOW: dot 2 ticks
        with self.voice("No t. Step two passes."):
            pass
        # SHOW (WRONG): "mean constant, so WSS" written beside dot 2
        with self.voice("Tempting: the mean is constant, so it is WSS. Stop here."):
            pass
        # SHOW (WRONG): slice at t = 0: all curves meet at 0; slice a quarter turn later: spread -1 to 1; crossed out
        with self.voice("But look at the bundle. At t zero every curve is at 0; a quarter turn later "
                        "they spread from minus 1 to 1."):
            pass
        # SHOW (WRONG): the two slices boxed; label "mean passes: go on to step 3"
        with self.voice("The spread drifts with t. A constant mean is only the first check."):
            pass
        # SHOW: dot 3 lit; R = E[X sin(lambda t1) X sin(lambda t2)] = E[X^2] sin(lambda t1) sin(lambda t2)
        with self.voice("Step three. Multiply Y at t1 by Y at t2. The sines are fixed and come out, "
                        "leaving the average of X squared."):
            pass
        # SHOW: E[X^2] = integral_{-1}^{1} x^2 (1/2) dx = 1/3 <- X's density 1/2 on (-1, 1)
        with self.voice(f"X spreads over a width of 2, so its density is one half. "
                        f"Integrate x squared times that, minus 1 to 1: {said(EX2_4II)}."):
            pass
        # SHOW: identity sin a sin b = 1/2 [cos(a - b) - cos(a + b)] in the toolkit corner
        with self.voice("To see the gap, use sin a sin b: half of cos of a minus b, "
                        "minus cos of a plus b."):
            pass
        # SHOW: R = 1/6 [cos lambda(t1 - t2) - cos lambda(t1 + t2)]; gap term yellow, sum term red
        with self.voice(f"So R is {said(R4II_SIXTH)} of cos lambda tau, minus cos lambda times t1 plus t2."):
            pass
        # SHOW: dot 4 lit; the red t1 + t2 term boxed
        with self.voice("Step four. Only the gap? No: the second term has t1 plus t2. "
                        "If both kinds appear, the answer is not WSS."):
            pass
        # SHOW: answer boxed "not WSS"
        with self.voice("Answer: not WSS. The mean passes, the autocorrelation fails."):
            pass
        # SHOW (CHECK): gap 0 at t = 0 (R = 0) and at lambda t = pi/2 (R = 1/3), marked on the bundle; tick
        with self.voice(f"Check, both at gap zero. At t zero R is {R4II_AT0}; "
                        f"a quarter turn later it is {said(R4II_ATQ)}. Not just the gap."):
            pass
        # HOLD: the boxed answer, both terms visible
        self.hold()
        # SHOW: variant line "X uniform (0, 1): E[X] = 1/2, mean (1/2) sin(lambda t): stop at step 2"
        with self.voice("Exam twist: X uniform on 0 to 1. Its average is one half, "
                        "so the mean is half sin lambda t. Stop at step two."):
            pass


class S05_Q5_JointlyWSS(LessonScene):
    SECTION = "Q5: autocorrelations, jointly WSS"
    NEW = ["uncorrelated: the average of A B equals E[A] E[B]",
           "jointly WSS: both WSS, and the cross-correlation depends only on the gap"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q5, short=Q5_SHORT, read=[
            "Question five. X of t is A cos lambda t plus B sin lambda t.",
            "Y of t is B cos lambda t minus A sin lambda t. "
            "A and B are uncorrelated, each minus 4 or 4, equally likely.",
            "Find the autocorrelations, and prove X and Y are jointly WSS."])
        # SHOW: "A, B: random; lambda, t: fixed" under the question
        with self.voice("A and B are random. Lambda and the times are fixed."):
            pass
        # SHOW: label "jointly WSS = X WSS, Y WSS, cross link: gap only"
        with self.voice("Jointly WSS means three things. X is WSS, Y is WSS, "
                        "and X at one time links to Y at another through the gap only."):
            pass
        # SHOW: five dots, dim <- JOINT_DOTS
        with self.voice("So the same steps for X, then for Y, then once across X and Y."):
            pass
        # SHOW: dot 1 lit; number line with -4 and 4, E[A] = 0, E[B] = 0 <- the values in the question
        with self.voice("Step one, the means. A is minus 4 or 4 equally, so its average is 0. Same for B."):
            pass
        # SHOW: E[X(t)] = 0, E[Y(t)] = 0; dot 2 ticks
        with self.voice("Cos and sin are fixed and come out, leaving 0 times each. Both means are 0. No t: pass."):
            pass
        # SHOW: dot 3 lit; 2x2 grid of X(t1) X(t2): A^2 c1 c2 | A B c1 s2 / B A s1 c2 | B^2 s1 s2
        with self.voice("Step three, R of X. Multiply X at t1 by X at t2. Four terms: A squared, B squared, "
                        "and two with A times B."):
            pass
        # SHOW: label "uncorrelated: E[AB] = E[A] E[B]" beside the AB cells
        with self.voice("Uncorrelated means exactly this: the average of A times B equals average of A "
                        "times average of B."):
            pass
        # SHOW: the two AB cells -> 0 x 0 = 0, dimmed <- E[A] = E[B] = 0 above
        with self.voice("That is 0 times 0, so both A B terms vanish. This works only because "
                        "the sheet says uncorrelated."):
            pass
        # SHOW (WRONG): "E[A^2] = 0" written in the A^2 cell <- E[A] = 0
        with self.voice("Tempting: A averages 0, so A squared averages 0 too."):
            pass
        # SHOW (WRONG): on the number line, -4 and 4 each square onto 16; "E[A^2] = 0" crossed out
        with self.voice(f"But square each value. Minus {A5} squared is {A5SQ}, and {A5} squared is {A5SQ}. "
                        f"A squared is always {A5SQ}."):
            pass
        # SHOW: E[A^2] = 16, E[B^2] = 16 written in the two square cells <- the number line
        with self.voice(f"So A squared averages {A5SQ}, and B squared too."):
            pass
        # SHOW: R_XX = 16 (cos cos + sin sin), then = 16 cos lambda(t1 - t2), yellow gap
        with self.voice(f"Left: {A5SQ} times cos cos plus sin sin. "
                        "Identity: cos a cos b plus sin a sin b is cos of a minus b."):
            pass
        # SHOW: = 16 cos lambda(t1 - t2), yellow gap <- the identity applied in place
        with self.voice(f"So R of X is {A5SQ} cos lambda times t1 minus t2."):
            pass
        # SHOW: R_YY's grid beside it: same squares, AB cells -> 0 <- Y's formula
        with self.voice("Y has the same pieces with A and B swapped. Its A B terms vanish too, "
                        "and the squares give 16 again."):
            pass
        # SHOW: R_YY = 16 cos lambda(t1 - t2); dot 3 ticks
        with self.voice(f"So R of Y is also {A5SQ} cos lambda tau. X and Y are each WSS."):
            pass
        # SHOW: dot 4 lit; grid of X(t1) Y(t2): A B c1 c2 | -A^2 c1 s2 / B^2 s1 c2 | -A B s1 s2
        with self.voice("Step four, the cross-correlation: X at t1 times Y at t2, averaged. "
                        "Multiply out: again four terms."):
            pass
        # SHOW: the AB cells dim to 0; 16 s1 c2 - 16 c1 s2 left
        with self.voice(f"The A B terms vanish again. Left: {A5SQ} sin cos, minus {A5SQ} cos sin."):
            pass
        # SHOW: = 16 sin lambda(t1 - t2), yellow gap
        with self.voice("Identity: sin a cos b minus cos a sin b is sin of a minus b."):
            pass
        # SHOW: = 16 sin lambda(t1 - t2), yellow gap <- the identity applied in place
        with self.voice(f"So the cross-correlation is {A5SQ} sin lambda times t1 minus t2. Only the gap."):
            pass
        # SHOW: dot 5; answer boxed: R_XX = R_YY = 16 cos(lambda tau), R_XY = 16 sin(lambda tau): jointly WSS
        with self.voice("Answer: both autocorrelations are 16 cos lambda tau, and the cross one is "
                        "16 sin lambda tau. All gap only: jointly WSS."):
            pass
        # SHOW (CHECK): gap 0: R_XX = 16; at t = 0, X = A, and the number line shows A^2 = 16; tick
        with self.voice(f"Check at gap zero: R of X is {A5SQ}. At t zero, X is just A, "
                        f"and A squared is {A5SQ}. Agrees."):
            pass
        # HOLD: the boxed answer, all dots lit
        self.hold()
        # SHOW: variant: "B = -3 or 3: R_XX = 16 c1 c2 + 9 s1 s2"
        with self.voice(f"Exam twist: B is minus {B5_VAR} or {B5_VAR}. B squared gives {B5_VAR_SQ}, "
                        f"so R of X is {A5SQ} cos cos plus {B5_VAR_SQ} sin sin."):
            pass
        # SHOW: that line rewritten with a t1 + t2 term, red; "not WSS"
        with self.voice("Unequal numbers do not make a cos of the difference: a t1 plus t2 term is left. Not WSS."):
            pass


class S06_Q6_Squared(LessonScene):
    SECTION = "Q6: autocorrelation of X squared"
    NEW = ["R of a square is not R squared: average the product",
           "remove the square first: sin squared = (1 - cos 2x)/2"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q6, short=Q6_SHORT, read=[
            "Question six. X of t is A sin of omega t plus theta. A and omega are constants;",
            "theta is uniform between minus pi and pi. Find the autocorrelation of Y of t, which is X of t squared."])
        # SHOW: the printed "sin w(wt + theta)" boxed; corrected "sin(wt + theta)" beside it
        with self.voice("The sheet prints sin omega of omega t plus theta. That is a typo: "
                        "the printed answer needs sin of omega t plus theta."):
            pass
        # SHOW: "theta: random; A, omega, times: fixed"
        with self.voice("Theta is the only random letter. A, omega and the times are fixed, "
                        "so they come out of every average."):
            pass
        # SHOW: bundle of Y curves A^2 sin^2(wt + theta), all on or above the axis, right
        with self.voice("The bundle: each theta shifts the curve, and squaring folds every dip up. "
                        "Every Y curve sits on or above the axis."):
            pass
        # SHOW (WRONG): "R_X = (A^2/2) cos(w tau)", then "R_Y = (R_X)^2 = (A^4/8)(1 + cos 2w tau)"
        with self.voice("We want R of Y. Tempting: take R of X, which is A squared over 2 cos omega tau, "
                        "like question four, and square it."):
            pass
        # SHOW (WRONG): tau where cos 2w tau = -1 marked; the wrong formula reads 0 there
        with self.voice("That gives A to the 4 over 8, times 1 plus cos 2 omega tau, "
                        "which hits 0 where that cos is minus 1."):
            pass
        # SHOW (WRONG): two Y values, both above the axis, multiplied: positive; the wrong line crossed out
        with self.voice("But two Y values above the axis multiply to a positive number. "
                        "Their average cannot be 0. Squaring R is wrong."):
            pass
        # SHOW: four dots appear, dot 1 lit <- SQUARE_DOTS
        with self.voice("The right way, four steps. First remove the square, so only plain cosines are left."):
            pass
        # SHOW: sin^2 x = (1 - cos 2x)/2 in the toolkit corner, then Y(t) = (A^2/2)(1 - cos(2wt + 2 theta))
        with self.voice("Sin squared x is half of 1 minus cos 2 x."):
            pass
        # SHOW: Y(t) = (A^2/2)(1 - cos(2wt + 2 theta)) <- X(t) squared, with the identity
        with self.voice("So Y is A squared over 2, times 1 minus cos of 2 omega t plus 2 theta."):
            pass
        # SHOW: dot 2 lit; R_Y = (A^4/4)(1 - E c1 - E c2 + E[c1 c2]) <- Y(t1) times Y(t2)
        with self.voice("Step two. Multiply Y at t1 by Y at t2. A to the 4 over 4 is fixed, so it comes out."):
            pass
        # SHOW: the bracket expands: 1 - c1 - c2 + c1 c2, each term in its own place
        with self.voice("Inside: 1, minus the two cosines, plus their product."):
            pass
        # SHOW: dot 3 lit; E c1, E c2 -> 0, struck <- the whole-turns rule from question four
        with self.voice("Step three. Theta covers one full turn, so 2 theta covers two. "
                        "Each single cosine averages to 0."):
            pass
        # SHOW: E[c1 c2] -> 1/2 cos 2w(t1 - t2) + 1/2 E[cos(... + 4 theta)], last part -> 0, yellow gap
        with self.voice("The product, by cos a cos b: the difference part is half cos 2 omega tau. "
                        "The sum part has 4 theta, so 0."):
            pass
        # SHOW: dot 4 lit; R_Y = (A^4/4)(1 + 1/2 cos 2w tau) = (A^4/8)(2 + cos 2w(t1 - t2)), boxed
        with self.voice("Together: A to the 4 over 4, times 1 plus half that cos. "
                        "That is A to the 4 over 8, times 2 plus cos."):
            pass
        # SHOW: tau replaced by t1 - t2 in place; tick beside the sheet's printed answer
        with self.voice("Step four: only the gap t1 minus t2. This matches the sheet's answer."):
            pass
        # SHOW (CHECK): the answer's lowest value A^4/8 marked above 0 beside the Y bundle; tick
        with self.voice("Check on the picture: its smallest value is A to the 4 over 8, above 0, "
                        "as curves above the axis demand."):
            pass
        # HOLD: the boxed answer, dots lit
        self.hold()
        # SHOW: variant: "theta in (0, 2 pi): same answer"
        with self.voice("Exam twist: theta uniform on 0 to 2 pi. Still one full turn, so the same answer."):
            pass
        # SHOW: variant: "E[Y(t)] = A^2/2: constant; R gap only: Y is WSS"
        with self.voice("Or: is Y WSS? Its mean is A squared over 2, a constant, and R depends only on tau. Yes."):
            pass


class S07_Q7_Moments(LessonScene):
    SECTION = "Q7: variance and second moment"
    NEW = ["R at gap 0 is the average of X squared",
           "variance: average of the square minus the square of the mean",
           "the square of a sum: a grid of R at each gap"]

    def construct(self):
        # SHOW: question band <- the sheet
        self.ask(Q7, short=Q7_SHORT, read=[
            "Question seven. X is WSS, with mean 2 and autocorrelation 4 plus e to the minus mod tau over 10.",
            "Find the variance of X at times 1, 2 and 3.",
            "Then the second order moment about the origin of their sum."])
        # SHOW: "tau = gap between two times (fixed)"; "X(1), X(2), X(3): random"
        with self.voice("Tau is the gap between two times, a fixed number. X at each time is random."):
            pass
        # SHOW: four dots, dim <- MOMENT_DOTS
        with self.voice("Four steps: R at gap 0, then the variance, then a grid for the square of the sum, "
                        "then add the grid."):
            pass
        # SHOW: dot 1 lit; R(tau) = E[X(t) X(t + tau)], tau slides to 0: E[X(t)^2]
        with self.voice("Step one. R is the average of X at one time times X at another. "
                        "Make the gap 0: both times are the same."):
            pass
        # SHOW: R(0) = 4 + e^0 = 5 <- the R formula in the question
        with self.voice(f"Then it is the average of X squared. Here R of 0 is 4 plus e to the 0, "
                        f"which is {R7_0}."):
            pass
        # SHOW: dot 2 lit; "variance: spread round the mean" label; Var = E[X^2] - (E X)^2
        with self.voice("Step two, the variance: how far X spreads around its mean. "
                        "It is the average of X squared, minus the mean squared."):
            pass
        # SHOW: Var = 5 - 2^2 = 1 <- R(0) and the mean from the question
        with self.voice(f"{R7_0} minus {M7} squared is {VAR7}."):
            pass
        # SHOW: Var X(1) = Var X(2) = Var X(3) = 1, boxed
        with self.voice(f"WSS means the mean and R(0) are the same at every time, "
                        f"so X at 1, 2 and 3 all have variance {VAR7}."):
            pass
        # SHOW: dot 3 lit; E[(X1 + X2 + X3)^2] written
        with self.voice("Step three. Second order moment about the origin means the average of the square, "
                        "measured from 0. Here, of X1 plus X2 plus X3."):
            pass
        # SHOW (WRONG): "X1^2 + X2^2 + X3^2 -> 3 x 5 = 15" written
        with self.voice(f"Tempting: square each term and add. Three times {R7_0} is {M7_DIAG}."):
            pass
        # SHOW (WRONG): the 3x3 grid appears, rows and columns X(1), X(2), X(3); 3 diagonal vs 9 cells; crossed out
        with self.voice("But a square of a sum is every term times every term: a 3 by 3 grid. "
                        "Nine products, not three."):
            pass
        # SHOW: each cell X(i) X(j) relabelled R(|i - j|) <- the row and column times
        with self.voice("Rows and columns are times 1, 2 and 3. Because X is WSS, "
                        "each cell averages to R at that cell's gap."):
            pass
        # SHOW: diagonal cells -> 5, white
        with self.voice(f"On the diagonal the gap is 0: three cells of {R7_0}."):
            pass
        # SHOW: the four cells next to the diagonal -> 4 + e^(-1/10), yellow
        with self.voice("Next to the diagonal the gap is 1: four cells of 4 plus e to the minus 1 tenth."):
            pass
        # SHOW: the two far corners -> 4 + e^(-1/5), orange
        with self.voice("In the two far corners the gap is 2: two cells of 4 plus e to the minus 1 fifth."):
            pass
        # SHOW: dot 4 lit; sum written: 15 + (16 + 4e^(-1/10)) + (8 + 2e^(-1/5)) <- the three cell groups
        with self.voice(f"Add the grid: {M7_DIAG}, plus 16 plus 4 e to the minus 1 tenth, "
                        f"plus 8 plus 2 e to the minus 1 fifth."):
            pass
        # SHOW: = 39 + 4e^(-1/10) + 2e^(-1/5) ~ 44.26, boxed
        with self.voice(f"Total: 39 plus 4 e to the minus 1 tenth plus 2 e to the minus 1 fifth, "
                        f"about {M7_SUM:.2f}."):
            pass
        # SHOW (CHECK): every cell >= 4 = 2 x 2; 9 x 4 = 36 <= 44.26; tick
        with self.voice(f"Check on the grid: every cell is at least 4, the mean squared. Nine cells give at least 36, "
                        f"and {M7_SUM:.2f} is more."):
            pass
        # HOLD: both boxed answers, all dots lit
        self.hold()
        # SHOW: variant: grid 2x2 for X(1) + X(2): 10 + 2(4 + e^(-1/10)) - 4^2
        with self.voice("Exam twist: the variance of X1 plus X2. Its 2 by 2 grid gives 10, "
                        "plus twice 4 plus e to the minus 1 tenth."):
            pass
        with self.voice("Its mean is 4, so subtract 4 squared."):
            pass
        with self.voice(f"That leaves 2 plus 2 e to the minus 1 tenth, about {V7_SUM2:.2f}."):
            pass
