"""Tested reference scenes for references/manim.md (Manim Community v0.22.1).

Render all (from the folder holding this file, with the skill's scripts/ on PYTHONPATH):
  mac/linux:  PYTHONPATH=<skill>/scripts ~/.edpipe/venv/bin/python -m manim -ql -a reference_examples.py
  Windows:    PYTHONPATH="<skill>\\scripts" "$USERPROFILE/.edpipe/venv/Scripts/python.exe" -m manim -ql -a reference_examples.py
Each scene shows one raw Manim pattern; copy from here instead of guessing.
In a lesson, use LessonScene and its helpers (see two_red_balls.py); they place and time things for you.
"""

from manim import *
import numpy as np
from scipy.stats import binom, norm

from edpipe_kit import TextBubble


# 1. Text, LaTeX, layout, highlighting --------------------------------------
class TextAndMath(Scene):
    def construct(self):
        title = Text("Bayes' Theorem", font_size=44).to_edge(UP)
        # Split into separate strings so each part can be addressed: eq[0], eq[1]...
        eq = MathTex(r"P(E_i \mid A)", "=", r"\frac{P(A \mid E_i)\,P(E_i)}{\sum_j P(A \mid E_j)\,P(E_j)}")
        eq[0].set_color(YELLOW)
        note = Text("posterior = likelihood × prior / evidence", font_size=28)
        note.next_to(eq, DOWN, buff=0.6)

        self.play(Write(title))
        self.play(Write(eq))
        self.play(Circumscribe(eq[2], color=BLUE))
        self.play(FadeIn(note, shift=UP * 0.3))
        self.wait()


# 2. Step-by-step derivation with TransformMatchingTex -----------------------
class Derivation(Scene):
    def construct(self):
        # Parts whose TeX string is identical on both lines glide into place; every other
        # part cross-fades. So split each line so that what stays the same is its own string.
        steps = [
            MathTex(r"\mathrm{Var}(X)", "=", r"E[(X-\mu)^2]"),
            MathTex(r"\mathrm{Var}(X)", "=", r"E[X^2]", "-", r"2\mu E[X] + \mu^2"),
            MathTex(r"\mathrm{Var}(X)", "=", r"E[X^2]", "-", r"\mu^2"),
        ]
        current = steps[0]
        self.play(Write(current))
        for nxt in steps[1:]:
            self.wait(0.5)
            self.play(TransformMatchingTex(current, nxt))
            current = nxt
        self.play(Create(SurroundingRectangle(current, color=GREEN, buff=0.2)))
        self.wait()


# 3. Plotting a continuous distribution and shading an area ------------------
class NormalArea(Scene):
    def construct(self):
        ax = Axes(
            x_range=[-4, 4, 1], y_range=[0, 0.45, 0.1],
            x_length=10, y_length=5,
            axis_config={"include_numbers": True, "font_size": 24},
            y_axis_config={"decimal_number_config": {"num_decimal_places": 1}},
        ).to_edge(DOWN)
        curve = ax.plot(lambda x: norm.pdf(x), color=BLUE)
        area = ax.get_area(curve, x_range=(-1, 1), color=BLUE, opacity=0.4)
        label = MathTex(r"P(-1<Z<1) \approx", f"{norm.cdf(1) - norm.cdf(-1):.4f}").to_edge(UP)

        self.play(Create(ax), run_time=1.5)
        self.play(Create(curve))
        self.play(FadeIn(area), Write(label))
        self.wait()


# 4. Discrete distribution bars + live parameter (ValueTracker) --------------
class PoissonBars(Scene):
    def construct(self):
        lam = ValueTracker(1.0)
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 0.4, 0.1], x_length=10, y_length=5,
                  axis_config={"include_numbers": True, "font_size": 24}).to_edge(DOWN)

        # GOTCHA: never call scipy inside an updater/always_redraw closure -- Manim's
        # cache hashes the closure and crashes on scipy objects. Use plain math here.
        from math import exp, factorial

        def bars():
            l = lam.get_value()
            g = VGroup()
            for k in range(10):
                p = exp(-l) * l**k / factorial(k)
                bottom, top = ax.c2p(k, 0), ax.c2p(k, p)
                r = Rectangle(width=0.6, height=max(top[1] - bottom[1], 1e-3),
                              fill_color=TEAL, fill_opacity=0.8, stroke_width=1)
                r.move_to(bottom, aligned_edge=DOWN)
                g.add(r)
            return g

        bar_group = always_redraw(bars)
        readout = always_redraw(lambda: MathTex(rf"\lambda = {lam.get_value():.2f}").to_corner(UR))

        self.add(ax, bar_group, readout)
        self.play(lam.animate.set_value(5), run_time=3)
        self.play(lam.animate.set_value(2.5), run_time=2)
        self.wait()


