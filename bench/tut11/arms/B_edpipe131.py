"""Random processes: mean, stationarity, autocorrelation, WSS (Tutorial Sheet 11, Q2 to Q7).

Brief: 720p, beginner pace, narration on. Baseline: basic probability (mean of a discrete random
variable, uniform distribution) and high-school maths; nothing about random processes.
Goal: exam tomorrow; must solve questions like Q2 to Q7. Q1 (define and classify) and Q8 (random
walk to Wiener process, a proof) are outside that goal and are left out; Q2 teaches what a random
process is, which is the part of Q1 the other questions need.

Q2
Question (word for word from the sheet): In an experiment of two fair dice, the process {X(t)} is
          defined as X(t) = sin(pi t) if the experiment shows a prime sum, and X(t) = 2t + 1
          otherwise. Find the mean of the process. Is the process stationary?
Answer (from tut11_solution.py): E[X(t)] = (5/12) sin(pi t) + (7/12)(2t + 1); it depends on t
          (7/12 at t = 0, 19/12 at t = 1/2), so not stationary.
New concepts: random process = one outcome gives a whole path; at a fixed t it is a random
              variable (medium); mean of a process E[X(t)], a function of t (light);
              stationary = same statistics at every time, so a mean that moves with t means not
              stationary (medium)                                            Budget: 20 + 60 + 30 + 60 + 10 (count primes) + 10 (simplify) = 190 s
Picture: the 6x6 grid of dice sums, left of area(); right: t-axis with the two paths sin(pi t) and
         2t + 1, a vertical cut at t = 1/2, later the mean curve. Working column under the paths.
Colours: violet = prime sum (its 15 cells, its path sin(pi t), its chance 5/12); orange = other sums
         (21 cells, the line 2t + 1, chance 7/12); white = the mean curve and its dots.
Wrong move: (mean) plain average (1 + 2)/2 of the two path values - fails: the grid has 15 violet
            and 21 orange cells, not half and half. (stationary) "the dice never change, so it is
            stationary" - fails: the two white mean dots at t = 0 and t = 1/2 sit at different heights.
Check: at t = 0 the paths are at 0 and 1; 21/36 of 1 = 7/12 lands on the mean dot at t = 0.

Q3
Question: Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3
          with equal probabilities and random variable B taking values -1 and 1 with probabilities
          1/4 and 3/4 respectively. Test the process {X(t)} for stationarity.
Answer: E[X(t)] = 2 cos(lambda t) + (1/2) sin(lambda t), depends on t: not stationary.
New concepts: mean of a sum = sum of the means, fixed numbers come outside (light)
              Budget: 20 + 30 + 10 (E[A]) + 10 (E[B]) + 10 (two times compared) = 80 s
Picture: two bar charts top left (A: bars at 1 and 3; B: short bar at -1, tall bar at 1); the four
         sample paths (one per A, B pair) over one turn of lambda t on the right; working under them.
Colours: teal = A (bars, E[A] = 2, its term); orange = B (bars, E[B] = 1/2, its term).
Wrong move: E[B] = (-1 + 1)/2 = 0 - fails: B's bar at 1 is three times the bar at -1.
Check: at t = 0 the four paths sit at A's values 1, 1, 3, 3 (average 2); a quarter turn later at
       B's values, weighted 1/4 and 3/4, average 1/2. Both match the mean curve.

Q4 (i)
Question: Test the random processes {X(t)} and {Y(t)} for WSS when: (i) X(t) = cos(lambda t + Y),
          where lambda is a constant and Y is uniform in (0, 2 pi).
Answer: E[X(t)] = 0; R(t1, t2) = (1/2) cos lambda(t1 - t2), depends only on the gap: WSS.
New concepts: a uniform angle on a circle: E[cos(c + Y)] = 0 for any fixed c (medium);
              autocorrelation R(t1, t2) = E[X(t1) X(t2)] (medium);
              WSS = constant mean and R depending only on the gap t1 - t2 (hard)
              Budget: 20 + 60 + 60 + 120 + 10 (product formula) = 270 s
Picture: the unit circle left, angle Y from the x-axis, the point at angle lambda t + Y and its
         horizontal position = X(t); the WSS test list and working right.
Colours: teal = Y and the points it places; gold = the gap lambda(t1 - t2) arc and every term that
         holds it; white = means and R.
Wrong move: R = E[X(t1)] E[X(t2)] = 0 x 0 = 0 - fails: slide t2 onto t1, the product is a square,
            never negative, so its average cannot be 0.
Check: gap 0: R(t, t) should be the average square; the four quarter points give 1, 0, 1, 0, average
       1/2 = (1/2) cos 0.

Q4 (ii)
Question: (ii) Y(t) = X sin(lambda t), where lambda is a constant and X is uniform in (-1, 1).
Answer: mean 0 (constant), but R(t1, t2) = (1/3) sin(lambda t1) sin(lambda t2), not a function of
        the gap alone: not WSS.
New concepts: E[X^2] for X uniform on (-1, 1): integrate x^2 times the density 1/2 (light)
              Budget: 20 + 30 + 10 (mean) + 10 (product) + 10 (same gap, two times) = 80 s
Picture: the number line -1 to 1 with the flat density top left; the fan of paths X sin(lambda t)
         right; working under the fan.
Colours: teal = X (density, its values, E[X^2] = 1/3); gold = the gap, as in part (i).
Wrong move: "the mean is constant, so it is WSS" - fails: the fan is pinched to a point at
            lambda t = 0 and wide a quarter turn later.
Check: a quarter turn in, sin = 1 so Y = X; its average square 1/3 = R(t, t) there.

Q5
Question: Find auto correlation functions of the processes {X(t)} and {Y(t)} such that
          X(t) = A cos(lambda t) + B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t),
          where A and B are uncorrelated random variables taking value -4 and 4 with equal
          probabilities. Prove that {X(t)} and {Y(t)} are jointly WSS.
Answer: R_XX = R_YY = 16 cos lambda(t1 - t2); means 0; cross R_XY = 16 sin lambda(t1 - t2), depends
        only on the gap: jointly WSS.
New concepts: uncorrelated: E[AB] = E[A] E[B] (light); cross correlation and jointly WSS (medium)
              Budget: 20 + 30 + 60 + 6 x 10 (means, E[A^2], R_XX, identity, R_YY, R_XY) = 170 s
Picture: A axis across, B axis up, each with its two values -4 and 4 (the sheet gives no joint
         law, so no corners are drawn as equally likely); the three expansions in the working.
Colours: teal = A and every A-term; orange = B and every B-term; gold = the gap, as in Q4.
Wrong move: E[AB] = 4 x 4 = 16 - fails: A and B each can be -4, so A times B can be -16; and
            uncorrelated gives E[AB] = E[A]E[B] = 0 x 0.
Check: at t = 0, X = A and Y = B: R_XX(0,0) = E[A^2] = 16 = 16 cos 0; R_XY(0,0) = E[AB] = 0 = 16 sin 0.

Q6
Question: If X(t) = A sin(w t + theta) [printed as 'A sin w(wt + theta)', a typo: the printed answer
          needs sin(wt + theta)], where A and w are constants and theta is a random variable
          uniformly distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).
Answer: R_YY(t1, t2) = (A^4/8){2 + cos 2w(t1 - t2)}.
New concepts: autocorrelation of a squared process: turn the square into a cosine, expand, drop every
              term still holding theta (medium)
              Budget: 20 + 60 + 5 x 10 (identity, expand, two terms vanish, product formula, combine) = 130 s
Picture: the circle of Q4 again, angle theta, the point at omega t + theta, its height times A = X(t);
         eight evenly spaced points for the gap-0 test; working right.
Colours: teal = theta and the points it places; gold = the gap; white = R.
Wrong move: R_YY = (R_XX)^2 = (A^4/4) cos^2 omega(t1 - t2) - fails at gap 0: it gives A^4/4, but the
            eight points give the average of A^4 sin^4 as 3A^4/8.
Check: the formula at gap 0 is (A^4/8)(2 + 1) = 3A^4/8, the eight points' value.

Q7
Question: If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the
          variance of X(1), X(2) and X(3). Also compute the second order moment about origin of
          X(1) + X(2) + X(3).
Answer: Var X(1) = Var X(2) = Var X(3) = 5 - 4 = 1; E[S^2] = 39 + 4e^(-1/10) + 2e^(-1/5) ~ 44.26.
New concepts: variance from R: R(0) - mean^2 (medium); second moment of a sum: a grid of R of the
              gaps (medium)          Budget: 20 + 60 + 60 + 10 (draw R) + 10 (add) + 10 (number) = 170 s
Picture: a time axis with dots at t = 1, 2, 3 top left; the graph of R(tau) top right; the 3x3 grid
         of products under the time axis; working right of the grid.
Colours: violet = gap 0 (R(0) = 5, the diagonal cells); teal = gap 1 (R(1), four cells);
         orange = gap 2 (R(2), two corner cells).
Wrong move: (variance) Var = R(0) = 5 - fails: the mean line at 2 holds 4 of the 5.
            (sum) (X1 + X2 + X3)^2 = X1^2 + X2^2 + X3^2 = 15 - fails: 6 of the 9 grid cells are empty.
Check: every cell holds a 4 from the mean: 9 x 4 = 36 = (mean of S)^2 = 6^2; the rest, about 8.26,
       is the variance of S, positive as a variance must be.
"""
from edpipe_kit import *
from tut11_solution import (N_CELLS, N_PRIME, N_OTHER, P_PRIME, P_OTHER, M0, M_HALF, EA, EB, EX2,
                            A2, MEAN, R0, MEAN2, VAR, WRONG_SUM, CONST, APPROX)

