"""Tiny two-section narration demo: plain Scenes + Narrated.

Build:   bash <skill>/scripts/build_video.sh lessons/voice_demo.py -ql
Narration on: each `with self.voice(...)` block runs as written, then waits out its spoken line.
Narration off: voice() does nothing; the blocks run exactly as written.
"""
from manim import BLUE, DOWN, RED, UP, Circle, FadeIn, MathTex, Scene, Text, VGroup, Write

from edpipe_kit import Narrated


class S01_Demo(Narrated, Scene):
    CHAPTER = "The bag"

    def construct(self):
        title = Text("Two balls from a bag", font_size=48).to_edge(UP)
        balls = VGroup(*[Circle(0.3, color=c, fill_opacity=1) for c in (RED, RED, RED, BLUE, BLUE)]).arrange(buff=0.3)
        with self.voice("A bag holds 3 red balls and 2 blue balls."):
            self.play(Write(title), run_time=1.0)
            self.play(FadeIn(balls, lag_ratio=0.2), run_time=1.5)
        with self.voice("We take two out, one after the other, without putting the first back."):
            self.play(balls[0].animate.shift(UP), run_time=0.8)
            self.play(balls[1].animate.shift(UP), run_time=0.8)


class S02_Demo(Narrated, Scene):
    CHAPTER = "The chance"

    def construct(self):
        eq = MathTex(r"P = \frac{3}{5} \times \frac{2}{4} = \frac{3}{10}", font_size=56)
        with self.voice("So the chance both are red is three fifths times two quarters, which is three tenths."):
            self.play(Write(eq), run_time=2.0)
        with self.voice("That is 0.3, or 30%."):
            self.play(eq.animate.shift(DOWN), run_time=1.0)
