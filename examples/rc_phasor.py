"""Gold-standard example: series RC circuit on AC, solved with rotating phasors. Raw Manim 0.22.1.

Render:  cd examples && python -m manim -ql rc_phasor.py RCPhasor
Shape:   question + circuit -> reactance -> two rotating arrows draw the two sine waves ->
         arrows added tip to tail give the source -> numbers -> the same triangle in ohms -> symbols.
Every number comes from rc_phasor_solution.py (sympy, asserted). The numbers drive the picture:
arrow lengths, wave heights, the freeze time and the angle are all imported, none typed here.

Read the comments, not just the code:
  # SAY: the narration for the beat that follows (spoken, so on-screen labels stay <= 8 words)
  # WHY: the teaching principle the beat serves
"""
from manim import *
import numpy as np
from rc_phasor_solution import (
    R_OHM, XC_OHM, Z_OHM, C_UF, W_RAD, VS_V, VR_V, VC_V, I_MA,
    PHI_RAD, PHI_ABS_DEG, PERIOD_MS, T_FLAT_MS,
)

# Colour is a thread: one colour per quantity, in the circuit, the arrows, the waves and the algebra.
C_R, C_C, C_S = "#ff9f1c", "#4cc9f0", "#ffe066"     # resistor, capacitor, source
U = 0.22                                            # scene units per volt (arrows and waves share it)
O = np.array([-4.5, -1.3, 0.0])                     # centre of the phasor diagram
W_MS = W_RAD / 1000                                 # rad per millisecond


def fit(mob, width):
    """Shrink a line of working only if it is wider than its slot."""
    return mob.scale_to_fit_width(width) if mob.width > width else mob


def circuit():
    """Source, resistor and capacitor in one loop, drawn from plain lines. Returns named parts."""
    x0, x1, y0, y1 = -6.5, -3.4, 1.55, 2.95
    src = VGroup(Circle(radius=0.3, color=C_S), MathTex(r"\sim", color=C_S, font_size=40)).move_to([x0, 2.25, 0])
    zig = VMobject(color=C_R, stroke_width=5).set_points_as_corners(
        [[-5.6, y1, 0]] + [[-5.5 + 0.2 * k, y1 + 0.16 * (-1) ** k, 0] for k in range(6)] + [[-4.4, y1, 0]])
    plates = VGroup(Line([x1 - 0.3, 2.37, 0], [x1 + 0.3, 2.37, 0]), Line([x1 - 0.3, 2.13, 0], [x1 + 0.3, 2.13, 0]))
    plates.set_color(C_C).set_stroke(width=5)
    wires = VGroup(*[Line(a, b, stroke_width=3) for a, b in [
        ([x0, 1.95, 0], [x0, y0, 0]), ([x0, y0, 0], [x1, y0, 0]), ([x1, y0, 0], [x1, 2.13, 0]),
        ([x1, 2.37, 0], [x1, y1, 0]), ([x1, y1, 0], [-4.4, y1, 0]), ([-5.6, y1, 0], [x0, y1, 0]),
        ([x0, y1, 0], [x0, 2.55, 0])]])
    labels = VGroup(
        MathTex(rf"{VS_V}\,\text{{V}}", color=C_S, font_size=30).next_to(src, RIGHT, buff=0.15),
        MathTex(rf"{R_OHM}\,\Omega", color=C_R, font_size=30).next_to(zig, DOWN, buff=0.12),
        MathTex(rf"{C_UF:g}\,\mu\text{{F}}", color=C_C, font_size=30).next_to(plates, RIGHT, buff=0.15))
    return wires, src, zig, plates, labels