Q2 = ("2. In an experiment of two fair dice, the process {X(t)} is defined as X(t) = sin(pi t) if the "
      "experiment shows a prime sum, and X(t) = 2t + 1 otherwise. Find the mean of the process. "
      "Is the process stationary?")
Q3 = ("3. Let X(t) = A cos(lambda t) + B sin(lambda t), with random variable A taking values 1 and 3 "
      "with equal probabilities and random variable B taking values -1 and 1 with probabilities 1/4 "
      "and 3/4 respectively. Test the process {X(t)} for stationarity.")
Q4 = "4. Test the random processes {X(t)} and {Y(t)} for WSS when:"
Q4A = Q4 + (" (i) X(t) = cos(lambda t + Y), where lambda is a constant and Y is uniform in (0, 2 pi).")
Q4B = Q4 + (" (ii) Y(t) = X sin(lambda t), where lambda is a constant and X is uniform in (-1, 1).")
Q5 = ("5. Find auto correlation functions of the processes {X(t)} and {Y(t)} such that "
      "X(t) = A cos(lambda t) + B sin(lambda t) and Y(t) = B cos(lambda t) - A sin(lambda t), where A "
      "and B are uncorrelated random variables taking value -4 and 4 with equal probabilities. Prove "
      "that {X(t)} and {Y(t)} are jointly WSS.")
Q6 = ("6. If X(t) = A sin(w t + theta), where A and w are constants and theta is a random variable "
      "uniformly distributed over (-pi, pi), find the autocorrelation of {Y(t)} where Y(t) = X^2(t).")
Q7 = ("7. If {X(t)} is a WSS process with E{X(t)} = 2 and R_XX(tau) = 4 + e^(-|tau|/10), find the "
      "variance of X(1), X(2) and X(3). Also compute the second order moment about origin of "
      "X(1) + X(2) + X(3).")


def ov(f):
    """A fraction as it is spoken: 19 over 12."""
    return f"{f.numerator} over {f.denominator}"


