"""Motion driven by values: a point and its tangent ride y = sin x, then the area under it grows.

The motion pattern, in three rules:
  1. One ValueTracker holds a REAL quantity (here x, in radians), never a sample index.
  2. Everything that moves is redrawn from that value: the closed form when there is one
     (np.sin, slope_at), else np.interp over the solution's trace arrays. Never a rounded index.
  3. A sweep that stops at a marked value animates to the solution's exact constant
     (x.animate.set_value(X_TOP)), so the number on screen is exactly the value that is spoken.

Build (after running value_motion_solution.py once):
    bash <skill>/scripts/build_video.sh lessons/value_motion.py -ql
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manim import *
import numpy as np

from edpipe_kit import Narrated, trace
from value_motion_solution import X_END, X_PI, X_TOP, slope_at

CURVE_C, SLOPE_C, AREA_C, BELOW_C = BLUE_C, YELLOW, GREEN_C, RED_C


def title(tex):
    return Tex(tex, font_size=44).to_corner(UL, buff=0.45)


def sine_axes():
    """Axes on the left two thirds. Tick labels sit under the plot, clear of the curve's dip."""
    ax = Axes(x_range=[0, X_END + 0.25, PI / 2], y_range=[-1.4, 1.4, 1], x_length=8.4, y_length=4.6,
              axis_config={"color": GREY_B, "include_tip": False}).move_to([-2.2, -0.45, 0])
    ticks = VGroup(*[MathTex(s, font_size=34, color=GREY_A).next_to(ax.c2p(v, -1.4), DOWN, buff=0.1)
                     for v, s in [(X_TOP, r"\frac{\pi}{2}"), (X_PI, r"\pi"),
                                  (3 * X_TOP, r"\frac{3\pi}{2}"), (X_END, r"2\pi")]])
    ys = VGroup(*[MathTex(s, font_size=30, color=GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.2)
                  for v, s in [(1, "1"), (-1, "-1")]])
    curve = ax.plot(np.sin, x_range=[0, X_END], color=CURVE_C, stroke_width=5)
    return ax, VGroup(ticks, ys), curve


def value_row(label, color):
    """A MathTex label and a DecimalNumber beside it. The number's left edge stays put as it changes."""
    row = MathTex(label, r"\,0.00", font_size=40, color=color)   # "0.00" only fixes the baseline
    num = DecimalNumber(0, num_decimal_places=2, font_size=40, color=color)
    num.move_to(row[1], aligned_edge=LEFT)
    return VGroup(row[0], num)


def clean(v):
    """Round for display and turn -0.0 into 0.0, so a stop at a zero reads 0.00, not -0.00."""
    return round(float(v), 2) + 0.0


class S01_Slope(Narrated, Scene):
    CHAPTER = "The slope of sin x"

    def construct(self):
        ax, labels, curve = sine_axes()
        head = title(r"The slope of $y = \sin x$")
        rule = MathTex(r"\frac{d}{dx}\sin x = \cos x", font_size=40).move_to([4.6, 1.9, 0])

        x = ValueTracker(0.0)                                  # rule 1: the tracker IS x

        def point():
            return ax.c2p(x.get_value(), np.sin(x.get_value()))  # rule 2: closed form

        def tangent():
            xv, s = x.get_value(), slope_at(x.get_value())
            d = ax.c2p(1, s) - ax.c2p(0, 0)                    # direction (1, slope) on screen
            d = d / np.linalg.norm(d) * 1.1
            return Line(point() - d, point() + d, color=SLOPE_C, stroke_width=4)

        dot = always_redraw(lambda: Dot(point(), radius=0.09, color=WHITE).set_z_index(2))
        line = always_redraw(tangent)

        x_row, s_row = value_row("x =", WHITE), value_row(r"\text{slope} =", SLOPE_C)
        VGroup(x_row, s_row).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([4.6, -0.2, 0])
        x_row[1].add_updater(lambda m: m.set_value(clean(x.get_value())))
        s_row[1].add_updater(lambda m: m.set_value(clean(slope_at(x.get_value()))))

        with self.voice("Here is y equals sine x, from zero to two pi. Its slope is cosine x."):
            self.play(FadeIn(head), Create(ax), FadeIn(labels), run_time=1.2)
            self.play(Create(curve), Write(rule), run_time=1.6)
        with self.voice("A point rides the curve, and its tangent rides with it."):
            self.play(FadeIn(dot), Create(line), FadeIn(x_row), FadeIn(s_row), run_time=0.8)
            self.play(x.animate.set_value(X_TOP), run_time=2.5, rate_func=smooth)   # rule 3
        with self.voice("At the top, x is pi over two, the tangent lies flat, and the slope is zero."):
            self.play(Circumscribe(s_row, color=SLOPE_C), run_time=1.2)
        with self.voice("Past the top the slope turns negative, down to minus one at pi."):
            self.play(x.animate.set_value(X_PI), run_time=2.5, rate_func=smooth)
            self.play(Circumscribe(s_row, color=SLOPE_C), run_time=1.0)
        with self.voice("Then it climbs back, and at two pi the slope is one again."):
            self.play(x.animate.set_value(X_END), run_time=3.0, rate_func=smooth)
            self.wait(0.6)

        # Stop the redraws before fading out, or the fade does not take.
        for m in (dot, line, x_row[1], s_row[1]):
            m.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)


