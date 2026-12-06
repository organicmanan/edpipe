"""Tiny two-section voiceover demo (plain Scene + VoiceMixin).

Render:  "$EDPIPE_PY" -m manim -ql examples/voice_demo.py S01_Demo S02_Demo
Silent:  EDPIPE_VOICE=off  (no synthesis; waits use an estimated reading time)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from manim import BLUE, DOWN, RED, UP, Circle, FadeIn, Scene, Text, VGroup, Write  # noqa: E402
from edpipe_voice import VoiceMixin  # noqa: E402


class S01_Demo(VoiceMixin, Scene):
    def construct(self):
        title = Text("Two red balls", font_size=48).to_edge(UP)
        balls = VGroup(*[Circle(0.3, color=c, fill_opacity=1) for c in (RED, RED, RED, BLUE, BLUE)]).arrange(buff=0.3)
        with self.voice("A bag holds 3 red balls and 2 blue balls.") as v:
            self.play(Write(title), run_time=v.at("3"))
            self.play(FadeIn(balls, lag_ratio=0.2), run_time=v.remaining * 0.8)
        self.say_over("We take two out, one after the other, without putting the first back.")


class S02_Demo(VoiceMixin, Scene):
    def construct(self):
        eq = Text("P = 3/5 × 2/4 = 3/10", font_size=48)  # Text, not MathTex: keeps the demo LaTeX-free
        with self.voice(r"So the chance is $\frac{3}{5} \times \frac{2}{4}$, which is 3/10.") as v:
            self.play(Write(eq), run_time=v.duration * 0.6)
        with self.voice("That is 0.3, or 30%.") as v:
            self.play(eq.animate.shift(DOWN), run_time=v.duration)