class RCPhasor(Scene):
    def construct(self):
        t = ValueTracker(0.0)            # time in ms: the ONE number that moves everything
        slide = ValueTracker(0.0)        # 0: V_C drawn from the centre, 1: drawn from the tip of V_R

        # Angles of the three arrows at time t. The source is the reference: v_S = 10 sin(wt).
        ang_s = lambda: W_MS * t.get_value()
        ang_r = lambda: ang_s() - PHI_RAD                  # current (and V_R) lead the source
        ang_c = lambda: ang_r() - PI / 2                   # V_C is a quarter turn behind the current
        vec = lambda ang, volts: U * volts * np.array([np.cos(ang), np.sin(ang), 0.0])

        def phasor(start, ang, volts, colour):
            """A rotating arrow, rebuilt every frame from the tracker."""
            return always_redraw(lambda: Line(start(), start() + vec(ang(), volts), color=colour,
                                              stroke_width=6).add_tip(tip_length=0.22, tip_width=0.2))

        def ride(label, start, ang, volts, side):
            """Keep a label beside the middle of its arrow, upright, clear of the shaft."""
            def place(m):
                d = vec(ang(), volts) / (U * volts)
                n = side * np.array([-d[1], d[0], 0.0])
                m.move_to(start() + 0.5 * vec(ang(), volts)
                          + n * (0.22 + abs(n[0]) * m.width / 2 + abs(n[1]) * m.height / 2))
            label.add_updater(place)
            return label

        # ---- Beat 1: the question and the actual circuit ------------------------------------
        # SAY: "A three hundred ohm resistor and a two point five microfarad capacitor sit in series
        #       across an AC source: ten volts peak, a thousand radians per second. Find the impedance,
        #       the current, and the voltage across each part."
        # WHY: the exam question is on screen inside five seconds; no teaser, no analogy.
        question = fit(MathTex(rf"\text{{Series RC: }}R={R_OHM}\,\Omega,\ C={C_UF:g}\,\mu\text{{F}},\ "
                               rf"v_S={VS_V}\sin({W_RAD}t)\,\text{{V}}.\ \text{{ Find }}Z,\ I,\ V_R,\ V_C.", font_size=34), 13.4)
        question.to_edge(UP, buff=0.2)
        wires, src, zig, plates, labels = circuit()
        self.play(FadeIn(question), Create(wires), FadeIn(src, zig, plates, labels), run_time=1.5)
        self.wait(2.5)

        # ---- Beat 2: reactance (routine, so fast) -------------------------------------------
        # SAY: "First, how hard does the capacitor push back at this frequency? One over omega C:
        #       four hundred ohms."
        # WHY: a trivial step gets one line and two seconds; the label lands on the part itself.
        l1 = MathTex("X_C", rf"= 1/(\omega C) = 1/({W_RAD}\times{C_UF:g}\,\mu\text{{F}}) =", rf"{XC_OHM}\,\Omega",
                     font_size=32)
        l1[0].set_color(C_C), l1[2].set_color(C_C)
        fit(l1, 7.8).move_to([2.6, 2.85, 0])
        xc_label = MathTex(rf"{XC_OHM}\,\Omega", color=C_C, font_size=30).move_to(labels[2], LEFT)
        self.play(Write(l1), run_time=1.5)
        self.play(Transform(labels[2], xc_label), Indicate(plates, color=C_C))
        self.wait(1)

        # ---- Beat 3: one current, two arrows, two waves (the hard idea: go slowly) -----------
        # SAY: "The same current flows through both parts. The resistor's voltage rises and falls
        #       with the current. The capacitor's voltage is always a quarter turn behind."
        # WHY: draw the thing before the formula: two arrows whose lengths are I times each opposition.
        centre = lambda: O
        cross = VGroup(Line(O + LEFT * 2.3, O + RIGHT * 2.3), Line(O + DOWN * 2.3, O + UP * 2.3)).set_stroke(GREY_D, 1.5)
        p_r, p_c = phasor(centre, ang_r, VR_V, C_R), phasor(lambda: slide.get_value() * vec(ang_r(), VR_V) + O, ang_c, VC_V, C_C)
        tag_r = ride(MathTex(rf"I\times{R_OHM}", color=C_R, font_size=30), centre, ang_r, VR_V, +1)
        tag_c = ride(MathTex(rf"I\times{XC_OHM}", color=C_C, font_size=30),
                     lambda: slide.get_value() * vec(ang_r(), VR_V) + O, ang_c, VC_V, +1)
        self.play(FadeIn(cross), Create(p_r), FadeIn(tag_r))
        self.play(Create(p_c), FadeIn(tag_c))
        self.wait(1.5)

        # SAY: "Now let both arrows turn together, a thousand radians every second. Watch only their
        #       heights. Each height, plotted against time, is a sine wave: the two voltages you would
        #       see on a scope, peaking a quarter cycle apart."
        # WHY: motion only where change IS the idea: rotation produces the waves, nothing else moves.
        ax = Axes(x_range=[0, 19, 5], y_range=[-VS_V, VS_V, 5], x_length=8.0, y_length=2 * VS_V * U,
                  tips=False, axis_config={"color": GREY_B, "stroke_width": 2})
        ax.shift(np.array([-1.5, O[1], 0]) - ax.c2p(0, 0))
        ax_tags = VGroup(MathTex(rf"{VS_V}\,\text{{V}}", font_size=26).next_to(ax.c2p(0, VS_V), LEFT, buff=0.1),
                         MathTex(r"t", font_size=30).next_to(ax.c2p(19, 0), DOWN, buff=0.12))

        def wave(volts, phase, colour):
            """The part of volts*sin(wt + phase) that has been traced so far."""
            return always_redraw(lambda: ax.plot(lambda x: volts * np.sin(W_MS * x + phase),
                                                 x_range=[0, max(t.get_value(), 0.02), 0.05], color=colour, stroke_width=4))

        def projector(ang, volts, colour):
            """Dashed line from the arrow tip to the point being plotted: same height, by construction."""
            return always_redraw(lambda: VGroup(
                DashedLine(O + vec(ang(), volts), ax.c2p(t.get_value(), volts * np.sin(ang())),
                           color=colour, stroke_width=2, dash_length=0.08),
                Dot(ax.c2p(t.get_value(), volts * np.sin(ang())), color=colour, radius=0.07)))

        w_r, w_c = wave(VR_V, -PHI_RAD, C_R), wave(VC_V, -PHI_RAD - PI / 2, C_C)
        pr_r, pr_c = projector(ang_r, VR_V, C_R), projector(ang_c, VC_V, C_C)
        self.play(Create(ax), FadeIn(ax_tags))
        self.add(w_r, w_c, pr_r, pr_c)
        # The run stops at T_FLAT + one period: the instant V_R points along +x (cleanest triangle).
        self.play(t.animate.set_value(T_FLAT_MS + PERIOD_MS), run_time=10, rate_func=linear)
        self.remove(pr_r, pr_c)
        self.wait(1)

        # ---- Beat 4: add the arrows tip to tail -> the source --------------------------------
        # SAY: "At every instant the source voltage is the sum of the two. Adding heights is the same
        #       as adding arrows tip to tail. Slide the capacitor's arrow onto the resistor's tip."
        # WHY: the picture itself transforms into the working; nothing is wiped.
        self.play(slide.animate.set_value(1.0), run_time=1.5)
        p_s_static = Line(O, O + vec(ang_s(), VS_V), color=C_S, stroke_width=6).add_tip(tip_length=0.22, tip_width=0.2)
        tag_s = ride(MathTex(rf"I\times{Z_OHM}", color=C_S, font_size=30), centre, ang_s, VS_V, -1)
        self.play(Create(p_s_static), FadeIn(tag_s))

        # SAY: "A right triangle: three hundred and four hundred give five hundred. That long arrow
        #       IS the source, ten volts. So the current is ten over five hundred: twenty milliamps."
        # WHY: numbers first; the symbols come last, on the same triangle.
        l2 = MathTex(rf"\sqrt{{{R_OHM}^2+{XC_OHM}^2}}={Z_OHM}", r":\quad", rf"I\times{Z_OHM}\,\Omega={VS_V}\,\text{{V}}",
                     r"\;\Rightarrow\;", rf"I={I_MA}\,\text{{mA}}", font_size=32)
        l2[0].set_color(C_S), l2[2].set_color(C_S)
        fit(l2, 7.8).move_to([2.6, 2.2, 0])
        self.play(Write(l2[:2]), run_time=1.5)
        self.play(Write(l2[2:]), run_time=1.5)
        self.wait(1)
        # SAY: "Twenty milliamps through three hundred ohms: six volts. Through four hundred: eight."
        # WHY: each label changes in place, so the eye never leaves the arrow it belongs to.
        volts = [(tag_r, VR_V, C_R), (tag_c, VC_V, C_C), (tag_s, VS_V, C_S)]
        self.play(*[Transform(tag, MathTex(rf"{v}\,\text{{V}}", color=c, font_size=30).move_to(tag))
                    for tag, v, c in volts])
        self.wait(1.5)

        # ---- Beat 5: check it against the waves ----------------------------------------------
        # SAY: "Let it turn once more. The yellow arrow's height traces the source wave, and at every
        #       instant it equals orange plus blue. Six plus eight is not fourteen here: the peaks
        #       never line up."
        # WHY: the surprising fact (6 + 8 = 10) is shown by the picture, not asserted.
        w_s_static = ax.plot(lambda x: VS_V * np.sin(W_MS * x), x_range=[0, t.get_value(), 0.05], color=C_S, stroke_width=4)
        self.play(Create(w_s_static), run_time=1.5)
        p_s, w_s, pr_s = phasor(centre, ang_s, VS_V, C_S), wave(VS_V, 0.0, C_S), projector(ang_s, VS_V, C_S)
        self.remove(p_s_static, w_s_static)
        self.add(p_s, w_s, pr_s)
        self.play(t.animate.increment_value(PERIOD_MS), run_time=6, rate_func=linear)
        self.remove(pr_s)
        for m in (p_r, p_c, p_s, w_r, w_c, w_s, tag_r, tag_c, tag_s):
            m.clear_updaters()                     # freeze: from here the triangle is a static drawing

        # ---- Beat 6: the same triangle in ohms, then in symbols ------------------------------
        # SAY: "Divide every side by the current and the voltage triangle becomes the impedance
        #       triangle: three hundred across, four hundred down, five hundred along. Down means
        #       minus j. The angle is fifty-three degrees: the source lags the current."
        # WHY: one focus at a time: the waves dim, the triangle is the only bright thing.
        self.play(VGroup(w_r, w_c, w_s, ax).animate.set_stroke(opacity=0.25), ax_tags.animate.set_opacity(0.25))
        ohms = [(tag_r, R_OHM, C_R), (tag_c, XC_OHM, C_C), (tag_s, Z_OHM, C_S)]
        arc = Arc(radius=0.5, start_angle=0, angle=PHI_RAD, arc_center=O, color=WHITE, stroke_width=3)
        arc_tag = MathTex(rf"{PHI_ABS_DEG}^\circ", font_size=24).move_to(O + 0.98 * np.array([np.cos(0.42 * PHI_RAD), np.sin(0.42 * PHI_RAD), 0]))
        self.play(*[Transform(tag, MathTex(rf"{v}\,\Omega", color=c, font_size=30).move_to(tag)) for tag, v, c in ohms])
        self.play(Create(arc), FadeIn(arc_tag))
        l3 = MathTex("Z", "=", f"{R_OHM}", "-", rf"j\,{XC_OHM}", r"\ \Omega,\quad", rf"|Z|={Z_OHM}\,\Omega", r",\quad",
                     rf"\varphi=-{PHI_ABS_DEG}^\circ", font_size=32)
        l3[2].set_color(C_R), l3[4].set_color(C_C), l3[6].set_color(C_S)
        fit(l3, 7.8).move_to([2.6, 1.55, 0])
        self.play(Write(l3), run_time=2)
        self.wait(2)

        # SAY: "Same triangle, any values: Z is R minus j over omega C. Its length is the square root
        #       of R squared plus one over omega C squared, and the tangent of the angle is minus one
        #       over omega R C."
        # WHY: the general formula arrives last, as a relabelling of a picture already understood.
        symbols = [(tag_r, "R", C_R), (tag_c, r"\frac{1}{\omega C}", C_C), (tag_s, "|Z|", C_S)]
        l3s = MathTex("Z", "=", "R", "-", r"j\,\tfrac{1}{\omega C}", r",\quad", r"|Z|=\sqrt{R^2+\tfrac{1}{\omega^2C^2}}", r",\quad",
                      r"\tan\varphi=-\tfrac{1}{\omega RC}", font_size=32)
        l3s[2].set_color(C_R), l3s[4].set_color(C_C), l3s[6].set_color(C_S)
        fit(l3s, 7.8).move_to(l3)
        self.play(*[Transform(tag, MathTex(s, color=c, font_size=30).move_to(tag)) for tag, s, c in symbols],
                  TransformMatchingTex(l3, l3s), run_time=1.5)
        self.play(Circumscribe(l3s, color=C_S))
        self.wait(3)
