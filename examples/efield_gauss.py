"""Gold-standard example: field lines of two point charges -> counting lines -> Gauss's law. Raw Manim 0.22.1.

Render:  cd examples && python -m manim -ql efield_gauss.py EFieldGauss
Shape:   question + the two charges -> the real field lines (integrated, not sketched) ->
         a closed surface, count lines out and in -> repeat for three more surfaces (faster each time)
         -> the table shows net lines = 8 x enclosed charge -> flux = q/eps0, with numbers.
Every number comes from efield_gauss_solution.py: the field-line points, each crossing point, each
count and each flux. The RK4 field-line integrator lives there too (`field_line`, ~20 lines) because
the counts are computed from the very lines that are drawn; copy-adapt it for any charge layout.

  # SAY: narration for the beat that follows      # WHY: the teaching principle the beat serves
"""
from manim import *
import numpy as np
from efield_gauss_solution import (
    Q_NC, POS, LINES, LINES_PER_NC, DS, N_LINES, N_END_NEG, N_ESCAPE, SURFACES, CROSS, COUNTS, NET, FLUX,
)

# Colour is a thread: red = positive = lines going OUT; blue = negative = lines coming IN.
C_POS, C_NEG, C_LINE, C_SURF = "#ff595e", "#4895ef", "#e9d8a6", "#80ed99"
S, SHIFT = 0.75, np.array([-2.6, -0.45, 0.0])          # scene units per cm, and where the picture sits
COLS = dict(name=2.85, out=3.95, inn=4.7, net=5.45, q=6.45)   # x of each table column on the board


def M(p):
    """Physics point (cm) -> scene point."""
    return np.array([S * p[0], S * p[1], 0.0]) + SHIFT


def line_mob(pts):
    """One field line from its integrated points, with an arrowhead 1.9 cm along it."""
    curve = VMobject(color=C_LINE, stroke_width=2.5).set_points_as_corners([M(p) for p in pts[::2]])
    k = min(int(1.9 / DS), len(pts) - 2)
    d = pts[k + 1] - pts[k]
    head = Triangle(color=C_LINE, fill_opacity=1, stroke_width=0).scale(0.09)
    head.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(M(pts[k]))
    return VGroup(curve, head)


def charge_mob(q, pos):
    """A charge: coloured disc with its sign, and a boxed label that stays readable over the lines."""
    colour = C_POS if q > 0 else C_NEG
    disc = VGroup(Circle(radius=0.2, color=WHITE, stroke_width=2, fill_color=colour, fill_opacity=1),
                  MathTex("+" if q > 0 else "-", font_size=34, color=BLACK)).move_to(M(pos))
    tag = MathTex(rf"{q:+d}\,\text{{nC}}", color=colour, font_size=30).next_to(disc, DOWN, buff=0.12)
    tag.add_background_rectangle(color=BLACK, opacity=0.85, buff=0.05)
    return VGroup(disc, tag).set_z_index(3)


