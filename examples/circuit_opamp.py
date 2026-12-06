"""Gold-standard example: the inverting op-amp amplifier. Raw Manim 0.22.1.

Read this for: an op-amp drawn from a Polygon with named pins, the virtual short shown as a picture
(not a sentence), KCL shown as one stream of dots that has nowhere else to go, node colour that
follows node voltage, and a waveform pair plotted from the solution file while the circuit reacts.

Render:  manim -ql examples/circuit_opamp.py InvertingAmp
Every number comes from circuit_opamp_solution.py. Nothing numeric is typed here.

Conventions used in every beat below:
  # SAY:  the spoken line for the beat (a voice module replaces these comments later)
  # WHY:  the teaching principle the beat serves
Colour is a thread: a node's colour is its voltage (vcolor): red positive, blue negative, ZERO_C
for 0 V. Current is always I_C. The same colours are used in every equation and on the waveforms.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manim import *

from circuit_opamp_solution import GAIN, I_IN, PERIOD_MS, RIN, T, VIN, VOUT, VOUT_PEAK, vin_t, vout_t

ZERO_C, I_C = GREEN, YELLOW
SW = 3.5


def vcolor(v):
    """Node colour from node voltage: red above 0 V, blue below, stronger further from zero."""
    if abs(v) < 1e-9:
        return ZERO_C
    strength = 0.45 + 0.55 * min(1.0, abs(float(v)) / float(VOUT_PEAK))
    return interpolate_color(WHITE, ManimColor("#ff4040") if v > 0 else ManimColor("#3d9bff"), strength)


VIN_C, VOUT_C = vcolor(VIN), vcolor(VOUT)


# ---- per-video helpers: VGroups with named terminal accessors -------------------------------
def wire(*pts, color=WHITE):
    """Orthogonal wire through the given corner points."""
    return VMobject(color=color, stroke_width=SW).set_points_as_corners([np.array(p, dtype=float) for p in pts])


def resistor(a, b, color=WHITE, n=6, amp=0.14, body=0.9):
    """Zigzag resistor from a to b. Terminals: .a() and .b()."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    u = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-u[1], u[0], 0])
    s = (a + b) / 2 - u * body / 2
    zig = [s + u * body * (i + 0.5) / n + nrm * amp * (-1) ** i for i in range(n)]
    z = VMobject(color=color, stroke_width=SW).set_points_as_corners([a, s, *zig, s + u * body, b])
    g = VGroup(z)
    g.a, g.b = z.get_start, z.get_end
    return g


def opamp(tip, h=1.8, w=1.6, color=WHITE):
    """Op-amp triangle with its output at `tip`. Pins: .inv() (minus, upper), .non() (plus, lower), .out()."""
    tip = np.array(tip, dtype=float)
    left = tip[0] - w
    tri = Polygon([left, tip[1] + h / 2, 0], [left, tip[1] - h / 2, 0], tip, color=color, stroke_width=SW)
    minus = MathTex("-", font_size=34).move_to([left + 0.25, tip[1] + h / 4, 0])
    plus = MathTex("+", font_size=34).move_to([left + 0.25, tip[1] - h / 4, 0])
    g = VGroup(tri, minus, plus)
    g.inv = lambda: np.array([tri.get_left()[0], minus.get_y(), 0])
    g.non = lambda: np.array([tri.get_left()[0], plus.get_y(), 0])
    g.out = lambda: tri.get_right()
    return g


def ground(p, color=ZERO_C):
    """Ground symbol hanging below point p."""
    p = np.array(p, dtype=float)
    return VGroup(*[Line(p + DOWN * 0.1 * i + LEFT * (0.24 - 0.08 * i), p + DOWN * 0.1 * i + RIGHT * (0.24 - 0.08 * i),
                         color=color, stroke_width=SW) for i in range(3)])


def flow_dots(path, speed, n=9, color=I_C):
    """Dots streaming along `path`; speed() is in scene units per second and may be negative."""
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


