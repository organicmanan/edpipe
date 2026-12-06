"""Gold-standard example: voltage-divider-biased common-emitter amplifier. Raw Manim 0.22.1.

Read this for: a multi-part circuit built from ~10-line helpers with named terminals, a DC solve
written beside the picture, and the hard step done slowly: the SAME drawing turns into its
small-signal model (capacitors -> wires, VCC -> ground, BJT -> r_pi + g_m*v_pi source) by
ReplacementTransform of matching parts, with g_m shown as the slope of the transistor's curve at Q.

Render:  manim -ql examples/circuit_ce_amp.py CommonEmitter
Every number comes from circuit_ce_amp_solution.py. Nothing numeric is typed here.

Conventions used in every beat below:
  # SAY:  the spoken line for the beat (a voice module replaces these comments later)
  # WHY:  the teaching principle the beat serves
Colour is a thread: IB_C base current / v_pi / r_pi, IC_C collector current, GM_C the slope g_m and
the dependent source, V_C node voltages, GND_C anything at (AC) ground, OUT_C the output.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manim import *

from circuit_ce_amp_solution import BETA, GM, IB, IC, I_R1, T, VBE, VT

IB_C, IC_C, GM_C, V_C, GND_C, OUT_C = TEAL_C, YELLOW, ORANGE, BLUE_B, GREEN, RED_C
SW = 3.5
P = lambda x, y: np.array([x, y, 0.0])          # a point on the board


# ---- per-video helpers: each part is a VGroup whose terminals are .a() and .b() -------------
def wire(*pts, color=WHITE):
    """Orthogonal wire through the given corner points."""
    return VMobject(color=color, stroke_width=SW).set_points_as_corners([np.array(p, dtype=float) for p in pts])


def resistor(a, b, color=WHITE, n=6, amp=0.13, body=0.9):
    """Zigzag resistor from a to b; the leads fill whatever the body leaves."""
    u = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-u[1], u[0], 0])
    s = (a + b) / 2 - u * body / 2
    zig = [s + u * body * (i + 0.5) / n + nrm * amp * (-1) ** i for i in range(n)]
    z = VMobject(color=color, stroke_width=SW).set_points_as_corners([a, s, *zig, s + u * body, b])
    g = VGroup(z)
    g.a, g.b = z.get_start, z.get_end
    return g


def capacitor(a, b, color=WHITE, gap=0.12, plate=0.5):
    """Capacitor from a to b: lead, plate, plate, lead."""
    u = (b - a) / np.linalg.norm(b - a)
    nrm = np.array([-u[1], u[0], 0])
    m = (a + b) / 2
    g = VGroup(Line(a, m - u * gap / 2), Line(m - u * gap / 2 + nrm * plate / 2, m - u * gap / 2 - nrm * plate / 2),
               Line(m + u * gap / 2 + nrm * plate / 2, m + u * gap / 2 - nrm * plate / 2), Line(m + u * gap / 2, b))
    g.set_stroke(color, SW)
    g.a, g.b = g[0].get_start, g[3].get_end
    return g


def ground(p, color=GND_C):
    """Ground symbol hanging below point p."""
    return VGroup(*[Line(p + DOWN * 0.1 * i + LEFT * (0.24 - 0.08 * i), p + DOWN * 0.1 * i + RIGHT * (0.24 - 0.08 * i),
                         color=color, stroke_width=SW) for i in range(3)])


def npn(b, c, e):
    """NPN transistor between three given points. Sub-parts are named so each can be morphed on its
    own: .base (lead + bar), .body (circle), .col (collector leg), .emi (emitter leg with arrow)."""
    bar_x = c[0] - 0.5
    lead = Line(b, P(bar_x, b[1]))
    bar = Line(P(bar_x, b[1] + 0.4), P(bar_x, b[1] - 0.4))
    col = wire(P(bar_x, b[1] + 0.2), P(c[0], b[1] + 0.55), c)
    emi_arrow = Line(P(bar_x, b[1] - 0.2), P(e[0], b[1] - 0.55)).add_tip(tip_length=0.16, tip_width=0.16)
    emi_lead = Line(P(e[0], b[1] - 0.55), e)
    body = Circle(radius=0.62).move_to(P(bar_x + 0.22, b[1]))
    g = VGroup(VGroup(lead, bar), body, col, VGroup(emi_arrow, emi_lead)).set_stroke(WHITE, SW)
    g.base, g.body, g.col, g.emi = g[0], g[1], g[2], g[3]
    return g


def flow_dots(path, speed, n=6, color=IC_C):
    """Dots streaming along `path`; speed() is in scene units per second."""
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


def tex(s, size=30, color=WHITE, max_width=7.0):
    """One line of maths, shrunk if needed so it never runs off the working column."""
    m = MathTex(s, font_size=size, color=color)
    return m.scale_to_fit_width(max_width) if m.width > max_width else m


def k(name):
    """A resistance from the solution as LaTeX in kilohms, e.g. 4.7 k-ohm."""
    return T[name] + r"\,\text{k}\Omega"


class CommonEmitter(Scene):
    def construct(self):
        # ---- beat 1: the question -----------------------------------------------------------
        # SAY: "For this common-emitter amplifier, beta is one hundred and V B E is point seven
        #       volts. Find the operating point, then the voltage gain."
        # WHY: the exam question is on screen within five seconds; no teaser.
        question = Text(f"CE amplifier, β = {T['beta']}, VBE = {T['VBE']} V. Find IB, IC, VCE and the gain.",
                        font_size=26).to_edge(UP, buff=0.25)
        self.play(FadeIn(question), run_time=0.8)

        # ---- beat 2: draw the actual circuit ------------------------------------------------
        # WHY: the real circuit, with named points so every wire attaches to a terminal.
        TOP, BOT = 2.5, -2.9
        B, C, E = P(-5.2, 0.1), P(-3.5, 1.0), P(-3.5, -0.8)
        VIN, OUT, TAP = P(-6.7, 0.1), P(-1.6, 1.0), P(-3.5, -1.1)
        q = npn(B, C, E)
        r1, r2 = resistor(P(-5.2, TOP), B), resistor(B, P(-5.2, BOT))
        rc, re = resistor(P(-3.5, TOP), C), resistor(TAP, P(-3.5, BOT))
        rl = resistor(OUT, P(-1.6, BOT))
        c1 = capacitor(P(-6.4, 0.1), P(-5.6, 0.1))
        c2 = capacitor(P(-3.0, 1.0), P(-2.2, 1.0))
        ce = capacitor(P(-2.6, -1.5), P(-2.6, -2.5))
        rail = wire(P(-5.6, TOP), P(-2.5, TOP))
        floor = wire(P(-5.6, BOT), P(-1.2, BOT), color=GND_C)
        gnd = ground(P(-4.35, BOT))
        w_in = VGroup(wire(VIN, c1.a()), wire(c1.b(), B))
        w_out = VGroup(wire(C, c2.a()), wire(c2.b(), OUT, P(-1.0, 1.0)))
        w_e = wire(E, TAP)
        w_ce = VGroup(wire(TAP, P(-2.6, -1.1), ce.a()), wire(ce.b(), P(-2.6, BOT)))
        d_in, d_out = Dot(VIN, radius=0.08), Dot(P(-1.0, 1.0), radius=0.08, color=OUT_C)
        L = lambda s, m, d, c=WHITE, buff=0.22: tex(s, 26, c).next_to(m, d, buff=buff)
        l_r1, l_r2 = L(k("R1"), r1, LEFT), L(k("R2"), r2, LEFT)
        l_rc, l_re = L(k("RC"), rc, LEFT), L(k("RE"), re, LEFT)
        l_rl = L(k("RL"), rl, RIGHT, buff=0.18)
        l_c1, l_c2, l_ce = L("C_1", c1, UP, buff=0.12), L("C_2", c2, UP, buff=0.12), L("C_E", ce, RIGHT, buff=0.12)
        l_vcc = tex(rf"V_{{CC}}={T['VCC']}\,\text{{V}}", 26).next_to(rail, UP, buff=0.12)
        l_vin = tex("v_{in}", 26).next_to(d_in, UP, buff=0.15)
        l_vout = tex("v_{out}", 26, OUT_C).next_to(d_out, UP, buff=0.15)
        dc_parts = VGroup(q, r1, r2, rc, re, rail, floor, gnd, w_e)
        ac_parts = VGroup(c1, c2, ce, rl, w_in, w_out, w_ce)                 # stroke-only: dim with set_stroke
        ac_labels = VGroup(l_c1, l_c2, l_ce, l_rl, l_vin, l_vout, d_in, d_out)   # filled: dim with set_fill
        dc_labels = VGroup(l_r1, l_r2, l_rc, l_re, l_vcc)
        self.play(Create(dc_parts), Create(ac_parts), run_time=2.5)
        self.play(FadeIn(dc_labels), FadeIn(ac_labels), run_time=0.7)
        self.wait(2.5)

        # ================= PART A: the DC operating point (routine, so it moves fast) ========
        # SAY: "First the operating point. At DC a capacitor is an open circuit, so the input,
        #       the load and the bypass capacitor drop out."
        # WHY: one focus at a time: what plays no part at DC is dimmed, not erased.
        X, top = 3.35, 2.75                                   # centre and top of the working column
        tag = Text("DC: capacitors are open", font_size=26).move_to(P(X, top))
        self.play(ac_parts.animate.set_stroke(opacity=0.2), ac_labels.animate.set_fill(opacity=0.2),
                  question.animate.set_fill(opacity=0.4), FadeIn(tag), run_time=0.8)

        # SAY: "The divider sets the base. Its Thevenin voltage is two point six three volts,
        #       behind eight point two five kilohms."
        # WHY: numbers first; the two resistors flash as their numbers are used.
        d1 = tex(rf"V_{{TH}} = {T['VCC']}\times\frac{{{T['R2']}}}{{{T['R1']}+{T['R2']}}} = {T['VTH']}\,\text{{V}}"
                 rf"\qquad R_{{TH}} = {T['R1']}\parallel{T['R2']} = {k('RTH')}", 28).move_to(P(X, 2.0))
        self.play(Indicate(VGroup(r1, r2), color=V_C, scale_factor=1.05), FadeIn(d1), run_time=1.2)
        self.wait(1.5)

        # SAY: "Walk the base loop: Thevenin voltage, minus point seven across the junction,
        #       then the emitter resistor, which carries beta plus one times the base current."
        # WHY: the loop being summed is traced on the picture while its equation appears.
        loop = wire(P(-5.2, BOT), B, P(-4.0, 0.1), P(-3.5, -0.45), E, P(-3.5, BOT))
        d2 = tex(rf"I_B = \frac{{V_{{TH}}-V_{{BE}}}}{{R_{{TH}}+(\beta+1)R_E}} = "
                 rf"\frac{{{T['VTH']}-{T['VBE']}}}{{{T['RTH']}\,\text{{k}}+{T['bRE']}\,\text{{k}}}} = {T['IB']}\,\mu\text{{A}}", 28)
        d2.move_to(P(X, 1.05)); d2[0][0:2].set_color(IB_C); d2[0][-6:].set_color(IB_C)
        self.play(ShowPassingFlash(loop.copy().set_stroke(IB_C, 7), time_width=0.5), FadeIn(d2), run_time=2)
        self.wait(1.5)

        # SAY: "Collector current is beta times that: one point seven seven milliamps."
        # WHY: a trivial step gets one fast line.
        d3 = tex(rf"I_C = \beta I_B = {T['beta']}\times{T['IB']}\,\mu\text{{A}} = {T['IC']}\,\text{{mA}}", 28).move_to(P(X, 0.2))
        d3[0][0:2].set_color(IC_C); d3[0][-6:].set_color(IC_C)
        self.play(FadeIn(d3), run_time=0.7)

        # SAY: "Here are those currents, to scale. The collector stream is fast. The divider is
        #       slower. The base current is a hundred times smaller: its dots hardly move."
        # WHY: motion carries the numbers: every dot speed is K times a solved current.
        K = 1.6 / float(IC)                                    # scene units per second per amp
        dots_c = flow_dots(wire(P(-3.5, TOP), P(-3.5, BOT)), lambda: K * float(IC), n=7, color=IC_C)
        dots_d = flow_dots(wire(P(-5.2, TOP), P(-5.2, BOT)), lambda: K * float(I_R1), n=7, color=V_C)
        dots_b = flow_dots(wire(B, P(-4.0, 0.1)), lambda: K * float(IB), n=3, color=IB_C)
        self.play(FadeIn(dots_c), FadeIn(dots_d), FadeIn(dots_b), run_time=0.5)
        self.wait(3)

        # SAY: "Those currents set the node voltages. Emitter: one point seven nine volts.
        #       Collector: fifteen minus the drop in R C, six point six nine. So V C E is four
        #       point nine volts: comfortably in the active region."
        # WHY: each voltage is written on its node at the moment it is found.
        d4 = VGroup(tex(rf"V_E = {T['IE']}\,\text{{mA}}\times{k('RE')} = {T['VE']}\,\text{{V}}", 28),
                    tex(rf"V_C = {T['VCC']}-{T['IC']}\,\text{{mA}}\times{k('RC')} = {T['VC']}\,\text{{V}}", 28))
        d4.arrange(DOWN, buff=0.25).move_to(P(X, -0.75))
        n_e = tex(T["VE"] + r"\,\text{V}", 26, V_C).next_to(E, RIGHT, buff=0.15).shift(DOWN * 0.05)
        n_c = tex(T["VC"] + r"\,\text{V}", 26, V_C).next_to(C, UL, buff=0.1)
        self.play(FadeIn(d4), run_time=0.7)
        self.play(FadeIn(n_e), FadeIn(n_c), run_time=0.6)
        d5 = tex(rf"V_{{CE}} = {T['VC']}-{T['VE']} = {T['VCE']}\,\text{{V}}", 30).move_to(P(X, -1.85))
        self.play(FadeIn(d5), run_time=0.7)
        qbox = tex(rf"Q:\quad I_B={T['IB']}\,\mu\text{{A}}\quad I_C={T['IC']}\,\text{{mA}}\quad V_{{CE}}={T['VCE']}\,\text{{V}}", 30, max_width=6.6)
        qbox.move_to(P(X, -2.75))
        qrect = SurroundingRectangle(qbox, color=IC_C, buff=0.15, stroke_width=2)
        self.play(FadeIn(qbox), Create(qrect), run_time=0.9)
        self.wait(3)

        # ================= PART B: the small-signal model (the hard idea: small steps) =======
        # SAY: "Now the gain. A small signal rides on top of that operating point, and we only
        #       care about the changes. Keep the answer; clear the DC working."
        # WHY: the board keeps the result (it slides to the top); only finished scratch work leaves.
        for d in (dots_c, dots_d, dots_b):
            d.clear_updaters()
        self.play(FadeOut(VGroup(tag, d1, d2, d3, d4, d5, n_e, n_c, dots_c, dots_d, dots_b)),
                  VGroup(qbox, qrect).animate.move_to(P(X, top)), run_time=1)

        # SAY: "For changes, three things happen to the picture. One: the capacitors are big, so
        #       they pass the signal like plain wire."
        # WHY: the SAME drawing morphs; nothing is redrawn from scratch.
        tag_ac = Text("AC: capacitors are wires", font_size=26).move_to(P(X, 1.9))
        self.play(ac_parts.animate.set_stroke(opacity=1), ac_labels.animate.set_fill(opacity=1), FadeIn(tag_ac), run_time=0.6)
        self.play(Transform(c1, wire(c1.a(), c1.b())), Transform(c2, wire(c2.a(), c2.b())),
                  Transform(ce, wire(ce.a(), ce.b())), FadeOut(l_c1), FadeOut(l_c2), FadeOut(l_ce), run_time=1.5)
        self.wait(1)

        # SAY: "Two: the supply never changes, so for changes it is zero volts. The top rail
        #       becomes ground."
        # WHY: colour carries the meaning: the rail takes the ground colour.
        tag2 = Text("VCC is fixed: AC ground", font_size=26).next_to(tag_ac, DOWN, buff=0.25)
        gnd_top = ground(P(-2.5, TOP))
        self.play(rail.animate.set_color(GND_C), FadeIn(gnd_top), FadeIn(tag2),
                  Transform(l_vcc, tex(r"0\,\text{V (AC)}", 26, GND_C).move_to(l_vcc)), run_time=1.2)
        self.wait(1)

        # SAY: "Three: the bypass capacitor is now a wire around R E, so the emitter is at ground too."
        # WHY: the shorted resistor is dimmed, and the emitter's new path to ground lights up.
        e_path = wire(E, TAP, P(-2.6, -1.1), P(-2.6, BOT), color=GND_C)
        tag3 = Text("RE is shorted out", font_size=26).next_to(tag2, DOWN, buff=0.25)
        self.play(re.animate.set_stroke(opacity=0.2), l_re.animate.set_fill(opacity=0.2), Create(e_path), FadeIn(tag3), run_time=1.2)
        self.remove(w_e, w_ce, ce); self.add(e_path)
        self.wait(1.5)

        # SAY: "That leaves the transistor. What does it do with a small change in base voltage?
        #       Here is its curve: collector current against base-emitter voltage. Q sits at
        #       point seven volts, one point seven seven milliamps."
        # WHY: before any symbol, the model is grounded in the device's own curve at the solved Q.
        rest = VGroup(r1, r2, rc, rl, w_in, w_out, c1, c2)
        rest_l = VGroup(l_r1, l_r2, l_rc, l_rl, l_vin, l_vout, d_in, d_out)
        self.play(FadeOut(VGroup(tag_ac, tag2, tag3)), rest.animate.set_stroke(opacity=0.3), rest_l.animate.set_fill(opacity=0.3), run_time=0.7)
        v0, i0 = float(VBE), float(IC) * 1e3                   # Q on the curve (V, mA)
        f = lambda v: i0 * np.exp((v - v0) / float(VT))        # the exponential through Q
        ax = Axes(x_range=[v0 - 0.07, v0 + 0.04, 0.01], y_range=[0, 3.2 * i0, i0], x_length=3.4, y_length=2.7, tips=False,
                  axis_config={"include_ticks": False, "stroke_width": 2}).move_to(P(1.35, 0.55))
        ax_l = VGroup(tex("v_{BE}", 26).next_to(ax.x_axis.get_end(), DOWN, buff=0.15),
                      tex("i_C", 26, IC_C).next_to(ax.y_axis.get_end(), LEFT, buff=0.12))
        curve = ax.plot(f, x_range=[v0 - 0.07, v0 + 0.028, 0.002], color=IC_C, stroke_width=4)
        dv = ValueTracker(0.0)                                 # the small signal: a change in v_BE (volts)
        pt = always_redraw(lambda: Dot(ax.c2p(v0 + dv.get_value(), f(v0 + dv.get_value())), color=WHITE, radius=0.08))
        dr_v = always_redraw(lambda: DashedLine(pt.get_center(), ax.c2p(v0 + dv.get_value(), 0), stroke_width=2, color=IB_C))
        dr_i = always_redraw(lambda: DashedLine(pt.get_center(), ax.c2p(v0 - 0.07, f(v0 + dv.get_value())), stroke_width=2, color=IC_C))
        l_v0 = tex(T["VBE"] + r"\,\text{V}", 24, IB_C).next_to(ax.c2p(v0, 0), DOWN, buff=0.12)
        l_i0 = tex(T["IC"] + r"\,\text{mA}", 24, IC_C).next_to(ax.c2p(v0 - 0.07, i0), LEFT, buff=0.1)
        self.play(Create(ax), FadeIn(ax_l), Indicate(q, color=IC_C, scale_factor=1.1), run_time=1)
        self.play(Create(curve), run_time=1.2)
        self.play(FadeIn(pt), Create(dr_v), Create(dr_i), FadeIn(l_v0), FadeIn(l_i0), run_time=0.8)
        self.wait(1)

        # SAY: "Wiggle the base voltage by a few millivolts. The collector current wiggles with
        #       it, in step, and much more strongly."
        # WHY: change is the idea, so this is animated: one tracker moves the point and both read-offs.
        for target, rt in ((0.006, 0.9), (-0.006, 1.6), (0.006, 1.6), (0.0, 0.9)):
            self.play(dv.animate.set_value(target), run_time=rt, rate_func=smooth)

        # SAY: "Over a wiggle that small, the curve is just its tangent line. The slope of that
        #       line is called g m. For an exponential, the slope is the current divided by the
        #       thermal voltage: seventy point seven milliamps per volt."
        # WHY: g_m is defined as a visible slope first, then given its number, then its formula.
        tangent = Line(ax.c2p(v0 - 0.022, i0 - float(GM) * 0.022), ax.c2p(v0 + 0.022, i0 + float(GM) * 0.022), color=GM_C, stroke_width=4)
        l_slope = tex(r"\text{slope } g_m", 26, GM_C).next_to(tangent.get_end(), DOWN, buff=0.12)
        self.play(Create(tangent), FadeIn(l_slope), run_time=1)
        m1 = tex(rf"g_m = \frac{{I_C}}{{V_T}} = \frac{{{T['IC']}\,\text{{mA}}}}{{{T['VT']}\,\text{{mV}}}} = {T['GM']}\,\text{{mS}}", 28)
        m1.move_to(P(5.2, 1.35)).to_edge(RIGHT, buff=0.25); m1[0][0:2].set_color(GM_C); m1[0][-6:].set_color(GM_C)
        self.play(FadeIn(m1), run_time=0.8)
        self.wait(2)

        # SAY: "So for small signals the collector is a current source: it pulls g m times the
        #       base-emitter signal, whatever the collector voltage is. Watch the transistor's
        #       output side become exactly that."
        # WHY: the transistor's own parts morph into the model's parts, so the student sees
        #      which piece of the device each piece of the model stands for.
        top_d, bot_d = P(-3.5, 0.5), P(-3.5, -0.3)
        diamond = Polygon(top_d, P(-3.1, 0.1), bot_d, P(-3.9, 0.1), color=GM_C, stroke_width=SW)
        arrow = Line(P(-3.5, 0.32), P(-3.5, -0.12), color=GM_C, stroke_width=SW).add_tip(tip_length=0.14, tip_width=0.14)
        self.play(ReplacementTransform(q.body, diamond), ReplacementTransform(q.col, wire(C, top_d)),
                  ReplacementTransform(q.emi[0], arrow), ReplacementTransform(q.emi[1], wire(bot_d, E)), run_time=2)
        l_src = tex(r"g_m v_\pi", 28, GM_C).next_to(diamond, RIGHT, buff=0.12)
        self.play(FadeIn(l_src), run_time=0.5)
        self.wait(1.5)

        # SAY: "And the input side? The base current is the collector current over beta, so the
        #       base draws a current proportional to its own voltage. That is just a resistor,
        #       r pi: beta over g m, one point four one kilohms. The signal across it is v pi."
        # WHY: the second half of the model gets its own step; the base lead itself becomes r_pi.
        rp = resistor(P(-4.6, 0.1), P(-4.6, -0.8), color=IB_C, n=4, amp=0.11, body=0.5)
        rp_grp = VGroup(wire(B, P(-4.6, 0.1)), rp, wire(P(-4.6, -0.8), E))
        self.play(ReplacementTransform(q.base, rp_grp), run_time=1.6)
        l_rp = tex(r"r_\pi", 26, IB_C).next_to(rp, RIGHT, buff=0.1)
        l_vp = VGroup(tex("+", 24, IB_C), tex(r"v_\pi", 24, IB_C), tex("-", 24, IB_C)).arrange(DOWN, buff=0.08).move_to(P(-4.92, -0.37))
        m2 = tex(rf"r_\pi = \frac{{\beta}}{{g_m}} = \frac{{{T['beta']}}}{{{T['GM']}\,\text{{mS}}}} = {k('RPI')}", 28)
        m2.move_to(P(5.2, 0.1)).to_edge(RIGHT, buff=0.25); m2[0][0:2].set_color(IB_C)
        self.play(FadeIn(l_rp), FadeIn(l_vp), FadeIn(m2), run_time=0.8)
        assert abs(float(BETA / GM) - float(T["RPI"]) * 1000) < 5      # the line shown is the solved r_pi
        self.wait(2.5)

        # ---- the gain, read off the morphed picture -----------------------------------------
        # SAY: "Now read the gain off the picture. The emitter is at ground, so v pi is simply v in."
        # WHY: back to the whole circuit; each line of working points at the part it uses.
        self.play(rest.animate.set_stroke(opacity=1), rest_l.animate.set_fill(opacity=1), run_time=0.6)
        g1 = tex(r"v_\pi = v_{in}", 30).move_to(P(1.2, -1.45)); g1[0][0:2].set_color(IB_C)
        self.play(Indicate(rp, color=IB_C, scale_factor=1.15), FadeIn(g1), run_time=1)

        # SAY: "The source's current has two ways to ground: up through R C to the grounded rail,
        #       and across through R L. Two resistors side by side: three point two kilohms."
        # WHY: the parallel pair is shown as two highlighted paths from one node to the same ground.
        g2 = tex(rf"R_C\parallel R_L = {T['RC']}\parallel{T['RL']} = {k('RLOAD')}", 30).move_to(P(4.6, -1.45))
        self.play(rc.animate.set_color(OUT_C), rl.animate.set_color(OUT_C), l_rc.animate.set_color(OUT_C),
                  l_rl.animate.set_color(OUT_C), FadeIn(g2), run_time=1)
        g2[0][0:5].set_color(OUT_C)
        self.wait(1.5)

        # SAY: "The source pulls current down out of the output node, so when v in rises, v out
        #       falls. V out is minus g m v in times three point two kilohms: a gain of minus
        #       two hundred and twenty-six."
        # WHY: numbers first, with the minus sign explained by the arrow's direction on the picture.
        g3 = tex(rf"v_{{out}} = -\,({T['GM']}\,\text{{mS}}\cdot v_{{in}})({k('RLOAD')}) = {T['AV']}\,v_{{in}}", 30).move_to(P(X, -2.2))
        g3[0][0:4].set_color(OUT_C)
        self.play(Indicate(arrow, color=GM_C, scale_factor=1.5), FadeIn(g3), run_time=1.2)
        self.wait(2)

        # SAY: "In symbols: the gain of a common-emitter stage is minus g m times the total
        #       resistance at the collector."
        # WHY: symbols last, boxed as the takeaway, with every colour matching the picture.
        g4 = tex(rf"A_v = \frac{{v_{{out}}}}{{v_{{in}}}} = -\,g_m\,(R_C\parallel R_L) = {T['AV']}", 34).move_to(P(X, -3.2))
        box = SurroundingRectangle(g4, color=OUT_C, buff=0.14, stroke_width=2)
        self.play(FadeIn(g4), run_time=0.8)
        self.play(Create(box), run_time=0.5)
        self.wait(3.5)
