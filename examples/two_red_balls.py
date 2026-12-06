"""A complete edpipe lesson for a three-question sheet, built and checked end to end.

Shape: one section per question, and the first section IS the first question. Each section puts
the question on screen at once, draws the actual bag, and lets the balls turn into the fractions.
The explaining is spoken (`self.voice`); the screen carries the picture, the maths and short labels.
Time follows difficulty: Q1 teaches two new ideas and gets over a minute, Q3 is routine and is quick.

Build:  <skill>/scripts/build_video.sh lessons/two_red_balls.py --check   (then -ql, then -qm)
Every number comes from two_red_balls_solution.py. Only the question text is typed by hand.

Conventions:
  # WHY:  the teaching rule the beat serves (references/manim.md §0)
Colour is the thread: a count of red balls is RED_BALL in the bag and in every fraction, a count of
blue balls is BLUE_BALL, the wanted pairs and the final answer are ANSWER green. Nothing else is
coloured: what to look at gets the spot box, a wrong move gets a grey cross.
Grammar (references/manim.md §0): every number is carried out of the picture (carry), the question
stays on top, the bag sits left and the working right, and a new idea gets its tempting wrong move
(wrong), a check on the picture (check) and a silent hold (hold). The hard-step recipe starts
with a reduced case; this sheet's bag (5 balls, 2 picks) is already that small, so it is drawn as is.
"""
from edpipe_kit import *
from two_red_balls_solution import (
    RED, BLUE, TOTAL, f1, f2, ans, unsimplified, divide_by, good_pairs, all_pairs,
    v1a, v1b, v1, v2a, v2b, v2, v2_unsimplified, wrong, tex,
)

BAG = "A bag holds 3 red balls and 2 blue balls. Two balls are taken out, one after the other."
Q1 = "Q1. The first ball is not put back. What is the probability that both balls are red?"
Q2 = "Q2. The first ball is put back. What is the probability that both balls are red?"
Q3 = "Q3. The first ball is not put back. What is the probability that both balls are blue?"
RED_BALL, BLUE_BALL = "#e63946", "#4895ef"
BAG_AT = LEFT * 3.6 + UP * 1.1            # the bag, left; the working column is on the right
COL_X = 3.3


def ball(colour, r=0.32):
    return Circle(radius=r, color=WHITE, stroke_width=2,
                  fill_color=RED_BALL if colour == "R" else BLUE_BALL, fill_opacity=1)


def fr(pair):
    """An unsimplified fraction such as (2, 4), shown exactly as counted."""
    return rf"\frac{{{pair[0]}}}{{{pair[1]}}}"


def tint(eq, colour, *parts):
    """Colour the top number of the fractions eq[i]: the count of wanted balls keeps the ball's colour."""
    for i in parts:
        eq[i][0].set_color(colour)
    return eq


class BagScene(LessonScene):
    """What every question on this sheet shares: the question on top, the bag, a column of working."""

    def open(self, text):
        q = self.question(wrap_text(text, max_width=13.2, font_size=24)).to_edge(UP, buff=0.85)
        balls = VGroup(*[ball(c) for c in "R" * RED + "B" * BLUE]).arrange(RIGHT, buff=0.25).move_to(BAG_AT)
        sack = RoundedRectangle(corner_radius=0.3, width=balls.width + 0.6, height=1.15,
                                color=GRAY_B, stroke_width=2).move_to(balls)
        return q, balls, sack

    def chance(self, label, pair, y):
        return MathTex(rf"P(\text{{{label}}})", "=", fr(pair), font_size=40).move_to([COL_X, y, 0])

    def count_into(self, wanted, everything, eq, run_time):
        """The counted balls become the fraction: wanted balls on top (in their colour), all the balls
        underneath (a mixed bag, so white)."""
        self.play(self.carry(wanted, eq[2][0]), self.carry(everything, eq[2][2:]),
                  FadeIn(eq[0], eq[1], eq[2][1]), run_time=run_time)

    def product(self, label, parts, colour, y, sources, run_time):
        """P(both) = a x b = ... : the two fractions on the board move down into the product."""
        eq = MathTex(rf"P(\text{{{label}}})", "=", *parts, font_size=40).move_to([COL_X, y, 0])
        tint(eq, colour, *range(2, len(eq), 2))
        self.play(FadeIn(eq[0], eq[1], eq[3]), TransformFromCopy(sources[0][2], eq[2]),
                  TransformFromCopy(sources[1][2], eq[4]), run_time=run_time)
        return eq