class S02_Area(Narrated, Scene):
    CHAPTER = "The area under sin x"

    def construct(self):
        T = trace()                                            # x, y, area samples from the solution
        ax, labels, curve = sine_axes()
        head = title(r"The area under $y = \sin x$")
        rule = MathTex(r"\int_0^x \sin t\,dt = 1 - \cos x", font_size=40).move_to([4.6, 1.9, 0])

        x = ValueTracker(0.0)
        xs = np.array(T["x"])

        def region(a, b, color):
            """The region between the curve and the axis from x = a to x = b, ending exactly at b."""
            if b - a < 1e-6:
                return VMobject()
            inner = xs[(xs > a) & (xs < b)]
            pts = [ax.c2p(a, 0)] + [ax.c2p(v, np.sin(v)) for v in [a, *inner, b]] + [ax.c2p(b, 0)]
            return Polygon(*pts, fill_color=color, fill_opacity=0.45, stroke_width=0, stroke_opacity=0)

        above = always_redraw(lambda: region(0, min(x.get_value(), X_PI), AREA_C))
        below = always_redraw(lambda: region(X_PI, max(x.get_value(), X_PI), BELOW_C))

        def edge():
            xv = x.get_value()
            if abs(np.sin(xv)) < 1e-3:
                return VMobject()
            return Line(ax.c2p(xv, 0), ax.c2p(xv, np.sin(xv)), color=WHITE, stroke_width=3)

        bar = always_redraw(edge)

        x_row, a_row = value_row("x =", WHITE), value_row(r"\text{area} =", AREA_C)
        VGroup(x_row, a_row).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([4.6, -0.2, 0])
        x_row[1].add_updater(lambda m: m.set_value(clean(x.get_value())))
        # rule 2, the other way: np.interp over the trace arrays at the tracker's real value.
        a_row[1].add_updater(lambda m: m.set_value(clean(np.interp(x.get_value(), T["x"], T["area"]))))

        with self.voice("Now sweep the area under the curve, from zero up to x."):
            self.play(FadeIn(head), Create(ax), FadeIn(labels), Create(curve), run_time=1.2)
            self.play(Write(rule), FadeIn(x_row), FadeIn(a_row), run_time=1.0)
        with self.voice("Above the axis, the area grows as x moves right."):
            self.add(above, below, bar)
            self.play(x.animate.set_value(X_PI), run_time=3.0, rate_func=smooth)
        with self.voice("At pi the area is exactly two."):
            self.play(Circumscribe(a_row, color=AREA_C), run_time=1.2)
        with self.voice("Past pi the curve dips below the axis, and that area counts as negative."):
            self.play(x.animate.set_value(X_END), run_time=3.0, rate_func=smooth)
        with self.voice("By two pi the two parts cancel, and the area is back to zero."):
            self.play(Circumscribe(a_row, color=AREA_C), run_time=1.2)

        for m in (above, below, bar, x_row[1], a_row[1]):
            m.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
