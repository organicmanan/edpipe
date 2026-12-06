"""Gold-standard example: diode + resistor + source, solved with a load line. Raw Manim 0.22.1.

Read this for: a circuit drawn from tiny per-file helpers, a graph whose every point comes from the
solution file, an operating point that MOVES when a given is changed (ValueTracker), and current
dots whose speed is the solved current. Copy-adapt the helpers; do not import them.

Render:  manim -ql examples/circuit_diode_loadline.py DiodeLoadLine
Every number comes from circuit_diode_loadline_solution.py. Nothing numeric is typed here.

Conventions used in every beat below:
  # SAY:  the spoken line for the beat (a voice module replaces these comments later)
  # WHY:  the teaching principle the beat serves
Colour is a thread: DIODE_C is the diode (symbol, curve, equation), LOAD_C is the source+resistor
(symbols, load line, equation), Q_C is the operating point and the current that flows there.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manim import *

from circuit_diode_loadline_solution import (
    ID, IS, R, VD, VS, VS_SWEEP, VT, I_INTERCEPT, T, diode_i, load_i, q_point,
)

DIODE_C, LOAD_C, Q_C = ORANGE, BLUE_C, YELLOW
SW = 3.5                                    # stroke width of every wire and part


# ---- per-video helpers: each returns a VGroup with terminal accessors .a() and .b() ---------
def wire(*pts, color=WHITE):
    """Orthogonal wire through the given corner points."""
    return VMobject(color=color, stroke_width=SW).set_points_as_corners([np.array(p, dtype=float) for p in pts])


def resistor(a, b, color=WHITE, n=6, amp=0.14, body=0.9):
    """Zigzag resistor from point a to point b (any direction). Leads fill whatever the body leaves."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    u = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-u[1], u[0], 0])
    s = (a + b) / 2 - u * body / 2
    zig = [s + u * body * (i + 0.5) / n + nrm * amp * (-1) ** i for i in range(n)]
    z = VMobject(color=color, stroke_width=SW).set_points_as_corners([a, s, *zig, s + u * body, b])
    g = VGroup(z)
    g.a, g.b = z.get_start, z.get_end
    return g


def diode(a, b, color=WHITE, size=0.3):
    """Diode pointing from a (anode) to b (cathode): lead, triangle, bar, lead."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    u = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-u[1], u[0], 0])
    m = (a + b) / 2
    tri = Polygon(m - u * size / 2 + nrm * size / 2, m - u * size / 2 - nrm * size / 2, m + u * size / 2,
                  color=color, stroke_width=SW)
    bar = Line(m + u * size / 2 + nrm * size / 2, m + u * size / 2 - nrm * size / 2, color=color, stroke_width=SW)
    g = VGroup(Line(a, m - u * size / 2, color=color, stroke_width=SW), tri, bar,
               Line(m + u * size / 2, b, color=color, stroke_width=SW))
    g.a, g.b = g[0].get_start, g[3].get_end
    return g


def vsource(a, b, color=WHITE, r=0.36):
    """DC source, a = negative terminal, b = positive terminal: circle with + and - inside."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    u = (b - a) / np.linalg.norm(b - a)
    m = (a + b) / 2
    g = VGroup(Line(a, m - u * r, color=color, stroke_width=SW), Circle(radius=r, color=color, stroke_width=SW).move_to(m),
               Line(m + u * r, b, color=color, stroke_width=SW),
               MathTex("+", font_size=28, color=color).move_to(m + u * r * 0.45),
               MathTex("-", font_size=28, color=color).move_to(m - u * r * 0.45))
    g.a, g.b = g[0].get_start, g[2].get_end
    return g


def flow_dots(path, speed, n=7, color=Q_C):
    """Dots circulating along `path`. speed() returns scene units per second, so it can follow a tracker."""
    length = sum(np.linalg.norm(q - p) for p, q in zip(path.get_anchors()[:-1], path.get_anchors()[1:]))
    dots = VGroup(*[Dot(radius=0.06, color=color) for _ in range(n)])
    dots.phase = 0.0

    def step(m, dt):
        m.phase = (m.phase + dt * speed() / length) % 1
        for i, d in enumerate(m):
            d.move_to(path.point_from_proportion((m.phase + i / n) % 1))

    step(dots, 0)
    dots.add_updater(step)
    return dots