class S01_Q1(BagScene):
    SECTION = "Q1: both red, not put back"
    NEW = ["not put back: the second chance comes from a smaller bag",
           "one pick and then another: the chances multiply"]

    def construct(self):
        # ---- the question, and the actual bag ------------------------------------------------
        # WHY: the exam question is on screen in the first second; the thing drawn is the bag itself.
        q, balls, sack = self.open(BAG + " " + Q1)
        reds = VGroup(*balls[:RED])
        with self.voice(f"A bag holds {RED} red balls and {BLUE} blue balls.") as v:
            self.play(FadeIn(q), run_time=0.8)
            self.play(Create(sack), LaggedStart(*[GrowFromCenter(b) for b in balls], lag_ratio=0.15),
                      run_time=v.frac(0.6))
        with self.voice("Two are taken out, and the first is not put back. How likely is it that both are red?"):
            pass

        # ---- first pick: the counted balls turn into the fraction ---------------------------
        # WHY: numbers first, and they come out of the picture; the red count stays red.
        e1 = self.chance("1st red", f1, 1.3)
        with self.voice("Start with the first pick. Every ball is equally likely to come out.") as v:
            self.play(q.animate.set_opacity(0.45), run_time=v.frac(0.3))
        with self.voice(f"{f1[0]} of the {f1[1]} balls are red, so the first ball is red with chance "
                        f"{f1[0]} out of {f1[1]}.") as v:
            self.play(LaggedStart(*[Indicate(b, color=WHITE, scale_factor=1.25) for b in reds], lag_ratio=0.3),
                      run_time=v.frac(0.3))
            self.count_into(reds, balls, e1, v.frac(0.45))

        # ---- the ball leaves, and the bag is a different bag --------------------------------
        # WHY: motion where change is the idea: "not put back" is a ball that leaves and stays out.
        out = balls[0]
        tag = Text("taken out", font_size=24, color=GRAY_A)
        with self.voice("Now take that red ball out, and do not put it back.") as v:
            self.play(out.animate.move_to(BAG_AT + DOWN * 1.3 + LEFT * 0.6), run_time=v.frac(0.6))
            self.play(FadeIn(tag.next_to(out, RIGHT, buff=0.25)), run_time=v.frac(0.25))
        left = VGroup(*balls[1:])
        # WHY: name the tempting wrong move and show it failing on the picture, before the right one.
        bad = self.chance("2nd red", f1, 0.1)
        bad[2][0].set_color(RED_BALL)
        with self.voice(f"Tempting: the second ball is red with chance {f1[0]} out of {f1[1]} again.") as v:
            self.play(FadeIn(bad), run_time=v.frac(0.4))
        with self.voice(f"But look at the bag: there are no longer {f1[1]} balls in it.") as v:
            self.play(self.spot(bad[2][2:]), run_time=v.frac(0.3))
            self.play(self.spot(left), self.wrong(bad, f"Not put back: the second pick is not ${fr(f1)}$ "
                                                       "again; count it in the smaller bag."), run_time=v.frac(0.5))
        self.play(FadeOut(bad), FadeOut(bad.edpipe_cross), self.spot(), run_time=0.5)
        e2 = self.chance("2nd red", f2, 0.1)
        with self.voice(f"The bag has changed. Only {f2[1]} balls are left, and only {f2[0]} of them are red.") as v:
            self.play(sack.animate.stretch_to_fit_width(left.width + 0.6).move_to(left), run_time=v.frac(0.3))
            self.play(LaggedStart(*[Indicate(b, color=WHITE, scale_factor=1.25) for b in balls[1:RED]],
                                  lag_ratio=0.3), run_time=v.frac(0.3))
        with self.voice(f"So the second ball is red too with chance {f2[0]} out of {f2[1]}.") as v:
            self.count_into(VGroup(*balls[1:RED]), left, e2, v.frac(0.6))

        # ---- why the two chances multiply: every possible pair, listed ----------------------
        # WHY: the hard step gets the small visual steps. The rule is seen in the list before it is named.
        order = "R" * RED + "B" * BLUE
        rows, good = VGroup(), []
        for i in range(TOTAL):
            row = VGroup()
            for j in range(TOTAL):
                if j == i:
                    continue
                frame = Rectangle(width=0.95, height=0.45, stroke_color=GRAY, stroke_width=1.5)
                pair = VGroup(ball(order[i], 0.12), ball(order[j], 0.12)).arrange(RIGHT, buff=0.08)
                cell = VGroup(frame, pair.move_to(frame))
                row.add(cell)
                if order[i] == "R" and order[j] == "R":
                    good.append(cell)
            rows.add(row.arrange(RIGHT, buff=0))
        rows.arrange(DOWN, buff=0).scale(0.9).move_to([BAG_AT[0], -1.7, 0])
        assert len(good) == good_pairs and sum(len(r) for r in rows) == all_pairs
        with self.voice("How do the two chances combine? List every way to take two balls.") as v:
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.25),
                      run_time=v.frac(0.7))
        with self.voice(f"Each row is a first ball, each box a second ball. {TOTAL} rows of {TOTAL - 1} boxes: "
                        f"{all_pairs} ways, all equally likely."):
            pass
        red_rows = SurroundingRectangle(VGroup(*rows[:RED]), color=RED_BALL, buff=0.05)
        with self.voice(f"The first ball is red in {f1[0]} of the {f1[1]} rows.") as v:
            self.play(Create(red_rows), run_time=v.frac(0.7))
        with self.voice(f"Inside each of those rows, the second ball is red in {f2[0]} of the {f2[1]} boxes. "
                        f"That is {good_pairs} boxes out of {all_pairs}.") as v:
            self.wait(v.frac(0.3))
            self.play(*[c[0].animate.set_fill(ANSWER, opacity=0.55) for c in good], run_time=v.frac(0.3))
        self.hold()

        # ---- the working, in the question's own numbers -------------------------------------
        # WHY: the two fractions already on the board slide into the product: nothing is retyped.
        with self.voice(f"A part of a part means multiply. {f1[0]} out of {f1[1]}, times {f2[0]} out of "
                        f"{f2[1]}, is {unsimplified[0]} out of {unsimplified[1]}.") as v:
            e3 = self.product("both red", [fr(f1), r"\times", fr(f2), "=", fr(unsimplified), "=", tex(ans)],
                              RED_BALL, -1.2, (e1, e2), v.frac(0.45))
            self.play(FadeIn(e3[5:7]), run_time=v.frac(0.2))
        box = SurroundingRectangle(e3[8], color=ANSWER, buff=0.08)
        with self.voice(f"Divide the top and the bottom by {divide_by}. The answer is "
                        f"{ans.numerator} out of {ans.denominator}.") as v:
            self.play(FadeIn(e3[7:]), run_time=v.frac(0.4))
            self.play(Create(box), run_time=v.frac(0.3))
        self.note("answer", f"Q1, both red, not put back: ${fr(unsimplified)} = {tex(ans)}$")
        self.hold()

        # ---- the answer, checked on the picture ---------------------------------------------
        # WHY: put the result back on the picture: the green boxes ARE the answer, counted again.
        with self.voice(f"Check it on the list: {good_pairs} green boxes out of {all_pairs} "
                        f"is {ans.numerator} out of {ans.denominator}.") as v:
            self.play(self.spot(VGroup(*good)), run_time=v.frac(0.3))
            self.play(self.spot(e3[6]), run_time=v.frac(0.3))
            self.play(self.check(rows), self.spot(), run_time=v.frac(0.3))

        # ---- the same steps with words for symbols; the idea is named last -------------------
        # WHY: symbols only after the numbers, and they come out of the numbers: each fraction of
        #      the working turns into the name of its chance, straight underneath it.
        rule = MathTex(r"P(\text{1st, then 2nd})", "=", r"P(\text{1st})", r"\times",
                       r"P(\text{2nd, after the 1st})", font_size=30).move_to([COL_X, -2.25, 0])
        with self.voice("In general: the chance of the first, times the chance of the second after the first "
                        "has happened.") as v:
            self.play(*[TransformFromCopy(e3[i], rule[i]) for i in range(5)], run_time=v.frac(0.5))
        with self.voice("So always count the second pick in the changed bag.") as v:
            self.play(self.spot(e2[2]), run_time=v.frac(0.4))
        self.play(self.spot(), run_time=0.4)
        self.hold()