# 5. Markov chain state diagram (built by hand, not DiGraph) + transition matrix
class MarkovChain(Scene):
    def construct(self):
        P = [[0.5, 0.3, 0.2], [0.2, 0.6, 0.2], [0.1, 0.4, 0.5]]
        # GOTCHA: Graph/DiGraph draws i->j and j->i on top of each other and has no
        # self-loops or edge labels. For Markov chains build the diagram by hand.
        pos = {1: np.array([-5.5, -1.5, 0]), 2: np.array([-3, 1.8, 0]), 3: np.array([-0.5, -1.5, 0])}
        nodes = {s: VGroup(Circle(0.4, color=BLUE, fill_opacity=0.3), MathTex(str(s))).move_to(p)
                 for s, p in pos.items()}
        arrows, labels = VGroup(), VGroup()
        for i in pos:
            for j in pos:
                p = P[i - 1][j - 1]
                if p == 0:
                    continue
                if i == j:  # self-loop: arc outside the node, away from the centre
                    out = normalize(pos[i] - np.array([-3, -0.4, 0]))
                    a = CurvedArrow(pos[i] + rotate_vector(out, 0.5) * 0.4,
                                    pos[i] + rotate_vector(out, -0.5) * 0.4, angle=-4.2,
                                    tip_length=0.15)
                    lab_pt = pos[i] + out * 1.05
                else:  # curve right of travel, so i->j and j->i separate
                    d = normalize(pos[j] - pos[i])
                    a = CurvedArrow(pos[i] + d * 0.45, pos[j] - d * 0.45, angle=-0.5, tip_length=0.18)
                    # put the label on the outer side of the arc's bulge
                    mid = a.point_from_proportion(0.5)
                    chord_mid = (pos[i] + pos[j]) / 2
                    lab_pt = mid + normalize(mid - chord_mid) * 0.25
                arrows.add(a.set_stroke(width=3))
                labels.add(MathTex(f"{p}", font_size=26, color=YELLOW).move_to(lab_pt))

        matrix = Matrix(P, h_buff=1.2).scale(0.7).to_edge(RIGHT)
        mlabel = MathTex("P =").next_to(matrix, LEFT)

        self.play(*[GrowFromCenter(n) for n in nodes.values()])
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.15), run_time=2)
        self.play(FadeIn(labels))
        self.play(Write(mlabel), Write(matrix))
        self.play(Indicate(matrix.get_rows()[0]))
        self.wait()


# 6. Table (e.g. a PMF table) with a highlighted cell -----------------------
class PmfTable(Scene):
    def construct(self):
        n, p = 4, 0.5
        t = MathTable(
            [[str(k) for k in range(n + 1)],
             [f"{binom.pmf(k, n, p):.4f}" for k in range(n + 1)]],
            row_labels=[MathTex("x"), MathTex("P(X=x)")],
            include_outer_lines=True,
        ).scale(0.7)
        self.play(t.create())
        self.play(t.get_cell((2, 4)).animate.set_fill(YELLOW, opacity=0.3))  # (row, col), 1-indexed
        self.wait()


# 7. Moving camera (zoom into a detail) ------------------------------------
class ZoomIn(MovingCameraScene):
    def construct(self):
        ax = Axes(x_range=[0, 5], y_range=[0, 1], x_length=8, y_length=4)
        curve = ax.plot(lambda x: 1 - np.exp(-x), color=GREEN)
        dot = Dot(ax.input_to_graph_point(1, curve), color=YELLOW)
        self.add(ax, curve, dot)
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.scale(0.4).move_to(dot))
        self.wait()
        self.play(Restore(self.camera.frame))
        self.wait()


# 8. Text bubbles (explanations next to the thing being explained) ---------
# Raw TextBubble: you list what it must not cover in avoid=[...]. It raises if no spot is clear.
# In a LessonScene, self.say(...) does this for you and avoids everything on screen.
class Bubbles(Scene):
    def construct(self):
        coin = VGroup(Circle(0.8, color=GOLD, fill_opacity=0.6), Text("H", font_size=40)).shift(LEFT * 3)
        eq = MathTex(r"P(H)", "=", r"\frac{1}{2}").shift(RIGHT * 2.5)
        self.play(FadeIn(coin), Write(eq))
        b1 = TextBubble("A coin has 2 sides. Heads is 1 of them.", target=coin, direction=UP, avoid=[eq])
        self.play(b1.pop_in())
        self.wait(3)
        b2 = TextBubble("Ways you want on top, all the ways at the bottom.",
                        target=eq[2], direction=DOWN, max_width=4, avoid=[b1, coin, eq[0], eq[1]])
        self.play(b2.pop_in())
        self.wait(3)
        b3 = TextBubble("P means probability. H means heads.", target=eq[0], direction=UL,
                        avoid=[b1, b2, coin, eq[1], eq[2]])
        self.play(b3.pop_in())
        self.wait(3)
        self.play(b1.pop_out(), b2.pop_out(), b3.pop_out())