class DiodeLoadLine(Scene):
    def construct(self):
        # ---- beat 1: the question -----------------------------------------------------------
        # SAY: "A two volt source drives a diode through a hundred ohms. The diode follows the
        #       exponential law shown. Find the operating point: the diode's voltage and current."
        # WHY: the exam question is on screen within five seconds; no teaser, no analogy.
        question = Text(f"A {T['VS']} V source drives a diode through {T['R']} Ω. Find the operating point.",
                        font_size=28).to_edge(UP, buff=0.3)
        model = MathTex(r"I = I_S\left(e^{V/V_T}-1\right),\quad I_S = 1\,\text{pA},\; V_T = 25\,\text{mV}",
                        font_size=30, color=DIODE_C).next_to(question, DOWN, buff=0.2)
        assert abs(IS - 1e-12) < 1e-20 and abs(VT - 0.025) < 1e-12      # the typed model text matches the solution
        self.play(FadeIn(question), run_time=0.8)
        self.play(FadeIn(model), run_time=0.6)
        self.wait(2.5)

        # ---- beat 2: draw the actual circuit ------------------------------------------------
        # SAY: "Here is the circuit. One loop, so one current flows through everything."
        # WHY: draw the real circuit first; every later equation points back at a part of it.
        TL, TR, BL, BR = [-6.2, 1.7, 0], [-3.9, 1.7, 0], [-6.2, -0.7, 0], [-3.9, -0.7, 0]
        src = vsource(BL, TL, color=LOAD_C)
        res = resistor([-5.8, 1.7, 0], [-4.3, 1.7, 0], color=LOAD_C)
        dio = diode(TR, BR, color=DIODE_C)
        wires = VGroup(wire(src.b(), res.a()), wire(res.b(), dio.a()), wire(dio.b(), BR, BL, src.a()))
        l_vs = MathTex(rf"{T['VS']}\,\text{{V}}", font_size=30, color=LOAD_C).next_to(src[1], RIGHT, buff=0.15)
        l_r = MathTex(rf"{T['R']}\,\Omega", font_size=30, color=LOAD_C).next_to(res, DOWN, buff=0.15)
        l_vd = MathTex(r"V_D", font_size=32, color=DIODE_C).next_to(dio[1], RIGHT, buff=0.25)
        circuit = VGroup(src, res, dio, wires, l_vs, l_r, l_vd)
        self.play(Create(src), Create(res), Create(dio), Create(wires), run_time=1.6)
        self.play(FadeIn(l_vs), FadeIn(l_r), FadeIn(l_vd), run_time=0.6)
        self.wait(1)

        # ---- beat 3: axes, then the diode's own rule as a curve -----------------------------
        # SAY: "Plot current against the diode's voltage. The diode allows only the points on
        #       this curve: almost nothing below half a volt, then it shoots up."
        # WHY: one focus at a time. The diode flashes in the circuit as its curve is drawn in the
        #      same colour, so the curve reads as "the diode".
        ax = Axes(x_range=[0, 3.2, 0.5], y_range=[0, 32, 5], x_length=6.4, y_length=4.3, tips=False,
                  axis_config={"include_numbers": True, "font_size": 24, "stroke_width": 2}).move_to([2.6, -0.75, 0])
        xl = MathTex(r"V\;(\text{V})", font_size=28).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = MathTex(r"I\;(\text{mA})", font_size=28).next_to(ax.y_axis, UP, buff=0.15)
        v_top = VT * np.log(31.5e-3 / IS + 1)                      # where the curve leaves the plot
        curve = ax.plot(lambda v: diode_i(v) * 1e3, x_range=[0, v_top, 0.004], color=DIODE_C, stroke_width=4)
        l_curve = Text("diode", font_size=24, color=DIODE_C).next_to(curve.get_end(), RIGHT, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=1.2)
        self.play(Indicate(dio, color=DIODE_C, scale_factor=1.15), Create(curve), run_time=2.2)
        self.play(FadeIn(l_curve), run_time=0.4)
        self.wait(1)

        # ---- beat 4: the rest of the circuit gives a second rule: the load line -------------
        # SAY: "The source and resistor give a second rule. If the diode took zero volts, all two
        #       volts sit on the resistor: twenty milliamps. If no current flowed, the diode would
        #       see the full two volts. Every case in between lies on the straight line joining them."
        # WHY: numbers first. Two concrete what-ifs build the line before any formula appears.
        p_i = Dot(ax.c2p(0, I_INTERCEPT * 1e3), color=LOAD_C, radius=0.08)
        p_v = Dot(ax.c2p(VS, 0), color=LOAD_C, radius=0.08)
        l_pi = MathTex(rf"\tfrac{{{T['VS']}\,\text{{V}}}}{{{T['R']}\,\Omega}}={T['IMAX']}\,\text{{mA}}",
                       font_size=28, color=LOAD_C).next_to(p_i, RIGHT, buff=0.2).shift(UP * 0.15)
        l_pv = MathTex(rf"{T['VS']}\,\text{{V}}", font_size=28, color=LOAD_C).next_to(p_v, UR, buff=0.12)
        self.play(Indicate(VGroup(src, res), color=LOAD_C, scale_factor=1.1), FadeIn(p_i, scale=2), FadeIn(l_pi), run_time=1.4)
        self.wait(1.2)
        self.play(FadeIn(p_v, scale=2), FadeIn(l_pv), run_time=1)
        self.wait(1)
        vs = ValueTracker(VS)                                      # the given we will later slide
        load = always_redraw(lambda: Line(ax.c2p(0, load_i(0, vs.get_value()) * 1e3), ax.c2p(vs.get_value(), 0),
                                          color=LOAD_C, stroke_width=4))
        l_load = Text("load line", font_size=24, color=LOAD_C).add_updater(
            lambda m: m.next_to(ax.c2p(0.6 * vs.get_value(), load_i(0.6 * vs.get_value(), vs.get_value()) * 1e3), UR, buff=0.1))
        self.play(Create(load), FadeIn(l_load), run_time=1.2)
        load.resume_updating()
        eq_load = MathTex(r"I", r"=", r"\frac{V_S - V_D}{R}", font_size=34, color=LOAD_C).move_to([-5.0, -1.6, 0])
        self.play(FadeIn(eq_load, shift=UP * 0.2), run_time=0.8)   # symbols only after the numbers
        self.wait(1)

        # ---- beat 5: both rules at once: the crossing is the answer -------------------------
        # SAY: "The circuit must obey both rules at once. Only one point does: where they cross.
        #       Read it off: zero point five eight four volts, fourteen point two milliamps."
        # WHY: this is the idea of the whole problem, so it gets its own beat and the only yellow.
        q = always_redraw(lambda: Dot(ax.c2p(q_point(vs.get_value())[0], q_point(vs.get_value())[1] * 1e3),
                                      color=Q_C, radius=0.1))
        drop_v = always_redraw(lambda: DashedLine(q.get_center(), ax.c2p(q_point(vs.get_value())[0], 0), color=Q_C, stroke_width=2))
        drop_i = always_redraw(lambda: DashedLine(q.get_center(), ax.c2p(0, q_point(vs.get_value())[1] * 1e3), color=Q_C, stroke_width=2))
        l_q = MathTex("Q", font_size=34, color=Q_C).add_updater(lambda m: m.next_to(q, UR, buff=0.08))
        self.play(FadeOut(l_pi), FadeOut(l_pv), run_time=0.4)
        self.play(FadeIn(q, scale=3), FadeIn(l_q), run_time=0.8)
        self.play(Create(drop_v), Create(drop_i), run_time=0.8)
        ans = VGroup(MathTex(rf"V_D = {T['VD']}\,\text{{V}}", font_size=34, color=DIODE_C),
                     MathTex(rf"I_D = {T['ID']}\,\text{{mA}}", font_size=34, color=Q_C)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        ans.next_to(eq_load, DOWN, buff=0.35)
        box = SurroundingRectangle(ans, color=Q_C, buff=0.15, stroke_width=2)
        self.play(FadeIn(ans), run_time=0.8)
        self.play(Create(box), run_time=0.5)

        # SAY: "That current now flows round the loop."
        # WHY: motion only where it means something: dot speed is the solved current.
        loop = wire(BL, TL, TR, BR, BL)
        K = 1.3 / ID                                               # scene units per second per amp
        dots = flow_dots(loop, lambda: K * q_point(vs.get_value())[1])
        self.play(FadeIn(dots), run_time=0.5)
        self.wait(2.5)

        # ---- beat 6: slide the given, watch Q ----------------------------------------------
        # SAY: "Now raise the source to three volts. The line slides out, parallel to itself.
        #       Q climbs the curve: the current nearly doubles, but the diode voltage barely moves.
        #       Drop to one volt: the current collapses, and the voltage is still about point six."
        # WHY: change is the idea here, so this is the one long animation. The same numbers drive
        #      the line, the point, the read-outs and the dot speed.
        self.play(FadeOut(box), FadeOut(ans), run_time=0.4)
        rd = VGroup(
            VGroup(MathTex("V_S =", font_size=34, color=LOAD_C), DecimalNumber(VS, num_decimal_places=2, font_size=34, color=LOAD_C),
                   MathTex(r"\text{V}", font_size=34, color=LOAD_C)).arrange(RIGHT, buff=0.12),
            VGroup(MathTex("V_D =", font_size=34, color=DIODE_C), DecimalNumber(VD, num_decimal_places=3, font_size=34, color=DIODE_C),
                   MathTex(r"\text{V}", font_size=34, color=DIODE_C)).arrange(RIGHT, buff=0.12),
            VGroup(MathTex("I_D =", font_size=34, color=Q_C), DecimalNumber(ID * 1e3, num_decimal_places=1, font_size=34, color=Q_C),
                   MathTex(r"\text{mA}", font_size=34, color=Q_C)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(eq_load, DOWN, buff=0.3)
        rd[0][1].add_updater(lambda m: m.set_value(vs.get_value()))
        rd[1][1].add_updater(lambda m: m.set_value(q_point(vs.get_value())[0]))
        rd[2][1].add_updater(lambda m: m.set_value(q_point(vs.get_value())[1] * 1e3))
        self.play(FadeIn(rd), FadeOut(p_i), FadeOut(p_v), run_time=0.6)
        self.play(vs.animate.set_value(VS_SWEEP[1]), run_time=3.5)
        self.wait(1.5)
        self.play(vs.animate.set_value(VS_SWEEP[0]), run_time=4.5)
        self.wait(1.5)
        self.play(vs.animate.set_value(VS), run_time=2.5)

        # ---- beat 7: the takeaway the exam wants --------------------------------------------
        # SAY: "That is why we often just call a conducting diode about point six or point seven
        #       volts. The load line is the exact version of that shortcut."
        # WHY: the answer is restated on the picture, and the board still holds all the working.
        band = Rectangle(width=abs(ax.c2p(q_point(VS_SWEEP[1])[0], 0)[0] - ax.c2p(q_point(VS_SWEEP[0])[0], 0)[0]),
                         height=ax.y_length, color=DIODE_C, stroke_width=0, fill_color=DIODE_C, fill_opacity=0.3)
        band.move_to(ax.c2p((q_point(VS_SWEEP[0])[0] + q_point(VS_SWEEP[1])[0]) / 2, 16))
        note = Text("VD stays near 0.6 V", font_size=26, color=DIODE_C).move_to(ax.c2p(2.05, 27))
        self.play(FadeIn(band), FadeIn(note), run_time=0.8)
        final = SurroundingRectangle(VGroup(rd[1], rd[2]), color=Q_C, buff=0.12, stroke_width=2)
        self.play(Create(final), run_time=0.6)
        self.wait(3)