class S02_Q2(BagScene):
    SECTION = "Q2: both red, put back"
    NEW = ["put back: the bag is the same for the second pick"]

    def construct(self):
        # WHY: question first; the same bag is drawn again because this section stands alone.
        q, balls, sack = self.open(BAG + " " + Q2)
        reds = VGroup(*balls[:RED])
        with self.voice("Same bag. This time the first ball is put back before the second pick. "
                        "How likely are two reds now?") as v:
            self.play(FadeIn(q), run_time=0.8)
            self.play(Create(sack), FadeIn(balls), run_time=v.frac(0.3))

        # WHY: easy goes fast. The first pick is known from Q1, so it is written and passed.
        e1 = self.chance("1st red", v1a, 1.3)
        out, home = balls[0], balls[0].get_center()
        with self.voice(f"The first pick is as before: {v1a[0]} red out of {v1a[1]}.") as v:
            self.play(q.animate.set_opacity(0.45), run_time=v.frac(0.15))
            self.count_into(reds, balls, e1, v.frac(0.45))
            self.play(out.animate.move_to(BAG_AT + DOWN * 1.3), run_time=v.frac(0.3))

        # WHY: the one new idea is a motion: the ball goes back, and the count is the same count.
        # WHY: the tempting wrong move here is the habit from Q1: the smaller bag.
        bad = self.chance("2nd red", f2, 0.1)
        bad[2][0].set_color(RED_BALL)
        with self.voice(f"Question one's habit says {f2[0]} out of {f2[1]}. But the ball goes back.") as v:
            self.play(FadeIn(bad), run_time=v.frac(0.3))
            self.play(out.animate.move_to(home), run_time=v.frac(0.3))
            self.play(self.spot(balls), self.wrong(bad, f"Put back: the bag is unchanged, so the second pick is "
                                                         f"${fr(v1b)}$, not ${fr(f2)}$."), run_time=v.frac(0.3))
        self.play(FadeOut(bad), FadeOut(bad.edpipe_cross), self.spot(), run_time=0.5)
        e2 = self.chance("2nd red", v1b, 0.1)
        with self.voice(f"The bag is exactly as it was: {v1b[1]} balls, "
                        f"{v1b[0]} of them red.") as v:
            self.play(LaggedStart(*[Indicate(b, color=WHITE, scale_factor=1.25) for b in reds], lag_ratio=0.3),
                      run_time=v.frac(0.3))
        with self.voice(f"So the second pick is red with chance {v1b[0]} out of {v1b[1]} again.") as v:
            self.count_into(reds, balls, e2, v.frac(0.6))

        with self.voice(f"Multiply: {v1a[0]} out of {v1a[1]}, times {v1b[0]} out of {v1b[1]}, is "
                        f"{v1.numerator} out of {v1.denominator}.") as v:
            e3 = self.product("both red", [fr(v1a), r"\times", fr(v1b), "=", tex(v1)], RED_BALL, -1.2,
                              (e1, e2), v.frac(0.45))
            self.play(FadeIn(e3[5:]), run_time=v.frac(0.2))
            self.play(Create(SurroundingRectangle(e3[6], color=ANSWER, buff=0.08)), run_time=v.frac(0.2))
        self.note("answer", f"Q2, both red, put back: ${tex(v1)}$")
        self.hold()

        # WHY: the check, on the picture: Q1's line comes back underneath. Only the second fraction
        #      differs, and the bag shows why: with the ball back, more reds are left for the second pick.
        assert wrong == v1 and wrong != ans
        old = MathTex(fr(f1), r"\times", fr(f2), "=", tex(ans), font_size=32)
        tint(old, RED_BALL, 0, 2)
        old_tag = Text("Q1, not put back:", font_size=24, color=GRAY_A)
        cmp_row = VGroup(old_tag, old).arrange(RIGHT, buff=0.3).move_to([COL_X, -2.25, 0])
        with self.voice(f"Check: question one, ball out, gave {ans.numerator} out of {ans.denominator}. "
                        "With the ball back, more reds stay, so the chance is higher.") as v:
            self.play(FadeIn(cmp_row), run_time=v.frac(0.3))
            self.play(self.spot(e3[4]), run_time=v.frac(0.15))
            self.play(self.spot(old[2]), run_time=v.frac(0.15))
            self.play(self.spot(reds), self.check(e3[6]), run_time=v.frac(0.3))
        with self.voice("So always ask first: does the ball go back?") as v:
            self.play(self.spot(), run_time=v.frac(0.3))
        self.hold()