class EFieldGauss(Scene):
    def construct(self):
        # ---- Beat 1: the question, and the actual charges -----------------------------------
        # SAY: "Two point charges, plus two nanocoulombs and minus one, four centimetres apart.
        #       What is the net electric flux through a closed surface around the positive charge?
        #       Around the negative one? Around both? Around neither?"
        # WHY: the exam question is on screen inside five seconds; no teaser, no analogy.
        strip = Rectangle(width=14.3, height=0.95, fill_color=BLACK, fill_opacity=1, stroke_width=0).to_edge(UP, buff=0)
        question = MathTex(rf"\text{{Charges }}{Q_NC[0]:+d}\text{{ nC and }}{Q_NC[1]:+d}\text{{ nC, 4 cm apart. "
                           r"Net flux through a closed surface around each? both? neither?}", font_size=34)
        if question.width > 13.4:
            question.scale_to_fit_width(13.4)
        question.move_to(strip)
        VGroup(strip, question).set_z_index(5)
        charges = VGroup(*[charge_mob(q, p) for q, p in zip(Q_NC, POS)])
        self.add(strip)
        self.play(FadeIn(question), FadeIn(charges, scale=0.6), run_time=1.2)
        self.wait(3)

        # ---- Beat 2: the real field lines ---------------------------------------------------
        # SAY: "Draw the field. Lines start on positive charge. We draw eight lines for every
        #       nanocoulomb, so sixteen leave the plus two. Each line just follows the field arrow
        #       from point to point."
        # WHY: draw the actual thing: these are integrated curves, so counting them later is honest.
        lines = VGroup(*[line_mob(pts) for pts, _ in LINES])
        legend = Text(f"{LINES_PER_NC} lines per nC", font_size=24, color=C_LINE).move_to([-5.6, -3.6, 0])
        legend.add_background_rectangle(color=BLACK, opacity=0.85, buff=0.08).set_z_index(3)
        self.play(LaggedStart(*[Create(l[0]) for l in lines], lag_ratio=0.08), FadeIn(legend), run_time=4, rate_func=linear)
        self.play(FadeIn(VGroup(*[l[1] for l in lines])), run_time=0.5)

        # SAY: "The minus one can only take eight of them. The other eight never come back: they
        #       run off to infinity."
        # WHY: one focus at a time: only the eight captured lines light up, the rest dim.
        caught = VGroup(*[l for l, (_, end) in zip(lines, LINES) if end is not None])
        free = VGroup(*[l for l, (_, end) in zip(lines, LINES) if end is None])
        assert len(caught) == N_END_NEG and len(free) == N_ESCAPE and len(lines) == N_LINES
        # NOTE: dim curves with set_stroke(opacity=...); set_opacity would also FILL every open curve.
        self.play(free.animate.set_stroke(opacity=0.25), caught.animate.set_color(C_NEG), run_time=1)
        self.wait(1.5)
        self.play(free.animate.set_stroke(opacity=1), caught.animate.set_color(C_LINE), run_time=0.8)

        # ---- The board: a table that fills as we count (it is never wiped) -------------------
        panel = Rectangle(width=5.2, height=6.85, fill_color=BLACK, fill_opacity=0.93, stroke_color=GREY_D,
                          stroke_width=1.5).move_to([4.45, -0.48, 0]).set_z_index(4)
        heads = VGroup(*[Text(s, font_size=24, color=c).move_to([x, 2.5, 0]) for s, c, x in [
            ("surface", C_SURF, COLS["name"]), ("out", C_POS, COLS["out"]), ("in", C_NEG, COLS["inn"]),
            ("net", WHITE, COLS["net"]), ("q (nC)", WHITE, COLS["q"])]]).set_z_index(5)
        self.play(FadeIn(panel), FadeIn(heads), lines.animate.set_stroke(opacity=0.7))

        def count(name, title, y, pace):
            """Draw one closed surface, pop a dot at every crossing while the two counters tick."""
            centre, radius, q_enc = SURFACES[name]
            surf = DashedVMobject(Circle(radius=S * radius, color=C_SURF, stroke_width=5), num_dashes=36).move_to(M(centre))
            row = VGroup(Text(title, font_size=24, color=C_SURF).move_to([COLS["name"], y, 0]),
                         Integer(0, font_size=32, color=C_POS).move_to([COLS["out"], y, 0]),
                         Integer(0, font_size=32, color=C_NEG).move_to([COLS["inn"], y, 0])).set_z_index(5)
            self.play(Create(surf), FadeIn(row), run_time=0.8)
            dots, n_out, n_in = VGroup(), 0, 0
            for pt, sign in CROSS[name]:
                n_out, n_in = n_out + (sign > 0), n_in + (sign < 0)
                row[1].set_value(n_out).move_to([COLS["out"], y, 0]).set_z_index(5)   # set_value rebuilds the digits
                row[2].set_value(n_in).move_to([COLS["inn"], y, 0]).set_z_index(5)
                dot = Dot(M(pt), radius=0.085, color=C_POS if sign > 0 else C_NEG).set_z_index(2)
                dots.add(dot)
                self.play(FadeIn(dot, scale=3), run_time=pace)
            assert (n_out, n_in) == COUNTS[name]
            net = Integer(NET[name], font_size=32, include_sign=NET[name] != 0).move_to([COLS["net"], y, 0])
            q = Integer(q_enc, font_size=32, include_sign=q_enc != 0).move_to([COLS["q"], y, 0])
            VGroup(net, q).set_z_index(5)
            self.play(FadeIn(net, shift=RIGHT * 0.2))
            self.play(FadeIn(q))
            self.wait(0.8)
            self.play(surf.animate.set_stroke(opacity=0.25), dots.animate.set_opacity(0.25), run_time=0.5)   # dim, do not erase
            return VGroup(row, net, q)

        # ---- Beat 3: first surface, slowly (this is the new idea) ----------------------------
        # SAY: "Wrap a closed surface around the plus two. Count every line that crosses it going
        #       out... sixteen. Coming in: none. Net: sixteen out, and inside sits plus two."
        # WHY: time follows difficulty: the first count is slow, one crossing at a time.
        r1 = count("plus", "around +", 1.9, 0.28)

        # ---- Beat 4: the other surfaces, faster ----------------------------------------------
        # SAY: "Around the minus one: eight lines, all going in. Net minus eight; inside, minus one."
        # WHY: same move, already understood, so it runs at twice the speed.
        r2 = count("minus", "around -", 1.3, 0.14)
        # SAY: "Now one big surface around both. Ten cross outwards, but two of those loop back in.
        #       Net eight; inside, plus two minus one is plus one."
        # WHY: the case that breaks naive counting (lines that leave and return) gets its own beat.
        r3 = count("both", "both", 0.7, 0.14)
        # SAY: "And a surface with no charge inside: whatever enters, leaves. Net zero."
        # WHY: the zero case shows the rule is about what is enclosed, not about nearby charge.
        r4 = count("none", "neither", 0.1, 0.2)

        # ---- Beat 5: read the rule off the table --------------------------------------------
        # SAY: "Look down the last two columns. Net lines is always eight times the enclosed charge.
        #       The shape of the surface never mattered, only what is inside."
        # WHY: the law is read off numbers the viewer watched being counted, before any symbol.
        rule = Line([2.1, -0.35, 0], [6.8, -0.35, 0], color=GREY_D, stroke_width=1.5).set_z_index(5)
        boxes = VGroup(*[SurroundingRectangle(VGroup(r[1], r[2]), color=C_SURF, buff=0.08, stroke_width=2)
                         for r in (r1, r2, r3, r4)]).set_z_index(5)
        l1 = MathTex(r"\text{net lines}", "=", f"{LINES_PER_NC}", r"\times", r"q_{\text{enc}}", font_size=34)
        l1.move_to([4.45, -0.75, 0]).set_z_index(5)
        l1[4].set_color(C_SURF)
        self.play(Create(rule), LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.2), run_time=1.5)
        self.play(Write(l1))
        self.wait(1.5)

        # SAY: "Net lines through a surface is what physicists call flux. The eight was our drawing
        #       choice; nature's constant is one over epsilon nought. Flux equals enclosed charge
        #       over epsilon nought. That is Gauss's law."
        # WHY: numbers first, then the same sentence in symbols, sitting directly under it.
        law = MathTex(r"\Phi", "=", r"\frac{q_{\text{enc}}}{\varepsilon_0}", font_size=38).move_to([4.45, -1.6, 0]).set_z_index(5)
        law[2].set_color(C_SURF)
        self.play(FadeOut(boxes), TransformFromCopy(l1, law))
        self.play(Circumscribe(law, color=C_SURF))

        # SAY: "So the answers. Around the plus two: two nanocoulombs over epsilon nought, about two
        #       hundred and twenty-six newton metres squared per coulomb. Around the minus one: minus
        #       one hundred and thirteen. Around both: plus one hundred and thirteen. Neither: zero."
        # WHY: end on the asked-for numbers, each beside the row it came from.
        answers = VGroup(*[
            MathTex(rf"\Phi_{{\text{{{label}}}}}", "=", rf"{FLUX[name]:+.1f}" if FLUX[name] else "0",
                    r"\ \mathrm{N\,m^2/C}", font_size=28)
            for label, name in [("around +", "plus"), ("around --", "minus"), ("both", "both"), ("neither", "none")]])
        answers.arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([4.45, -3.05, 0]).set_z_index(5)
        for a, name in zip(answers, ["plus", "minus", "both", "none"]):
            a[2].set_color(C_POS if FLUX[name] > 0 else C_NEG if FLUX[name] < 0 else WHITE)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.15) for a in answers], lag_ratio=0.5), run_time=3)
        self.wait(3)