class S01_Q2(LessonScene):
    SECTION = "Q2: mean of a process, stationary?"
    NEW = ["random process: one outcome gives a whole path",
           "mean of a process, a function of t",
           "stationary: same statistics at every time"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q2, short="Q2. Two dice: prime sum -> sin(pi t), else 2t + 1. Mean? Stationary?",
                 read=["Question two. Throw two fair dice.",
                       "If the sum is prime, X of t is sine of pi t. Otherwise it is 2t plus 1.",
                       "Find the mean of the process, and say whether it is stationary."])
        # SHOW: the 6x6 grid of outcomes appears left, each cell showing its sum <- the two fair dice
        with self.voice(f"Draw the experiment. Two dice give {N_CELLS} equally likely outcomes. Each cell shows its sum."):
            pass
        # SHOW: cells with sum 2, 3, 5, 7, 11 turn violet, one sum at a time; count 15 beside the grid <- the sums in the cells
        with self.voice(f"The prime sums up to 12 are 2, 3, 5, 7 and 11. Shade those cells: {N_PRIME} of them."):
            pass
        # SHOW: the remaining cells turn orange; count 21 beside them <- the unshaded cells
        with self.voice(f"The other {N_OTHER} cells have a sum that is not prime."):
            pass
        # SHOW: t-axis appears right; violet curve sin(pi t) drawn, an arrow from the violet block to it <- the question's rule
        with self.voice("Here is the new idea. A prime sum does not hand you a number. It hands you a whole curve: sine of pi t."):
            pass
        # SHOW: orange line 2t + 1 drawn, an arrow from the orange block to it <- the question's rule
        with self.voice("Any other sum hands you the straight line 2t plus 1."):
            pass
        # SHOW: label "random process" above both curves; tag "one outcome -> one path" <- the two arrows
        with self.voice("An experiment whose outcome is a whole function of time is called a random process. Each curve is one possible path."):
            pass
        # SHOW: vertical cut at t = 1/2; dots where it meets the curves, violet at 1, orange at 2 <- the two curves at t = 1/2
        with self.voice("Freeze time at t equals one half. The violet path is at 1, the orange path is at 2."):
            pass
        # SHOW: (same beat, held) the two dots
        with self.voice("So at one fixed time, X is just an ordinary random variable. A random process is one of those for every t."):
            pass
        # SHOW: chances written by the dots: violet 15/36, orange 21/36 <- the two cell counts in the grid
        with self.voice(f"How likely is each value? Violet has chance {N_PRIME} out of {N_CELLS}. Orange has {N_OTHER} out of {N_CELLS}."):
            pass
        # SHOW (WRONG): "mean = (1 + 2)/2 = 1.5" written in the working <- the two dot values
        with self.voice("Tempting: two values, so take their plain average, one and a half."):
            pass
        # SHOW (WRONG): spot on the grid: the violet block is visibly smaller than the orange; the line is crossed out
        with self.voice("But the grid is not split half and half. Orange has more cells, so its value must weigh more."):
            pass
        # SHOW: 15/36 x 1 + 21/36 x 2 = 57/36 = 19/12 <- the chances and the dot values, each carried down in its colour
        with self.voice(f"Weight each value by its chance. {N_PRIME} over {N_CELLS} times 1, plus {N_OTHER} over {N_CELLS} times 2, is {ov(M_HALF)}."):
            pass
        # SHOW: white dot at height 19/12 on the cut, between the two dots; tag "mean at t = 1/2" <- the line just worked
        with self.voice("That is the mean of the process at t equals one half. It sits between the two paths."):
            pass
        # SHOW: in the working line, 1 becomes sin(pi t) and 2 becomes 2t + 1 in place <- the two curves
        with self.voice("Now do the same at any time t. In place of 1, write sine of pi t. In place of 2, write 2t plus 1."):
            pass
        # SHOW: 15/36 becomes 5/12 and 21/36 becomes 7/12; "E[X(t)] =" written in front <- the fractions above
        with self.voice(f"Simplify the chances to {ov(P_PRIME)} and {ov(P_OTHER)}. We write this mean as E of X of t. E means mean."):
            pass
        # SHOW: white dashed mean curve drawn across the axis, through the white dot <- the formula just written
        with self.voice("Draw it. The mean is not one number here. It is a curve, a different value at each time."):
            pass
        # SHOW: label "stationary?" beside the axis
        with self.voice("Stationary means the process behaves the same at every time: same mean, same spread, same everything."):
            pass
        # SHOW: white dot on the mean curve at t = 0, labelled 7/12 <- the formula at t = 0
        with self.voice(f"So compare two times. At t equals 0, sine is 0, and the mean is {ov(M0)}."):
            pass
        # SHOW: spot moves to the dot at t = 1/2, labelled 19/12 <- the dot already on the cut
        with self.voice(f"At t equals one half it was {ov(M_HALF)}. The two dots are at different heights."):
            pass
        # SHOW (WRONG): label "dice never change -> stationary?" by the grid
        with self.voice("Tempting: the dice are the same dice at every moment, so the process must be stationary."):
            pass
        # SHOW (WRONG): spot on the two white dots at different heights; the label is crossed out
        with self.voice("But stationary is about the paths, not the dice. The mean curve climbs, so the process changes with time."):
            pass
        # SHOW: the mean line and "depends on t: not stationary" boxed <- the mean formula and the two dots
        with self.voice(f"Answer. The mean is {ov(P_PRIME)} sine pi t, plus {ov(P_OTHER)} times 2t plus 1."):
            pass
        with self.voice("It depends on t, so the process is not stationary."):
            pass
        # SHOW (CHECK): at t = 0 the violet path is at 0, the orange at 1; 21/36 x 1 = 7/12 lands on the white dot; tick
        with self.voice(f"Check at t equals 0. Violet is at 0, orange at 1. {N_OTHER} over {N_CELLS} times 1 is {ov(M0)}. Matches."):
            pass
        # HOLD: the boxed mean and verdict, with the mean curve between the paths
        self.hold()
        # SHOW: strip under the working: "mean has t in it -> not stationary" <- the steps just done
        with self.voice("In the exam: find the mean as a function of t. If t is still in it, the process is not stationary."):
            pass