class S03_Q3(BagScene):
    SECTION = "Q3: both blue, not put back"
    NEW = []            # the same method as Q1 with the other colour: routine, so it goes fast

    def construct(self):
        q, balls, sack = self.open(BAG + " " + Q3)
        blues = VGroup(*balls[RED:])
        with self.voice("Last one. The first ball is not put back, and we want both balls blue.") as v:
            self.play(FadeIn(q), run_time=0.8)
            self.play(Create(sack), FadeIn(balls), run_time=v.frac(0.3))

        # WHY: easy goes fast: three spoken lines, the picture doing the counting each time.
        e1 = self.chance("1st blue", v2a, 1.3)
        with self.voice(f"First pick: {v2a[0]} blue out of {v2a[1]}.") as v:
            self.play(q.animate.set_opacity(0.45), run_time=v.frac(0.2))
            self.count_into(blues, balls, e1, v.frac(0.6))
        out = balls[TOTAL - 1]
        left = VGroup(*balls[:TOTAL - 1])
        e2 = self.chance("2nd blue", v2b, 0.1)
        with self.voice(f"One blue is gone, so the second pick is {v2b[0]} blue out of the "
                        f"{v2b[1]} left.") as v:
            self.play(out.animate.move_to(BAG_AT + DOWN * 1.3 + RIGHT * 0.6),
                      sack.animate.stretch_to_fit_width(left.width + 0.6).move_to(left), run_time=v.frac(0.35))
            self.count_into(VGroup(*balls[RED:TOTAL - 1]), left, e2, v.frac(0.45))
        with self.voice(f"Multiply: {v2_unsimplified[0]} out of {v2_unsimplified[1]}, which simplifies to "
                        f"{v2.numerator} out of {v2.denominator}.") as v:
            e3 = self.product("both blue", [fr(v2a), r"\times", fr(v2b), "=", fr(v2_unsimplified), "=", tex(v2)],
                              BLUE_BALL, -1.2, (e1, e2), v.frac(0.4))
            self.play(FadeIn(e3[5:]), run_time=v.frac(0.25))
            self.play(Create(SurroundingRectangle(e3[8], color=ANSWER, buff=0.08)), run_time=v.frac(0.2))
        self.note("answer", f"Q3, both blue, not put back: ${fr(v2_unsimplified)} = {tex(v2)}$")
        self.wait(1.5)
