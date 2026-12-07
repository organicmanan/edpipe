"""Motion driven by values: a point and its tangent ride y = sin x, then the area under it grows.

Every moving thing is redrawn from one ValueTracker (an index into the solution's trace), so the
picture changes continuously and the readouts always agree with it.

Build (from this folder's parent, after running value_motion_solution.py once):
    bash <skill>/scripts/build_video.sh examples/value_motion.py -ql
"""
from edpipe_kit import *

N_LAST = 120                     # last index of the trace arrays (121 samples)


def sine_axes(scene):
    """Axes and the curve, sized to the left part of the free area, with room for the tangent."""
    left, right = scene.area().cols(0.72, 0.28)
    ax = Axes(x_range=[0, 2 * PI + 0.2, PI / 2], y_range=[-1.3, 1.3, 1],
              x_length=left.width - 1.6, y_length=left.height - 0.8,
              axis_config={"color": GRAY_B, "include_tip": False}).move_to(left.center)
    T = scene.trace()
    curve = VMobject(color=BLUE, stroke_width=4).set_points_smoothly(
        [ax.c2p(x, y) for x, y in zip(T["x"], T["y"])])
    return ax, curve, right


class S01_Slope(LessonScene):
    SECTION = "The slope of sin x"

    def construct(self):
        T = self.trace()
        ax, curve, right = sine_axes(self)
        name = MathTex(r"y = \sin x", font_size=40, color=GIVEN)
        name.move_to([right.center[0], right.top - 0.5, 0])

        k = ValueTracker(0)                              # the one number everything follows

        def i():
            return int(round(k.get_value()))

        def at():
            return ax.c2p(T["x"][i()], T["y"][i()])

        def tangent():                                   # a fixed-length segment along the slope
            j = i()
            x, y, s = T["x"][j], T["y"][j], T["slope"][j]
            d = ax.c2p(x + 0.5, y + 0.5 * s) - ax.c2p(x - 0.5, y - 0.5 * s)
            d = d / np.linalg.norm(d) * 1.1
            return Line(at() - d, at() + d, color=ASKED, stroke_width=4)

        dot = always_redraw(lambda: Dot(at(), radius=0.09, color=WHITE))
        line = always_redraw(tangent)

        # The kit's readout follows the tracker: new value every frame, same place beside its label.
        value = self.readout(r"\text{slope} =", lambda: T["slope"][i()], font_size=34, color=ASKED)
        value.move_to(right.center)

        with self.voice("Here is y equals sine x, from zero to two pi.") as v:
            self.play(Create(ax), run_time=v.frac(0.4))
            self.play(Create(curve), Write(name), run_time=v.frac(0.5))
        with self.voice("A point rides the curve, and its tangent line rides with it.") as v:
            self.play(FadeIn(dot), Create(line), FadeIn(value), run_time=0.8)
            self.play(k.animate.set_value(T["i_top"]), run_time=v.remaining * 0.9, rate_func=linear)
        with self.voice("At the top the tangent lies flat, so the slope reads zero."):
            self.play(Indicate(value[1]), run_time=1.0)
        with self.voice("Past the top the slope turns negative, down to minus one at pi.") as v:
            self.play(k.animate.set_value(T["i_pi"]), run_time=v.duration * 0.9, rate_func=linear)
        with self.voice("Then it climbs back, and at two pi the slope is one again.") as v:
            self.play(k.animate.set_value(N_LAST), run_time=v.duration * 0.9, rate_func=smooth)

        # Stop every redraw before fading, or the fade does not take.
        for m in (dot, line, value):
            m.clear_updaters()
        self.clear_screen()


class S02_Area(LessonScene):
    SECTION = "The area under sin x"

    def construct(self):
        T = self.trace()
        ax, curve, right = sine_axes(self)
        k = ValueTracker(0)

        def i():
            return int(round(k.get_value()))

        def piece(a, b, color):
            """The region between the curve and the x-axis from sample a to sample b: a cheap Polygon."""
            if b <= a:
                return VMobject()
            pts = [ax.c2p(T["x"][a], 0)] + [ax.c2p(T["x"][j], T["y"][j]) for j in range(a, b + 1)]
            pts.append(ax.c2p(T["x"][b], 0))
            return Polygon(*pts, color=color, fill_opacity=0.45, stroke_width=0)

        above = always_redraw(lambda: piece(0, min(i(), T["i_pi"]), GIVEN))
        below = always_redraw(lambda: piece(T["i_pi"], i(), WARN))
        edge = always_redraw(lambda: DashedLine(ax.c2p(T["x"][i()], 0), ax.c2p(T["x"][i()], T["y"][i()]),
                                                color=WHITE, stroke_width=3))

        value = self.readout(r"\text{area} =", lambda: T["area"][i()], font_size=34, color=ANSWER)
        value.move_to(right.center)

        with self.voice("Now sweep the area under the curve, from zero up to x.") as v:
            self.play(FadeIn(ax), Create(curve), run_time=1.0)
            self.add(above, below, edge)
            self.play(FadeIn(value), run_time=0.5)
            self.play(k.animate.set_value(T["i_pi"]), run_time=v.remaining * 0.9, rate_func=linear)
        with self.voice("At pi the area is exactly two."):
            self.play(Indicate(value[1]), run_time=1.0)
        with self.voice("Past pi the curve dips below the axis, and that area counts as negative.") as v:
            self.play(k.animate.set_value(N_LAST), run_time=v.duration * 0.9, rate_func=linear)
        with self.voice("By two pi the two parts cancel, and the area is back to zero."):
            self.play(Indicate(value[1]), run_time=1.0)

        for m in (above, below, edge, value):
            m.clear_updaters()
        self.clear_screen()
