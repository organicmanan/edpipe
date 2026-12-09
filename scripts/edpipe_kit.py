"""edpipe kit: the whole API is Narrated and trace().

    from manim import *
    from edpipe_kit import Narrated, trace

    class S01_Charge(Narrated, Scene):          # one Scene per section; class order = video order
        CHAPTER = "Charging the capacitor"      # optional chapter title in the mp4 (never drawn)
        def construct(self):
            T = trace()                          # lessons/<id>_trace.json, from the solution script
            with self.voice("The capacitor charges toward nine volts.") as v:
                self.play(Create(curve), run_time=2)

Narrated.voice(text): narration on (brief "narration": true and EDPIPE_VOICE not "off") -> the
line is spoken by Kokoro; the block runs under the audio and is padded to its end plus a 0.25 s
gap. Narration off -> nothing at all: no text on screen, no hold, the block runs as written, and
v.duration is 0. Nothing is ever drawn: with narration the captions go to videos/<id>.srt.
"""
import inspect
import json
import numbers
import os
import sys

from manim import config

import edpipe_fast  # noqa: F401  (render speed-ups that leave the picture unchanged)
import edpipe_brief
import edpipe_trace
from edpipe_voice import VoiceMixin, ensure_audio, current_voice

__all__ = ["Narrated", "trace"]

# A render runs in a frozen copy of the lesson (build_video.sh): an image, SVG or other asset named
# by a relative path is looked up in the lesson's own folder as well.
if os.environ.get("EDPIPE_LESSON_DIR"):
    config.assets_dir = os.environ["EDPIPE_LESSON_DIR"]

_TRACES = {}


def trace():
    """The solution's arrays: lessons/<id>_trace.json, written by edpipe_trace.save(__file__, ...)
    in lessons/<id>_solution.py. A dict; lists of numbers are numpy arrays, other values as saved;
    a missing key stops the build and lists the keys."""
    f = sys._getframe(1)
    while f is not None:                  # the nearest caller whose file has a trace beside it
        p = edpipe_trace.path_for(f.f_code.co_filename)
        if os.path.exists(p):
            break
        f = f.f_back
    src = sys._getframe(1).f_code.co_filename if f is None else f.f_code.co_filename
    p = edpipe_trace.path_for(src)
    if p not in _TRACES:
        _TRACES[p] = edpipe_trace.load(src)
    return _TRACES[p]


class _Silent:
    """`with self.voice(...) as v:` when narration is off: does nothing; v.duration is 0."""
    duration = elapsed = remaining = 0.0

    def frac(self, f):
        return 0.0

    def at(self, word):
        return 0.0

    def until(self, word):
        return 0.0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class Narrated(VoiceMixin):
    """Mix in before Scene: class S01_Name(Narrated, Scene). Adds self.voice(text)."""
    CHAPTER = None

    def _lesson_file(self):
        try:
            return inspect.getfile(type(self))
        except (TypeError, OSError):
            return "lesson.py"

    @property
    def narration(self):
        """True when the lines are spoken: the brief says so and EDPIPE_VOICE is not "off"."""
        on = self.__dict__.get("_edpipe_narration")
        if on is None:
            off = current_voice().lower() in ("off", "0", "none", "silent", "false")
            on = self.__dict__["_edpipe_narration"] = (not off) and edpipe_brief.load(self._lesson_file())["narration"]
        return on

    def voice(self, text, **kw):
        if not self.narration:
            return _Silent()
        prof = edpipe_brief.load(self._lesson_file())["profile"]
        kw.setdefault("speed", prof["speed"])
        kw.setdefault("gap", prof["gap"])
        return super().voice(text, **kw)

    # v.until(word), v.remaining, v.frac(..) and every value of the silent handle can be 0 (word
    # already spoken, block already over, narration off). Manim raises on a wait or play of <= 0 s,
    # so self.wait(<= 0) does nothing and play(..., run_time=<= 0) runs as one frame (snap to end).
    # Positive values pass through untouched (Manim itself rounds anything under a frame up to one).
    def wait(self, duration=None, *args, **kw):
        if duration is None:
            return super().wait(*args, **kw)
        if duration <= 0:
            return None
        return super().wait(duration, *args, **kw)

    def play(self, *args, **kw):
        rt = kw.get("run_time")
        if isinstance(rt, numbers.Real) and rt <= 0:
            kw["run_time"] = 1 / config.frame_rate
        return super().play(*args, **kw)

    def tear_down(self):
        if self.narration and not config.dry_run:
            ensure_audio(self)
            # media/parts/<lesson>/<Section>.json: the spoken lines' times, for the .srt (edpipe_post.py).
            lesson = os.path.splitext(os.path.basename(self._lesson_file()))[0]
            folder = os.path.join("media", "parts", lesson)
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, type(self).__name__ + ".json")
            part = {"voice": [{"start": e["start"], "duration": e["duration"], "text": e["text"],
                               "spoken": not e.get("silent", False)} for e in self._voice_log]}
            with open(path + ".tmp", "w", encoding="utf-8") as f:
                json.dump(part, f, indent=1, ensure_ascii=False)
            os.replace(path + ".tmp", path)
        return super(VoiceMixin, self).tear_down()