class InvertingAmp(Scene):
    def construct(self):
        # ---- beat 1: the question -----------------------------------------------------------
        # SAY: "In this inverting amplifier the input resistor is ten kilohms and the feedback
        #       resistor is forty-seven kilohms. The op-amp is ideal. Find V out when V in is half a volt."
        # WHY: the exam question is on screen within five seconds; no teaser.
        question = Text(f"Ideal op-amp, Rin = {T['RIN']} kΩ, Rf = {T['RF']} kΩ. Find Vout when Vin = {T['VIN']} V.",
                        font_size=28).to_edge(UP, buff=0.25)
        self.play(FadeIn(question), run_time=0.8)

        # ---- beat 2: draw the actual circuit ------------------------------------------------
        # WHY: draw the real circuit; labels arrive with the part they name.
        yN, yF = 1.25, 2.35                                    # height of the inverting node / the feedback path
        op = opamp([-1.0, 0.8, 0])
        IN, N, OUT = np.array([-6.2, yN, 0]), np.array([-3.5, yN, 0]), np.array([0.3, 0.8, 0])
        rin = resistor(IN + RIGHT * 0.4, N + LEFT * 0.4)
        rf = resistor([-3.0, yF, 0], [-1.3, yF, 0])
        w_in = VGroup(wire(IN, rin.a()), wire(rin.b(), N, op.inv()))
        w_fb = VGroup(wire(N, [N[0], yF, 0], rf.a()), wire(rf.b(), [-0.4, yF, 0], [-0.4, 0.8, 0]))
        w_out = wire(op.out(), OUT)
        w_gnd = wire(op.non(), [N[0], op.non()[1], 0], [N[0], -0.2, 0])
        gnd = ground([N[0], -0.2, 0])
        d_in, d_n, d_out = Dot(IN, color=VIN_C, radius=0.09), Dot(N, radius=0.08), Dot(OUT, color=VOUT_C, radius=0.09)
        d_out.set_color(WHITE)                                # Vout is unknown until we solve for it
        l_rin = MathTex(rf"{T['RIN']}\,\text{{k}}\Omega", font_size=30).next_to(rin, DOWN, buff=0.15)
        l_rf = MathTex(rf"{T['RF']}\,\text{{k}}\Omega", font_size=30).next_to(rf, UP, buff=0.12)
        l_vin = MathTex(rf"{T['VIN']}\,\text{{V}}", font_size=32, color=VIN_C).next_to(d_in, UP, buff=0.15)
        l_vout = MathTex(r"V_{out}=\,?", font_size=32).next_to(d_out, UP, buff=0.2).shift(RIGHT * 0.25)
        parts = VGroup(op[0], rin, rf, w_in, w_fb, w_out, w_gnd, gnd)       # stroke-only: dim with set_stroke
        labels = VGroup(l_rin, l_rf, l_vin, l_vout, d_in, d_n, d_out, op[1], op[2])   # filled: dim with set_fill
        self.play(Create(op), Create(rin), Create(rf), Create(w_in), Create(w_fb), Create(w_out),
                  Create(w_gnd), Create(gnd), run_time=2)
        self.play(FadeIn(d_in), FadeIn(d_n), FadeIn(d_out), FadeIn(l_rin), FadeIn(l_rf), FadeIn(l_vin), FadeIn(l_vout), run_time=0.7)
        self.wait(3)

        # ---- beat 3: the hard idea, in small steps: the virtual short ----------------------
        # SAY: "Start at the two input pins. The plus pin is wired straight to ground: zero volts."
        # WHY: one focus at a time. Everything except the two input pins is dimmed.
        focus_keep = VGroup(op[0], w_gnd, gnd)
        self.play(VGroup(rin, rf, w_in, w_fb, w_out).animate.set_stroke(opacity=0.25),
                  VGroup(l_rin, l_rf, l_vin, l_vout, d_in, d_out).animate.set_fill(opacity=0.25),
                  question.animate.set_fill(opacity=0.35), run_time=0.7)
        self.play(w_gnd.animate.set_color(ZERO_C), op[2].animate.set_color(ZERO_C), run_time=0.7)
        l_plus = MathTex(r"0\,\text{V}", font_size=30, color=ZERO_C).next_to(w_gnd.get_anchors()[2], LEFT, buff=0.2)
        self.play(FadeIn(l_plus), run_time=0.5)
        self.wait(1.2)

        # SAY: "The output is fed back to the minus pin. With that feedback, an ideal op-amp moves
        #       its output until the two pins sit at the same voltage."
        # WHY: the cause (feedback) is shown as motion along the feedback path before the result.
        self.play(VGroup(rf, w_fb).animate.set_stroke(opacity=1), run_time=0.4)
        fb_path = wire([-0.4, 0.8, 0], [-0.4, yF, 0], [N[0], yF, 0], N, op.inv())
        self.play(ShowPassingFlash(fb_path.copy().set_stroke(I_C, 7), time_width=0.4), run_time=1.6)
        short = DashedLine(op.inv() + RIGHT * 0.55, op.non() + RIGHT * 0.55, color=ZERO_C, stroke_width=4, dash_length=0.08)
        l_short = Text("same voltage", font_size=24, color=ZERO_C).next_to(op[0], DOWN, buff=0.2).shift(RIGHT * 0.6)
        self.play(Create(short), FadeIn(l_short), run_time=0.9)
        self.wait(1)

        # SAY: "So the minus pin is at zero volts too, although nothing connects it to ground.
        #       That is the virtual short."
        # WHY: the node takes the ground's colour: colour carries the meaning "this is 0 V".
        n_wire = wire(N, op.inv()).set_color(ZERO_C)
        l_n = MathTex(r"0\,\text{V}", font_size=30, color=ZERO_C).next_to(d_n, DOWN, buff=0.18)
        self.play(d_n.animate.set_color(ZERO_C), op[1].animate.set_color(ZERO_C), FadeIn(n_wire), FadeIn(l_n), run_time=0.9)
        e1 = MathTex(r"V_- = V_+ = 0", font_size=36, color=ZERO_C)
        tag1 = Text("virtual short", font_size=24, color=ZERO_C)
        col_x, top_y = 3.9, 2.55                               # the working column on the right
        e1.move_to([col_x, top_y, 0]); tag1.next_to(e1, RIGHT, buff=0.3)
        VGroup(e1, tag1).move_to([col_x, top_y, 0])
        self.play(FadeIn(e1), FadeIn(tag1), run_time=0.7)
        self.wait(1.5)

        # SAY: "Second ideal rule: no current flows into the op-amp's inputs."
        # WHY: the second rule gets its own mark on the pin it is about, at the moment it matters.
        cross = Cross(scale_factor=0.13, stroke_color=RED, stroke_width=5).move_to(op.inv() + LEFT * 0.3)
        l_cross = MathTex(r"0\,\text{A}", font_size=28, color=RED).next_to(cross, UP, buff=0.12)
        self.play(Create(cross), FadeIn(l_cross), run_time=0.7)
        self.wait(1)
        self.play(FadeOut(short), FadeOut(l_short),
                  VGroup(rin, w_in, w_out).animate.set_stroke(opacity=1),
                  VGroup(l_rin, l_rf, l_vin, l_vout, d_in, d_out).animate.set_fill(opacity=1), run_time=0.7)

        # ---- beat 4: KCL at the inverting node, numbers first ------------------------------
        # SAY: "Now the resistor on the left has half a volt on one side and zero on the other.
        #       Ohm's law: fifty microamps."
        # WHY: numbers first; each value keeps its colour from the circuit.
        e2 = MathTex(r"I", r"=", r"\frac{" + T["VIN"] + r"\,\text{V}", r"-", r"0}{" + T["RIN"] + r"\,\text{k}\Omega}",
                     r"=", T["I"] + r"\,\mu\text{A}", font_size=34)
        e2[0].set_color(I_C); e2[6].set_color(I_C); e2[2][0:4].set_color(VIN_C)
        e2.next_to(VGroup(e1, tag1), DOWN, buff=0.35).set_x(col_x)
        self.play(Indicate(rin, color=I_C, scale_factor=1.1), FadeIn(e2), run_time=1.2)

        # SAY: "At the minus node that current cannot enter the op-amp. Its only way out is
        #       through the feedback resistor. The same fifty microamps flows through both."
        # WHY: KCL as a picture: one stream of dots, one speed (set by the solved current), one path.
        K = 1.2 / float(I_IN)                                   # scene units per second per amp
        i_now = ValueTracker(float(I_IN))                       # the current the dots show (changes in beat 6)
        path = wire(IN, N, [N[0], yF, 0], [-0.4, yF, 0], [-0.4, 0.8, 0])
        dots = flow_dots(path, lambda: K * i_now.get_value())
        self.play(FadeIn(dots), run_time=0.5)
        e3 = MathTex(r"I_{R_f}", r"=", r"I", font_size=34).next_to(e2, DOWN, buff=0.3).set_x(col_x)
        e3[0].set_color(I_C); e3[2].set_color(I_C)
        tag3 = Text("KCL at the − pin", font_size=24).next_to(e3, RIGHT, buff=0.3)
        VGroup(e3, tag3).set_x(col_x)
        self.play(FadeIn(e3), FadeIn(tag3), run_time=0.7)
        self.wait(2.5)

        # SAY: "That current drops fifty microamps times forty-seven kilohms across R f, starting
        #       from zero volts and going down. V out is minus two point three five volts."
        # WHY: the output node takes its solved colour at the moment its value is found.
        e4 = MathTex(r"V_{out}", r"=", r"0", r"-", T["I"] + r"\,\mu\text{A}", r"\times", T["RF"] + r"\,\text{k}\Omega",
                     r"=", T["VOUT"] + r"\,\text{V}", font_size=34).next_to(e3, DOWN, buff=0.35).set_x(col_x)
        e4[0].set_color(VOUT_C); e4[2].set_color(ZERO_C); e4[4].set_color(I_C); e4[8].set_color(VOUT_C)
        new_vout = MathTex(T["VOUT"] + r"\,\text{V}", font_size=32, color=VOUT_C).next_to(d_out, UP, buff=0.2).shift(RIGHT * 0.25)
        self.play(Indicate(rf, color=I_C, scale_factor=1.1), FadeIn(e4), run_time=1.2)
        self.play(Transform(l_vout, new_vout), d_out.animate.set_color(VOUT_C), w_out.animate.set_color(VOUT_C), run_time=0.8)
        self.wait(2)

        # ---- beat 5: the same picture with symbols -----------------------------------------
        # SAY: "Do it again with symbols. The current is V in over R in. V out is minus that
        #       current times R f. So the gain is minus R f over R in: here, minus four point seven."
        # WHY: symbols only after the numbers; the general result is boxed, the working stays above.
        e5 = MathTex(r"V_{out}", r"=", r"-\frac{R_f}{R_{in}}", r"V_{in}", r"=", T["GAIN"], r"V_{in}", font_size=36)
        e5[0].set_color(VOUT_C); e5[3].set_color(VIN_C); e5[6].set_color(VIN_C)
        e5.next_to(e4, DOWN, buff=0.45).set_x(col_x)
        box = SurroundingRectangle(e5, color=WHITE, buff=0.15, stroke_width=2)
        self.play(FadeIn(e5), run_time=0.9)
        self.play(Create(box), run_time=0.5)
        self.wait(2.5)

        # ---- beat 6: a sine goes in; the solution's functions draw both waveforms ----------
        # SAY: "Now feed in a half-volt sine wave. The output is the same wave, four point seven
        #       times bigger and upside down. Watch the circuit: when the input is positive the
        #       output is negative, the current reverses with it, and the minus pin never leaves zero."
        # WHY: motion only where change is the idea: node colours follow the node voltages and the
        #      dots follow the current, all driven by the same time value as the two curves.
        ax = Axes(x_range=[0, 2 * PERIOD_MS, 0.5], y_range=[-3, 3, 1], x_length=6.2, y_length=2.7, tips=False,
                  axis_config={"include_numbers": True, "font_size": 24, "stroke_width": 2}).move_to([-3.0, -2.2, 0])
        ax_l = VGroup(MathTex(r"t\;(\text{ms})", font_size=26).next_to(ax.x_axis.get_end(), UR, buff=0.1),
                      MathTex(r"\text{V}", font_size=26).next_to(ax.y_axis, UP, buff=0.08))
        t = ValueTracker(0.0)
        c_in = always_redraw(lambda: ax.plot(vin_t, x_range=[0, max(t.get_value(), 1e-3), 0.01], color=VIN_C, stroke_width=4))
        c_out = always_redraw(lambda: ax.plot(vout_t, x_range=[0, max(t.get_value(), 1e-3), 0.01], color=VOUT_C, stroke_width=4))
        sym_vin = MathTex(r"v_{in}", font_size=32, color=VIN_C).move_to(l_vin)
        sym_vout = MathTex(r"v_{out}", font_size=32, color=VOUT_C).move_to(l_vout)
        self.play(Create(ax), FadeIn(ax_l), Transform(l_vin, sym_vin), Transform(l_vout, sym_vout),
                  i_now.animate.set_value(0), run_time=1.2)
        d_in.add_updater(lambda m: m.set_color(vcolor(vin_t(t.get_value()))))
        d_out.add_updater(lambda m: m.set_color(vcolor(vout_t(t.get_value()))))
        w_out.add_updater(lambda m: m.set_color(vcolor(vout_t(t.get_value()))))
        i_now.add_updater(lambda m: m.set_value(vin_t(t.get_value()) / float(RIN)))
        self.add(c_in, c_out, i_now)
        self.play(t.animate.set_value(2 * PERIOD_MS), run_time=9, rate_func=linear)
        for m in (d_in, d_out, w_out, i_now):
            m.clear_updaters()
        k_in = MathTex(r"v_{in}", font_size=28, color=VIN_C).next_to(ax.c2p(1.25, vin_t(1.25)), UR, buff=0.08)
        k_out = MathTex(r"v_{out}", font_size=28, color=VOUT_C).next_to(ax.c2p(1.25, vout_t(1.25)), DOWN, buff=0.1)
        peak = MathTex(rf"\text{{peak }}{T['PEAK']}\,\text{{V}}", font_size=28, color=VOUT_C).next_to(ax.c2p(0.75, vout_t(0.75)), UP, buff=0.1)
        self.play(FadeIn(k_in), FadeIn(k_out), FadeIn(peak), run_time=0.6)
        assert abs(vout_t(0.75) - float(VOUT_PEAK)) < 1e-9 and GAIN < 0      # the label sits on a real output peak
        self.wait(3)