class S02_Q3(LessonScene):
    SECTION = "Q3: stationarity from the mean"
    NEW = ["mean of a sum: fixed numbers come outside, means add"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q3, short="Q3. X(t) = A cos(lambda t) + B sin(lambda t). Stationary?",
                 read=["Question three. X of t is A cos lambda t, plus B sin lambda t. Lambda is a fixed number.",
                       "A is 1 or 3, equally likely. B is minus 1 or 1, with chances one quarter and three quarters.",
                       "Test the process for stationarity."])
        # SHOW: two bar charts top left: teal bars at 1 and 3 of height 1/2; orange bars at -1 (1/4) and 1 (3/4) <- the question
        with self.voice("A has two equal bars, at 1 and 3. B has a short bar at minus 1, and a tall one at 1."):
            pass
        # SHOW: four sample paths drawn right, one per pair of values of A and B <- the four bar combinations
        with self.voice("Each pair of values gives one path: four curves."):
            pass
        # SHOW: label "mean depends on t?" over the paths <- the rule from question two
        with self.voice("As in question two, find the mean. If it moves with t, the process is not stationary."):
            pass
        # SHOW: E[A] = (1 + 3)/2 = 2, teal, under A's bars <- A's two equal bars
        with self.voice(f"Mean of A: equal chances, so halfway between 1 and 3. That is {EA}."):
            pass
        # SHOW (WRONG): "E[B] = (-1 + 1)/2 = 0" under B's bars <- B's two values
        with self.voice("Tempting: B is minus 1 or 1, so it averages to 0."):
            pass
        # SHOW (WRONG): spot on B's tall bar at 1; the line is crossed out
        with self.voice("But look at the bars: 1 is three times as likely. The mean leans toward 1."):
            pass
        # SHOW: E[B] = (1/4)(-1) + (3/4)(1) = 1/2, orange <- B's two bars and their heights
        with self.voice(f"Weight by the chances: a quarter of minus 1, plus three quarters of 1, is {ov(EB)}."):
            pass
        # SHOW: in the working, "E[A cos(lambda t) + B sin(lambda t)]"; cos(lambda t) boxed <- the question's formula
        with self.voice("Freeze t. Then cos lambda t is a fixed number, and fixed numbers come outside a mean. Means of a sum add."):
            pass
        # SHOW: teal 2 flies from under A's bars into the cos term, orange 1/2 from under B's into the sin term:
        #       E[X(t)] = 2 cos(lambda t) + (1/2) sin(lambda t); label "mean of a sum = sum of means" <- E[A] and E[B] on the board
        with self.voice(f"So the mean is {EA} cos lambda t, plus {ov(EB)} sin lambda t."):
            pass
        # SHOW: white dots on the axis at t = 0 (value 2) and a quarter turn later, lambda t = pi/2 (value 1/2) <- the formula there
        with self.voice(f"At t equals 0 that is {EA}. When lambda t is pi over 2, cos is 0 and sin is 1: {ov(EB)}."):
            pass
        # SHOW: "depends on t: not stationary" boxed with the mean line <- the two dots
        with self.voice("Answer. The mean changes with t, so the process is not stationary."):
            pass
        # SHOW (CHECK): at t = 0 the four paths sit at 1, 1, 3, 3 (average 2); at lambda t = pi/2 at B's values (average 1/2); ticks
        with self.voice(f"Check on the paths. At t equals 0 they sit at A's values, averaging {EA}. At pi over 2, at B's: {ov(EB)}."):
            pass
        # HOLD: the boxed mean and verdict over the four paths
        self.hold()


class S03_Q4i(LessonScene):
    SECTION = "Q4 (i): WSS, random angle"
    NEW = ["a uniform angle: the average of cos(c + Y) is 0",
           "autocorrelation R(t1, t2) = E[X(t1) X(t2)]",
           "WSS: constant mean and R depending only on the gap"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q4A, short="Q4 (i). X(t) = cos(lambda t + Y), Y uniform in (0, 2 pi). WSS?",
                 read=["Question four, part one. X of t is cos of lambda t plus Y. Lambda is a constant.",
                       "Y is uniform between 0 and 2 pi. Test X for wide sense stationarity."])
        # SHOW: unit circle left; teal angle Y from the x-axis; a teal point on the circle at angle Y <- "uniform in (0, 2 pi)"
        with self.voice("Draw Y as an angle. Uniform from 0 to 2 pi means every direction around the circle is equally likely."):
            pass
        # SHOW: the point turns on by lambda t; its horizontal position dropped onto the x-axis, labelled X(t) <- cos
        with self.voice("At time t, turn on by lambda t more. The cosine is the point's horizontal position. That is X of t."):
            pass
        # SHOW: reduced case: four teal points at quarter turns; their horizontal positions 1, 0, -1, 0 written <- the circle
        with self.voice("Start small. Take just four angles, a quarter turn apart. Their horizontal positions are 1, 0, minus 1 and 0."):
            pass
        # SHOW: "average = 0" written under them <- the four positions
        with self.voice("Their average is 0. Left and right balance."):
            pass
        # SHOW: the four points turn together by lambda t; positions change, their sum stays 0 <- the same four points
        with self.voice("Now let time pass. All four points turn together, so they stay evenly spread, and still balance. The average stays 0."):
            pass
        # SHOW: the four points fill in to the whole ring; "E[X(t)] = 0, constant" written right <- the balanced ring
        with self.voice("The real Y uses every angle, evenly. Same balance. So the mean of X of t is 0, at every time."):
            pass
        # SHOW: test list right: "1. mean constant" ticked, "2. ?" <- the line above
        with self.voice("Wide sense stationary, W S S, is a lighter test than question two's. It asks two things. One: the mean is constant."):
            pass
        # SHOW: "2." filled: "average of X(t1) X(t2) depends only on t1 - t2"
        with self.voice("Two: take the process at two times, multiply the values, and average. That must depend only on the gap between the times."):
            pass
        # SHOW: two teal points on the circle, at lambda t1 + Y and lambda t2 + Y; gold arc between them, lambda(t1 - t2) <- t1, t2
        with self.voice("Mark two times, t1 and t2. On the circle the two points are lambda times t1 minus t2 apart."):
            pass
        # SHOW: label "R(t1, t2) = E[X(t1) X(t2)]" by test 2 <- the two points
        with self.voice("The average of X at t1 times X at t2 is called the autocorrelation. We write R of t1, t2."):
            pass
        # SHOW: Y changes: the pair of points spins round together, the gold arc keeps its length <- the arc
        with self.voice("Now change Y. Both points spin together, and the gap between them never changes. Keep that in mind."):
            pass
        # SHOW (WRONG): "R = E[X(t1)] x E[X(t2)] = 0 x 0 = 0" in the working <- the mean 0 above
        with self.voice("Tempting: each mean is 0, so the average of the product is 0 times 0. Zero."):
            pass
        # SHOW (WRONG): t2 slides onto t1; the two points merge; the product becomes a square, 1, 0, 1, 0 at the quarter points
        with self.voice("Slide t2 onto t1. Now the product is X times itself, a square, never negative. Its average cannot be 0."):
            pass
        # SHOW (WRONG): the line is crossed out; spot on the one teal Y shared by both points
        with self.voice("Means multiply only when the two values are unrelated. These two come from the same angle Y."):
            pass
        # SHOW: identity "cos a cos b = 1/2 [cos(a - b) + cos(a + b)]" written; a and b tagged on the two points' angles <- high-school product formula
        with self.voice("So multiply first. The product formula turns cos a times cos b into half of cos a minus b, plus cos a plus b."):
            pass
        # SHOW: a - b = lambda t1 - lambda t2, the two teal Ys struck out; the term turns gold <- the gold arc
        with self.voice("a minus b is lambda t1 minus lambda t2. The two Ys cancel. This term is fixed by the gap alone."):
            pass
        # SHOW: a + b = lambda(t1 + t2) + 2Y; a teal point at the doubled angle runs round the circle twice <- the ring
        with self.voice("a plus b still holds 2Y. As Y goes round once, 2Y goes round twice, still evenly. So it averages to 0."):
            pass
        # SHOW: R(t1, t2) = 1/2 cos lambda(t1 - t2), the gold term carried down <- the two terms above
        with self.voice("So R of t1, t2 is one half, times cos of lambda times t1 minus t2."):
            pass
        # SHOW: tau = t1 - t2 written under the gold arc; R = 1/2 cos(lambda tau) <- the arc
        with self.voice("Call the gap tau. Then R is one half cos lambda tau. Only the gap. Test two passed."):
            pass
        # SHOW: both tests ticked; "WSS" boxed <- the test list
        with self.voice("Answer. The mean is constant, and R depends only on the gap. So X of t is WSS."):
            pass
        # SHOW (CHECK): gap 0: back to the four quarter points; their squares 1, 0, 1, 0 average 1/2 = 1/2 cos 0; tick
        with self.voice("Check with gap 0. R should be the average square. The four points give 1, 0, 1, 0. Average one half. Matches."):
            pass
        # HOLD: the boxed R and the two ticked tests
        self.hold()
        # SHOW: strip: "mean constant? multiply, then average: gap only?" <- the test list
        with self.voice("In the exam: show the mean is constant. Then multiply first, and check that only the gap survives in R."):
            pass


class S04_Q4ii(LessonScene):
    SECTION = "Q4 (ii): WSS, random amplitude"
    NEW = ["average of x squared for X uniform on (-1, 1)"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q4B, short="Q4 (ii). Y(t) = X sin(lambda t), X uniform in (-1, 1). WSS?",
                 read=["Part two. Now Y of t is X times sin lambda t.",
                       "X is uniform between minus 1 and 1. Test Y for WSS."])
        # SHOW: number line -1 to 1 top left, teal flat density at height 1/2 <- "uniform in (-1, 1)"
        with self.voice("Here X is one random number, not a process. Uniform on minus 1 to 1 means a flat density, height one half."):
            pass
        # SHOW: fan of paths X sin(lambda t) for several teal values of X <- points picked on the number line
        with self.voice("Each value of X gives one path: a sine wave stretched by X. Draw a few. They make a fan."):
            pass
        # SHOW: "E[X] = 0" under the number line; "E[Y(t)] = 0 x sin(lambda t) = 0" <- the symmetric density
        with self.voice("Test one. X is symmetric about 0, so its mean is 0. The mean of Y of t is 0 at every t."):
            pass
        # SHOW (WRONG): "mean constant -> WSS" written in the working
        with self.voice("Tempting: the mean is constant, so it is WSS. Done."):
            pass
        # SHOW (WRONG): spot on the fan: every path pinched to 0 at lambda t = 0, spread wide a quarter turn later; crossed out
        with self.voice("But look at the fan. At lambda t equal to 0, every path is at 0. At pi over 2 they spread wide."):
            pass
        with self.voice("The spread changes, so test two can fail."):
            pass
        # SHOW: R(t1, t2) = E[X sin(lambda t1) X sin(lambda t2)] = E[X^2] sin(lambda t1) sin(lambda t2) <- the definition from part one
        with self.voice("Test two. Multiply Y at t1 by Y at t2. The sines are fixed numbers, so only X squared is averaged."):
            pass
        # SHOW: integral of x^2 x 1/2 from -1 to 1 = 1/3, teal, beside the density <- the flat density at height 1/2
        with self.voice("For a uniform X, average x squared against the flat density: integrate x squared times one half, from minus 1 to 1."):
            pass
        # SHOW: [x^3/6] from -1 to 1 = 1/6 + 1/6 = 1/3 <- the integral above
        with self.voice(f"That is x cubed over 6, from minus 1 to 1: one sixth plus one sixth, {ov(EX2)}."):
            pass
        # SHOW: R(t1, t2) = 1/3 sin(lambda t1) sin(lambda t2) <- E[X^2] carried in
        with self.voice(f"So R is {ov(EX2)}, times sin lambda t1, times sin lambda t2."):
            pass
        # SHOW: two vertical cuts on the fan, at lambda t = 0 and lambda t = pi/2; gap 0 at each; R = 0 and R = 1/3 written <- the formula
        with self.voice(f"Take gap 0 at two different times. At lambda t equal to 0, R is 0. At pi over 2, R is {ov(EX2)}."):
            pass
        # SHOW: "not WSS" boxed beside the two values <- the two cuts
        with self.voice("Answer. Same gap, different values. R depends on the times themselves, so Y of t is not WSS."):
            pass
        # SHOW (CHECK): at the pi/2 cut, sin = 1 so each path's height equals its X; average square 1/3 matches R there; tick
        with self.voice(f"Check: at pi over 2 the sine is 1, so Y equals X. Its average square is {ov(EX2)}. Matches."):
            pass
        # HOLD: the fan with its two cuts and the boxed verdict
        self.hold()


class S05_Q5(LessonScene):
    SECTION = "Q5: autocorrelations, jointly WSS"
    NEW = ["uncorrelated: the mean of A B is the mean of A times the mean of B",
           "cross correlation and jointly WSS"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q5, short="Q5. X = A cos + B sin, Y = B cos - A sin; A, B = -4 or 4. R? Jointly WSS?",
                 read=["Question five. X of t is A cos lambda t plus B sin lambda t.",
                       "Y of t is B cos lambda t minus A sin lambda t.",
                       "A and B are uncorrelated, each minus 4 or 4, equally likely.",
                       "Find both autocorrelations, and prove X and Y are jointly WSS."])
        # SHOW: teal A axis across with dots at -4 and 4; orange B axis up with dots at -4 and 4 <- the question
        with self.voice("Draw A across and B up. Each is minus 4 or 4, with equal chances."):
            pass
        # SHOW: "E[A] = 0" teal, "E[B] = 0" orange, by the axes <- the two symmetric dots on each axis
        with self.voice("Each is symmetric about 0, so the mean of A and the mean of B are both 0."):
            pass
        # SHOW: "A^2 = 16 always, E[A^2] = 16", same for B <- (-4)^2 and 4^2 at the axis dots
        with self.voice(f"Square them. Minus 4 or 4, the square is always {A2}. So A squared and B squared both average {A2}."):
            pass
        # SHOW (WRONG): "E[AB] = 4 x 4 = 16" in the working <- the 4s on the axes
        with self.voice("Tempting: A times B is 4 times 4, so its mean is 16."):
            pass
        # SHOW (WRONG): spot on the -4 dots: A = -4 with B = 4 gives -16; crossed out
        with self.voice("But either one can be minus 4. Then A times B is minus 16. The products do not all agree."):
            pass
        # SHOW: "uncorrelated: E[AB] = E[A] E[B] = 0 x 0 = 0" <- the two means above
        with self.voice("Uncorrelated means exactly this: the mean of A times B equals mean of A times mean of B. Here, 0 times 0."):
            pass
        # SHOW: "E[X(t)] = 0 cos + 0 sin = 0", same for Y <- E[A], E[B]
        with self.voice("Means first. The mean of X of t is 0 times cos plus 0 times sin, so 0 at every time. Same for Y."):
            pass
        # SHOW: R_XX(t1, t2) = E[(A cos(lambda t1) + B sin(lambda t1))(A cos(lambda t2) + B sin(lambda t2))] <- the definition from Q4
        with self.voice("Now R for X: multiply X at t1 by X at t2, then average. The brackets expand into four terms."):
            pass
        # SHOW: the two mixed terms (A times B) dim and get "0" <- E[AB] = 0 on the board
        with self.voice("Two terms hold A times B. Their mean is 0, so they vanish."):
            pass
        # SHOW: remaining 16 cos(lambda t1) cos(lambda t2) + 16 sin(lambda t1) sin(lambda t2) <- E[A^2], E[B^2]
        with self.voice(f"The other two hold A squared and B squared, each averaging {A2}. So {A2}, times cos cos plus sin sin."):
            pass
        # SHOW: cos cos + sin sin -> cos(lambda t1 - lambda t2), gold <- high-school identity cos(a - b)
        with self.voice("Cos cos plus sin sin is the high school identity for cos of a minus b."):
            pass
        # SHOW: R_XX = 16 cos lambda(t1 - t2) boxed <- the line above
        with self.voice(f"So R for X is {A2} cos of lambda times t1 minus t2. Only the gap, and the mean is constant. X is WSS."):
            pass
        # SHOW: R_YY expansion: (B cos - A sin)(B cos - A sin); A B terms dim; 16 cos cos + 16 sin sin <- the same means
        with self.voice(f"For Y, the same four terms. The A B terms vanish again, leaving {A2} cos cos plus {A2} sin sin."):
            pass
        # SHOW: R_YY = 16 cos lambda(t1 - t2) boxed <- the same identity
        with self.voice(f"So R for Y is also {A2} cos of lambda times t1 minus t2. Y is WSS too."):
            pass
        # SHOW: label "jointly WSS: both WSS + cross correlation depends only on the gap"
        with self.voice("Jointly WSS needs one thing more: X at t1 times Y at t2, averaged, must also depend only on the gap."):
            pass
        # SHOW: name "R_XY(t1, t2) = E[X(t1) Y(t2)], cross correlation" <- the line above
        with self.voice("That average, across the two processes, is called the cross correlation."):
            pass
        # SHOW: (A cos(lambda t1) + B sin(lambda t1))(B cos(lambda t2) - A sin(lambda t2)); A B terms dim <- E[AB] = 0
        with self.voice("Multiply out. The A B terms vanish once more."):
            pass
        # SHOW: left: -16 cos(lambda t1) sin(lambda t2) + 16 sin(lambda t1) cos(lambda t2) <- E[A^2], E[B^2]
        with self.voice(f"Left: {A2} sin lambda t1 cos lambda t2, minus {A2} cos lambda t1 sin lambda t2."):
            pass
        # SHOW: -> 16 sin lambda(t1 - t2), gold <- high-school identity sin(a - b)
        with self.voice(f"That is the identity for sin of a minus b. The cross correlation is {A2} sin of lambda times t1 minus t2."):
            pass
        # SHOW: answer box: R_XX = R_YY = 16 cos lambda(t1 - t2); R_XY = 16 sin lambda(t1 - t2); jointly WSS <- the three boxed lines
        with self.voice("Answer. Both are WSS, and the cross correlation depends only on the gap. So X and Y are jointly WSS."):
            pass
        # SHOW (CHECK): t1 = t2 = 0: X(0) = A, Y(0) = B; R_XX(0,0) = E[A^2] = 16 = 16 cos 0; tick
        with self.voice(f"Check at t equals 0, where X is just A and Y is just B. R for X gives {A2}, the mean of A squared."):
            pass
        # SHOW (CHECK): R_XY(0,0) = 16 sin 0 = 0 = E[AB]; tick
        with self.voice("The cross correlation gives sin 0, which is 0: the mean of A times B. Both match."):
            pass
        # HOLD: the answer box
        self.hold()


class S06_Q6(LessonScene):
    SECTION = "Q6: autocorrelation of X squared"
    NEW = ["autocorrelation of a squared process: turn the square into a cosine, drop every term holding theta"]

    def construct(self):
        # SHOW: question band on top; the typo note under it <- the sheet
        self.ask(Q6, short="Q6. X(t) = A sin(omega t + theta), theta uniform in (-pi, pi). R of Y = X^2?",
                 read=["Question six. X of t is A sin of omega t plus theta. A and omega are constants.",
                       "Theta is uniform from minus pi to pi. Find the autocorrelation of Y of t, which is X of t squared.",
                       "The sheet prints an extra omega. The printed answer needs sin of omega t plus theta."])
        # SHOW: circle left; teal angle theta; "minus pi to pi = one full turn" <- the question
        with self.voice("The circle of question four: theta is one full turn. X of t is A times the point's height."):
            pass
        # SHOW: Y(t) = A^2 sin^2(omega t + theta) written right <- X(t) squared
        with self.voice("Y squares it: A squared, times sine squared."):
            pass
        # SHOW (WRONG): "R_YY = (R_XX)^2", R_XX = (A^2/2) cos omega(t1 - t2) <- question four's result, times A squared
        with self.voice("Tempting: like question four, R for X is A squared over 2, cos omega tau. Y is X squared, so square it."):
            pass
        # SHOW (WRONG): eight teal points, an eighth turn apart; sin^4 at each: 0, 1/4, 1, 1/4, 0, 1/4, 1, 1/4 <- the circle
        with self.voice("Test at gap 0. Shortcut: A to the 4 over 4. Truth: A to the 4, times the mean of sine to the 4."):
            pass
        # SHOW (WRONG): their average 3/8 written; "A^4/4" crossed out beside "3A^4/8" <- the eight values
        with self.voice("Eight even points average 3 eighths, not one quarter. The shortcut fails. Square first, then average."):
            pass
        # SHOW: identity "sin^2 x = 1/2 (1 - cos 2x)"; Y(t) = (A^2/2)(1 - c), c = cos(2 omega t + 2 theta) <- high-school identity
        with self.voice("So turn the square into a cosine first. Sine squared is half of 1 minus cos 2x."):
            pass
        # SHOW: R_YY = (A^4/4) E[(1 - c1)(1 - c2)], c1 and c2 tagged at t1 and t2 <- A^2/2 at each time, multiplied
        with self.voice("Multiply Y at t1 by Y at t2. The constants give A to the 4 over 4. Call the two cosines c1 and c2."):
            pass
        # SHOW: bracket expands: 1 - c1 - c2 + c1 c2; c1 and c2 dim to 0 <- the rule from question four
        with self.voice("Expand: 1, minus c1, minus c2, plus c1 c2. A cosine still holding theta averages to 0. So c1 and c2 vanish."):
            pass
        # SHOW: c1 c2 = 1/2 [cos 2 omega(t1 - t2) + cos(... + 4 theta)]; the 4 theta term dims to 0 <- product formula from question four
        with self.voice("For c1 c2, the product formula. In the difference theta cancels. The sum holds 4 theta, so it averages to 0."):
            pass
        # SHOW: bracket average = 1 + 1/2 cos 2 omega(t1 - t2) <- the surviving terms
        with self.voice("What survives: 1, plus one half cos 2 omega tau."):
            pass
        # SHOW: R_YY = (A^4/4)(1 + 1/2 cos ...) = (A^4/8)(2 + cos 2 omega(t1 - t2)) boxed <- A^4/4 times the bracket
        with self.voice("Times A to the 4 over 4: A to the 4 over 8, times 2 plus cos 2 omega tau."):
            pass
        # SHOW (CHECK): gap 0 in the box: (A^4/8)(2 + 1) = 3A^4/8; spot on the eight points' 3/8; tick
        with self.voice("Check at gap 0: A to the 4 over 8, times 3. That is 3 eighths of A to the 4. Matches the eight points."):
            pass
        # HOLD: the boxed R with the eight points
        self.hold()


class S07_Q7(LessonScene):
    SECTION = "Q7: variance and a second moment from R"
    NEW = ["variance from R: R(0) minus the mean squared",
           "second moment of a sum: a grid of R at the gaps"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q7, short="Q7. WSS, mean 2, R(tau) = 4 + e^(-|tau|/10). Var X(1), X(2), X(3)? E[(sum)^2]?",
                 read=["Question seven. X of t is WSS, with mean 2.",
                       "Its autocorrelation, R of tau, is 4 plus e to the minus absolute tau over 10. Tau is the gap.",
                       "Find the variances of X of 1, 2 and 3, and the second moment of their sum."])
        # SHOW: time axis top left with dots at t = 1, 2, 3, each labelled X(1), X(2), X(3) <- the question
        with self.voice("Draw the three times, 1, 2 and 3. At each sits a random value of the process."):
            pass
        # SHOW: graph of R(tau) top right: peak 5 at tau = 0, sinking toward 4 <- the formula
        with self.voice(f"Draw R against the gap. At gap 0, e to the 0 is 1, so R is {R0}. Far out it sinks toward 4."):
            pass
        # SHOW: violet point R(0) = 5; label "R(0) = E[X(t)^2]" <- gap 0 on the graph
        with self.voice("Gap 0 means the same time twice: X times itself. So R of 0 is the average of X squared."):
            pass
        # SHOW: "Var = E[X^2] - (E[X])^2" under it
        with self.voice("Variance measures spread around the mean: the average of X squared, minus the mean squared."):
            pass
        # SHOW (WRONG): "Var = R(0) = 5" <- the violet point
        with self.voice(f"Tempting: R of 0 is the variance, so {R0}."):
            pass
        # SHOW (WRONG): horizontal line at the mean 2 by the dots; 2^2 = 4 shaded inside the 5; crossed out
        with self.voice(f"But R of 0 still contains the mean. The mean {MEAN} alone gives {MEAN} squared, {MEAN2}, of the {R0}."):
            pass
        # SHOW: Var = 5 - 4 = 1 <- the violet R(0) and the mean line
        with self.voice(f"Take it off. {R0} minus {MEAN2} is {VAR}."):
            pass
        # SHOW: "Var X(1) = Var X(2) = Var X(3) = 1" boxed <- WSS: the same R(0) and mean at every time
        with self.voice(f"WSS means the mean and R of 0 are the same at every time. So all three variances are {VAR}."):
            pass
        # SHOW: S = X(1) + X(2) + X(3); "second moment about origin = E[S^2]" <- the three dots
        with self.voice("Second part. Call the sum S. Its second moment about the origin just means the average of S squared."):
            pass
        # SHOW (WRONG): "S^2 = X(1)^2 + X(2)^2 + X(3)^2 -> 3 x 5 = 15" <- R(0)
        with self.voice(f"Tempting: square each term and add. That gives 3 times {R0}, which is {WRONG_SUM}."):
            pass
        # SHOW: reduced case: (X1 + X2)^2 as a 2x2 grid: X1X1, X1X2, X2X1, X2X2 <- two of the dots
        with self.voice("Smallest case, two terms. X1 plus X2, squared, multiplies every term by every term: a 2 by 2 grid, four products."):
            pass
        # SHOW (WRONG): the grid grows to 3x3 under the time axis; the shortcut fills only the diagonal; 6 empty cells; crossed out
        with self.voice("Three terms give a 3 by 3 grid, nine products. The shortcut fills only the three on the diagonal."):
            pass
        # SHOW: one cell spotted, "E[X(i) X(j)] = R(gap)" <- the definition of R and the dots on the axis
        with self.voice("Average each cell. A cell multiplies X at two times, so its average is R at the gap between them."):
            pass
        # SHOW: diagonal cells turn violet, each 5 <- the violet R(0)
        with self.voice(f"The diagonal has gap 0. Three cells of {R0}."):
            pass
        # SHOW: four cells beside the diagonal turn teal, 4 + e^(-1/10) <- dots 1 apart, R at tau = 1 on the graph
        with self.voice("Four cells pair neighbouring times, gap 1. Each is 4 plus e to the minus one tenth."):
            pass
        # SHOW: two corner cells turn orange, 4 + e^(-1/5) <- times 1 and 3, R at tau = 2 on the graph
        with self.voice("The two corners pair times 1 and 3, gap 2. Each is 4 plus e to the minus one fifth."):
            pass
        # SHOW: 3 x 5 + 4(4 + e^(-1/10)) + 2(4 + e^(-1/5)) written, each part in its colour <- the coloured cells
        with self.voice(f"Add all nine. The plain numbers: 15, plus 16, plus 8. That is {CONST}."):
            pass
        # SHOW: = 39 + 4e^(-1/10) + 2e^(-1/5) ~ 44.26 boxed <- the line above
        with self.voice(f"Answer: {CONST}, plus 4 e to the minus one tenth, plus 2 e to the minus one fifth. About {APPROX:.2f}."):
            pass
        # SHOW (CHECK): a 4 in every cell spotted: 9 x 4 = 36 = 6^2, the square of the mean of S; the rest ~ 8.26 <- the grid
        with self.voice("Check. The mean of S is 2 plus 2 plus 2, so 6. Every cell holds a 4: 9 fours make 36, 6 squared."):
            pass
        with self.voice(f"The rest, about {APPROX - 36:.2f}, is the spread of S. Positive, as a variance must be. Matches."):
            pass
        # HOLD: the boxed answers and the coloured grid
        self.hold()
        # SHOW: strip: "Var = R(0) - mean^2;  (sum)^2 = grid of R(gap)" <- the two boxes
        with self.voice("In the exam: variance is R of 0 minus the mean squared. A squared sum is a grid of R at the gaps."):
            pass
