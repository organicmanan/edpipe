"""edpipe lesson kit. Import with: from edpipe_kit import *

The kit turns spoken lines into narration (or bubbles) and checks the layout: nothing cut off by
the frame or over the section label, no text touching other text or crossed by a line, no text
under MIN_FONT, no bubble covering anything, nothing in the caption strip. A failed check is a
gate: the build prints GATES FAILED and exits 2.
"""
import inspect
import json
import os
import re

from manim import *

import edpipe_fast  # noqa: F401  (speed-ups that leave the picture unchanged)
from edpipe_tex import tex_escape
from edpipe_voice import VoiceMixin
import edpipe_brief
import edpipe_trace

# A render runs in a frozen copy of the lesson (build_video.sh): an image, SVG or other asset named
# by a relative path is looked up in the lesson's own folder as well.
if os.environ.get("EDPIPE_LESSON_DIR"):
    config.assets_dir = os.environ["EDPIPE_LESSON_DIR"]

BUBBLE_FILL = "#2b2d42"
BUBBLE_EDGE = "#8ecae6"
GIVEN, ASKED, ANSWER, WARN = BLUE, YELLOW, GREEN, RED
MIN_FONT = 22            # nothing on screen may end up smaller than this


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------
MAX_DRIFT = 1.0  # seconds animations may run past the line they sit under before a WARNING
CAPTION_FONT = 24


def read_time(text):
    """Seconds a bubble is held: (2.5 words/s plus 1 s to look at it), minimum 1.5 s.

    Pass the words themselves, or the object `wrap_text` returned. Never pass `some_text.text`:
    Manim strips the spaces from it, so a whole paragraph would count as one word."""
    text = getattr(text, "plain", text)
    if isinstance(text, str) and len(text) > 25 and " " not in text.strip():
        raise ValueError("read_time: this text has no spaces (did you pass `.text` of a Text object?). "
                         "Pass the original string or the wrap_text object.")
    words = len(re.sub(r"\\[a-zA-Z]+|[{}^_$]", " ", str(text)).split())
    return max(1.5, words / 2.5 + 1.0)


_TEX_CAL = None
_LINE_WIDTH = {}     # (one line of text, font_size) -> its width, measured once per process
_PER_LETTER = {}     # font_size -> width per letter of the last line measured (for the next guess)


def _tex_block(text, max_width, font_size, color):
    """Wrapped text with inline $maths$, set by LaTeX in a box max_width wide, sized to match Text."""
    global _TEX_CAL
    if _TEX_CAL is None:
        # LaTeX letters come out smaller than Pango letters at the same font_size; measure both once.
        _TEX_CAL = (Text("x", font_size=48).height / Tex("x", font_size=48).height,
                    Tex(r"\rule{4cm}{1pt}", font_size=48).width / 4)
    match, units_per_cm = _TEX_CAL
    size = font_size * match
    cm = max_width / (units_per_cm * size / 48)
    # "{ {" keeps Manim from reading "{{" as its own part-splitting notation
    body = tex_escape(text).replace("{{", "{ {").replace("}}", "} }")
    return Tex(rf"\begin{{minipage}}{{{cm:.2f}cm}}\raggedright {body}\end{{minipage}}",
               font_size=size, color=color)


def wrap_text(text, max_width=5.0, font_size=28, color=WHITE):
    """Text wrapped on word boundaries to fit max_width. `$...$` parts are typeset as maths.
    The result remembers its words in `.plain`, so `read_time(the_object)` gives the right pause."""
    m = _wrap_text(text, max_width, font_size, color)
    m.plain = text
    return m


def _wrap_text(text, max_width, font_size, color):
    if not text.strip():
        raise ValueError("wrap_text: empty text")
    if "$" in text.replace(r"\$", ""):
        return _tex_block(text, max_width, font_size, color)
    # Each line takes as many words as fit. Building a Text just to measure it is the slow part, so
    # the line length is guessed from the letters measured so far and then corrected word by word,
    # instead of measuring after every single word. The line breaks come out the same.
    words = text.replace(r"\$", "$").split()

    def fits(i, k):
        line = " ".join(words[i:i + k])
        key = (line, font_size)
        if key not in _LINE_WIDTH:
            _LINE_WIDTH[key] = Text(line, font_size=font_size).width
            _PER_LETTER[font_size] = max(_LINE_WIDTH[key] / max(len(line), 1), 1e-6)
        return _LINE_WIDTH[key] <= max_width

    lines, i = [], 0
    while i < len(words):
        max_letters = max_width / _PER_LETTER.get(font_size, font_size * 0.0118)
        k, used = 0, -1
        while i + k < len(words) and used + 1 + len(words[i + k]) <= max_letters:
            used += 1 + len(words[i + k])
            k += 1
        k = max(k, 1)
        if k == 1 or fits(i, k):
            while i + k < len(words) and fits(i, k + 1):
                k += 1
        else:
            k -= 1
            while k > 1 and not fits(i, k):
                k -= 1
        lines.append(" ".join(words[i:i + k]))
        i += k
    t = Text("\n".join(lines), font_size=font_size, color=color, line_spacing=1.0)
    if t.width > max_width:          # one word wider than the whole box
        t.scale_to_fit_width(max_width)
    return t


# ---------------------------------------------------------------------------
# Layout checks
# ---------------------------------------------------------------------------

# Text kinds checked by the text-overlap gate, and the clear gap two of them must keep.
# A DecimalNumber (and Integer) is one piece of text: its digits sit side by side on purpose.
_TEXT_TYPES = (Text, MarkupText, MathTex, Tex, SingleStringMathTex, DecimalNumber)
MIN_TEXT_GAP = 0.05
CROSS_INSET = 0.04      # a line may graze a label's box edge; inside this inset it runs through the text


def overlaps(a, b, pad=0.1):
    """True if the bounding boxes of mobjects a and b overlap (with padding)."""
    return not (a.get_right()[0] + pad < b.get_left()[0] or b.get_right()[0] + pad < a.get_left()[0]
                or a.get_top()[1] + pad < b.get_bottom()[1] or b.get_top()[1] + pad < a.get_bottom()[1])


def _box(m):
    """(left, right, bottom, top) of m exactly as get_left()/get_right()/... compute them, in one pass:
    a VMobject's edges come from its family's anchors, any other mobject's from all its points.
    None if m has no points. The frame checks call this once per object instead of four times."""
    if isinstance(m, VMobject):
        parts = []
        for sm in m.get_family():
            p = sm.points
            if len(p) == 0:
                continue
            if len(p) == 1:
                parts.append(p)
            else:
                n = sm.n_points_per_cubic_curve
                parts.append(p[0::n])
                parts.append(p[n - 1::n])
        if not parts:
            return None
        pts = np.concatenate(parts)
    else:
        pts = m.get_all_points()
        if len(pts) == 0:
            return None
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    return (lo[0], hi[0], lo[1], hi[1])


def _hit(a, b, pad):
    """overlaps() on two boxes from _box()."""
    return not (a[1] + pad < b[0] or b[1] + pad < a[0] or a[3] + pad < b[2] or b[3] + pad < a[2])


def _clearance(a, b, pad):
    """How far one of two overlapping boxes must move to clear the other: (sideways, up/down)."""
    return (min(a[1], b[1]) - max(a[0], b[0]) + pad, min(a[3], b[3]) - max(a[2], b[2]) + pad)


def assert_no_overlaps(*mobs, names=None):
    """Raise if any two of the given mobjects overlap. Call after building a layout."""
    n = names or [f"#{k}" for k in range(len(mobs))]
    for i in range(len(mobs)):
        for j in range(i + 1, len(mobs)):
            if overlaps(mobs[i], mobs[j], pad=0):
                raise ValueError(f"Layout overlap: {n[i]} and {n[j]}")


def _describe(m):
    # Text.text has its spaces stripped; original_text is what the lesson wrote.
    s = (getattr(m, "tex_string", None) or getattr(m, "original_text", None)
         or getattr(m, "text", None) or "")
    return f"{type(m).__name__}({str(s)[:40]!r})" if s else type(m).__name__


# ---------------------------------------------------------------------------
# Bubble
# ---------------------------------------------------------------------------
class TextBubble(VGroup):
    """A speech-bubble callout: rounded box + tail pointing at `target`.

    TextBubble("text", target=mob, direction=UR, avoid=[...])
      - content: text (str, may hold $maths$) or any Mobject to put inside
      - target: Mobject or point the tail points at (None = no tail)
      - direction: preferred side of the target (UP, UR, RIGHT, ...)
      - avoid: mobjects the bubble must not cover
      - max_width: text wraps to stay inside this width (scene units)
    Animate with: self.play(bubble.pop_in()) and self.play(bubble.pop_out())
    """

    def __init__(self, content, target=None, direction=UR, max_width=5.0,
                 font_size=28, buff=0.6, color=BUBBLE_EDGE, avoid=(), **kwargs):
        super().__init__(**kwargs)
        self.avoid = list(avoid)
        label = content if isinstance(content, str) else _describe(content)
        if isinstance(content, str):
            content = wrap_text(content, max_width=max_width, font_size=font_size)
        box = RoundedRectangle(
            corner_radius=0.2,
            width=content.width + 0.5, height=content.height + 0.4,
            fill_color=BUBBLE_FILL, fill_opacity=0.95,
            stroke_color=color, stroke_width=2.5,
        )
        content.move_to(box)
        self.box, self.content, self.tail = box, content, None
        self.add(box, content)
        fail = ValueError(f"TextBubble: no clear spot for a {box.width:.1f} x {box.height:.1f} bubble: {label!r}. "
                          "Shorten the text, clear space, or pass avoid=[...] yourself.")
        if target is None:
            for p in (ORIGIN, DOWN * 2.4, UP * 2.0, RIGHT * 3.8, LEFT * 3.8,
                      DOWN * 2.4 + RIGHT * 3.8, DOWN * 2.4 + LEFT * 3.8):
                self.move_to(p)
                self._keep_on_screen()
                if not any(overlaps(box, m) for m in self.avoid):
                    break
            else:
                raise fail
        else:
            is_mob = isinstance(target, Mobject)
            blockers = self.avoid + ([target] if is_mob else [])
            sides = [direction] + [s for s in (UP, DOWN, RIGHT, LEFT, UR, UL, DR, DL)
                                   if not np.allclose(s, direction)]
            # Search order: nearest first. For each distance try every side, and on each side
            # try sliding along it, so a bubble can sit beside a crowded spot instead of failing.
            tp = None
            for extra in (0, -0.25, 0.5, 1.0, 1.8):
                for s in sides:
                    p = target.get_critical_point(s) if is_mob else np.array(target, dtype=float)
                    along = RIGHT if s[0] == 0 else UP if s[1] == 0 else None
                    for slide in (0, 1.5, -1.5, 3.0, -3.0) if along is not None else (0,):
                        self.next_to(p, s, buff=buff + extra)
                        if slide:
                            self.shift(along * slide)
                        self._keep_on_screen()
                        if not any(overlaps(box, m, pad=0.2) for m in blockers):
                            tp = p
                            break
                    if tp is not None:
                        break
                if tp is not None:
                    break
            if tp is None:
                raise fail
            # The tail leaves the box side that faces the target, as close to it as possible.
            c = box.get_center()
            l, r = box.get_left()[0] + 0.35, box.get_right()[0] - 0.35
            b, t = box.get_bottom()[1] + 0.3, box.get_top()[1] - 0.3
            v = tp - c
            if abs(v[1]) * box.width >= abs(v[0]) * box.height:   # target above/below
                y = box.get_bottom()[1] if v[1] < 0 else box.get_top()[1]
                base_c, perp = np.array([np.clip(tp[0], l, r), y, 0]), RIGHT * 0.15
            else:                                                 # target left/right
                x = box.get_left()[0] if v[0] < 0 else box.get_right()[0]
                base_c, perp = np.array([x, np.clip(tp[1], b, t), 0]), UP * 0.15
            d = normalize(tp - base_c)
            inset = -d * 0.05  # tuck the base under the box edge so the seam is hidden
            self.tail = Polygon(base_c + perp + inset, base_c - perp + inset, tp - d * 0.12,
                                fill_color=BUBBLE_FILL, fill_opacity=0.95,
                                stroke_color=color, stroke_width=2.5)
            self.add_to_back(self.tail)
            self.tail.set_z_index(10)
        # Bubbles always draw above what they explain.
        box.set_z_index(11)
        content.set_z_index(12)

    def _on_screen(self, margin=0.3):
        hw, hh = config.frame_width / 2 - margin, config.frame_height / 2 - margin
        return (self.get_left()[0] >= -hw and self.get_right()[0] <= hw
                and self.get_bottom()[1] >= -hh and self.get_top()[1] <= hh)

    def _keep_on_screen(self, margin=0.3):
        hw, hh = config.frame_width / 2 - margin, config.frame_height / 2 - margin
        dx = max(0, -self.get_left()[0] - hw) - max(0, self.get_right()[0] - hw)
        dy = max(0, -self.get_bottom()[1] - hh) - max(0, self.get_top()[1] - hh)
        self.shift(RIGHT * dx + UP * dy)

    def pop_in(self):
        return FadeIn(self, scale=0.8)

    def pop_out(self):
        return FadeOut(self, scale=0.8)


# ---------------------------------------------------------------------------
# Lesson building blocks. Subclass LessonScene for every section of a video.
# ---------------------------------------------------------------------------
class LessonScene(VoiceMixin, Scene):
    """Base class for lesson sections. One Scene per section, named S01_..., S02_... in viewing order.

    Class attributes to set in a subclass:
      SECTION = "What a probability is"   -> small grey label, top-left (the chapter title)
    """
    SECTION = ""

    @property
    def lesson(self):
        try:
            return os.path.splitext(os.path.basename(inspect.getfile(type(self))))[0]
        except (TypeError, OSError):
            return "lesson"

    def setup(self):
        self.header = None
        self._flagged = set()
        try:
            self.brief = edpipe_brief.load(inspect.getfile(type(self)))
        except (TypeError, OSError):
            self.brief = edpipe_brief.load("lesson.py")
        self._caption = None
        self._samples, self._transient = None, set()   # mid-play checks (see play_internal)
        self._t_off = 0.0         # a mid-play check's time relative to the renderer's clock
        self._part = {"section": self.SECTION, "gates": [], "warnings": []}
        self._save_part()
        if self.SECTION:
            self.header = Text(self.SECTION, font_size=24, color=GRAY_B).to_corner(UL, buff=0.3)
            self.add(self.header)

    # -- frame guard --------------------------------------------------------
    # Checked: the end of every play() and wait() (a wait is a play), the last frame (tear_down),
    # and, in a play driven by values (a ValueTracker animation, or anything on screen with an
    # updater), 25/50/75% of the way through, so a sweep that passes through a label is caught.
    MID_CHECKS = (0.25, 0.5, 0.75)

    def play(self, *args, **kwargs):
        super().play(*args, **kwargs)
        self._check_frame()

    def play_internal(self, skip_rendering=False):
        self._samples, self._transient = self._mid_plan(), set()
        try:
            super().play_internal(skip_rendering)
        finally:
            self._samples, self._transient, self._t_off = None, set(), 0.0

    def _mid_plan(self):
        """[(time, ids of the objects a plain animation is moving)] for a play driven by values, else None."""
        leaves, stack = [], list(self.animations or [])
        while stack:
            a = stack.pop()
            if getattr(a, "animations", None):
                stack.extend(a.animations)
            else:
                leaves.append(a)
        driven = [a for a in leaves if any(isinstance(f, ValueTracker) for f in a.mobject.get_family())]
        if not driven and not any(f.updaters for m in self.mobjects for f in m.get_family()):
            return None
        # Mid-way through a FadeIn, Transform or Write an object is between two looks: only what the
        # values move is checked there; the plain animations' objects are checked at the end.
        moving = {id(f) for a in leaves if a not in driven and not isinstance(a, Wait)
                  for f in a.mobject.get_family()}
        run = self.get_run_time(self.animations)
        return [(f * run, moving) for f in self.MID_CHECKS]

    def update_to_time(self, t):
        if not self._samples:
            return super().update_to_time(t)
        if self.renderer.skip_animations:
            # --check jumps straight to the end of a play: step through the sample times first.
            run = self.get_run_time(self.animations)
            while self._samples and self._samples[0][0] < t:
                s, moving = self._samples.pop(0)
                super().update_to_time(s)
                self._t_off = s - run
                self._mid_check(moving)
            self._t_off = 0.0
            return super().update_to_time(t)
        super().update_to_time(t)
        while self._samples and self._samples[0][0] <= t:
            self._mid_check(self._samples.pop(0)[1])

    def _mid_check(self, moving):
        self._transient = moving
        try:
            self._check_frame()
        finally:
            self._transient = set()

    def _now(self):
        return self.renderer.time + self._t_off

    def _check_frame(self):
        """Anything past the frame edge, over the section label or in the caption strip, text on
        text, a line through a label, a bubble over something: logged for the build to report."""
        hw, hh = config.frame_width / 2 + 0.02, config.frame_height / 2 + 0.02
        head = _box(self.header) if self.header is not None else None
        cap = _box(self._caption) if self._caption is not None else None
        skip = self._transient
        for m in self.mobjects:
            if m is self.header or isinstance(m, ValueTracker) or id(m) in skip:   # a tracker is a number
                continue
            mb = _box(m)
            if mb is None:
                continue
            fault = None
            if mb[0] < -hw or mb[1] > hw or mb[2] < -hh or mb[3] > hh:
                side = [s for s, out in (("left", mb[0] < -hw), ("right", mb[1] > hw),
                                         ("bottom", mb[2] < -hh), ("top", mb[3] > hh)) if out]
                fault = (f"is cut off by the frame edge ({'/'.join(side)}; it spans x {mb[0]:.2f}..{mb[1]:.2f}, "
                         f"y {mb[2]:.2f}..{mb[3]:.2f}; the frame is x ±{hw - 0.02:.2f}, y ±{hh - 0.02:.2f})")
            elif head is not None and _hit(mb, head, 0):
                fault = (f"covers the section label (keep the top 0.8 units free; its top is at y {mb[3]:.2f}, "
                         f"the label's bottom at y {head[2]:.2f})")
            elif (cap is not None and m is not self._caption and _hit(mb, cap, 0.05)
                  and any(len(p.points) and _hit(_box(p), cap, 0.05) for p in m.get_family())):
                fault = (f"runs into the caption strip (keep content above y = -2.85; its bottom is at "
                         f"y {mb[2]:.2f})")
            if fault:
                # Keyed on the object, not its type: two cut-off Lines are two faults, one Line cut
                # off in many frames is one.
                d = _describe(m)
                self._gate(("frame", id(m), d), f"{d} {fault}")
        self._check_bubbles()
        self._check_text_overlap()

    def _check_bubbles(self):
        """A bubble's box must not cover anything visible: what the body drew after the bubble popped
        in can end up underneath it, which the text gap check does not see (box, not glyphs)."""
        frame_area = config.frame_width * config.frame_height
        bubbles = [m for m in self.mobjects if isinstance(m, TextBubble)]
        for b in bubbles:
            box = _box(getattr(b, "box", b))
            if box is None:
                continue
            for m in self.mobjects:
                if (m is b or m is self.header or isinstance(m, (TextBubble, ValueTracker))
                        or id(m) in self._transient):
                    continue
                for p in m.family_members_with_points():
                    if (p.width * p.height > 0.35 * frame_area
                            or max(p.get_fill_opacity(), p.get_stroke_opacity()) < 0.05):
                        continue
                    if _hit(box, _box(p), 0.02):
                        key = ("covered", _describe(b), _describe(m))
                        self._gate(key, f"a bubble ('{getattr(b.content, 'original_text', '')!s:.40}') covers {_describe(m)}. Give the "
                                   "line a target with room beside it, drop the target (it then goes in the bottom "
                                   "strip), or move what it covers.")
                        break

    def _check_text_overlap(self):
        """No two pieces of text (Text, MathTex, a matrix entry, a label) may sit on top of each other.

        Catches what the frame guard cannot: a tall fraction in a Matrix row growing into the row
        above, an arrow label on a node letter, two lines placed at the same spot.
        """
        units = []

        def visit(m, inside_text, in_bubble=False):
            if id(m) in self._transient:
                return
            is_text = isinstance(m, _TEXT_TYPES)
            in_bubble = in_bubble or isinstance(m, TextBubble)
            # A MathTex holds no points itself: its glyphs do, so read the opacity from them.
            if is_text and not inside_text and any(
                    s.get_fill_opacity() > 0.05 or s.get_stroke_opacity() > 0.05
                    for s in m.family_members_with_points()):
                units.append(m)
                if not in_bubble:          # a bubble's fill hides what is under its text
                    free.append(m)
            for s in m.submobjects:
                visit(s, inside_text or is_text, in_bubble)

        free = []
        for m in self.mobjects:
            if m is not self.header:
                visit(m, False)
        self._check_text_crossed(free)
        boxes = [_box(u) for u in units]
        for i in range(len(units)):
            for j in range(i + 1, len(units)):
                a, b = boxes[i], boxes[j]
                if _hit(a, b, MIN_TEXT_GAP):
                    da, db = _describe(units[i]), _describe(units[j])
                    dx, dy = _clearance(a, b, MIN_TEXT_GAP)
                    self._gate(("overlap", da, db), f"{da} touches or overlaps {db}. Text must keep a clear gap from other text: "
                               f"move one at least {dy:.2f} up/down or {dx:.2f} sideways (first spans x {a[0]:.2f}..{a[1]:.2f}, "
                               f"y {a[2]:.2f}..{a[3]:.2f}; second x {b[0]:.2f}..{b[1]:.2f}, y {b[2]:.2f}..{b[3]:.2f}), "
                               "or for a Matrix with fractions use v_buff=1.4 or more.")

    def _check_text_crossed(self, units):
        """No line, curve, chart rim, grid line or arrowhead may run through a label: the viewer
        loses the number under it. A label with a backing (add_background_rectangle) is readable
        over anything; a bubble, a caption, a Cross and a box drawn round text are exempt."""
        cap = set(map(id, self._caption.get_family())) if self._caption is not None else set()
        texts = []
        for t in units:
            if id(t) in cap or getattr(t, "background_rectangle", None) is not None:
                continue
            if max(max(p.get_fill_opacity(), p.get_stroke_opacity()) for p in t.family_members_with_points()) < 0.3:
                continue
            b = _box(t)
            if b and b[1] - b[0] > 2 * CROSS_INSET and b[3] - b[2] > 2 * CROSS_INSET:
                texts.append((t, (b[0] + CROSS_INSET, b[1] - CROSS_INSET, b[2] + CROSS_INSET, b[3] - CROSS_INSET)))
        if not texts:
            return
        lines = []

        def visit(m):
            if (isinstance(m, _TEXT_TYPES + (TextBubble, Cross, SurroundingRectangle, ValueTracker))
                    or m is self.header or id(m) in cap or id(m) in self._transient):
                return
            if isinstance(m, VMobject) and len(m.points) >= 4 and (
                    (m.get_stroke_width() > 0 and m.get_stroke_opacity() > 0.4) or m.get_fill_opacity() > 0.5):
                lines.append(m)
            for s in m.submobjects:
                visit(s)

        for m in self.mobjects:
            visit(m)
        for ln in lines:
            lb = _box(ln)
            near = [(t, b) for t, b in texts if lb and _hit(lb, b, 0)
                    and ("crossed", _describe(t)) not in self._flagged]
            if not near:
                continue
            pts = ln.points[: len(ln.points) // 4 * 4].reshape(-1, 4, 3)
            for t, b in near:
                lo = np.array([b[0], b[2]])
                hi = np.array([b[1], b[3]])
                # only the curve pieces whose control points come near this label
                cmin, cmax = pts[:, :, :2].min(axis=1), pts[:, :, :2].max(axis=1)
                cand = pts[np.all(cmax >= lo, axis=1) & np.all(cmin <= hi, axis=1)]
                if not len(cand):
                    continue
                n = int(min(400, max(2, np.ceil(np.linalg.norm(np.diff(cand, axis=1), axis=2).sum(1).max() / 0.02))))
                s = np.linspace(0, 1, n)[:, None]
                bern = np.hstack([(1 - s) ** 3, 3 * s * (1 - s) ** 2, 3 * s ** 2 * (1 - s), s ** 3])   # n x 4
                xy = np.einsum("nk,ckd->cnd", bern, cand[:, :, :2]).reshape(-1, 2)
                inside = np.all((xy > lo) & (xy < hi), axis=1)
                if inside.any():
                    x, y = xy[inside][0]
                    self._gate(("crossed", _describe(t)), f"{_describe(t)} has a line or shape ({type(ln).__name__}) running "
                               f"through it (at x {x:.2f}, y {y:.2f}; the label spans x {b[0]:.2f}..{b[1]:.2f}, y {b[2]:.2f}..{b[3]:.2f}). "
                               "Move the label clear of the line, or give it a backing: label.add_background_rectangle().")

    def _where(self):
        """', lesson line N': the line of the lesson file running when a gate fired, so a fix goes
        straight to it (the innermost frame in the lesson file: its construct or one of its helpers)."""
        try:
            lesson = os.path.normcase(os.path.abspath(inspect.getfile(type(self))))
        except (TypeError, OSError):
            return ""
        f = inspect.currentframe()
        while f is not None:
            if os.path.normcase(os.path.abspath(f.f_code.co_filename)) == lesson:
                return f", lesson line {f.f_lineno}"
            f = f.f_back
        return ""

    def _gate(self, key, problem):
        """A layout fault: logged, and saved in this section's part for the build's GATES FAILED list."""
        if key not in self._flagged:
            self._flagged.add(key)
            msg = f"{type(self).__name__} at {self._now():.1f}s{self._where()}: {problem}"
            logger.warning(msg)
            self._part["gates"].append({"msg": msg})
            self._save_part()

    # -- the trace -----------------------------------------------------------------------------
    def trace(self):
        """The solution's trace, lessons/<id>_trace.json (scripts/edpipe_trace.py): the arrays that
        drive the pictures (ValueTracker + always_redraw). A dict; a missing key stops the build and
        lists the keys."""
        if getattr(self, "_trace", None) is None:
            self._trace = edpipe_trace.load(inspect.getfile(type(self)))
        return self._trace

    # -- the frame: picture area, working column -----------------------------------------------
    def area(self):
        """The free rectangle for the picture and the working: below the section label and above
        the caption strip, 0.4 in from the sides. A Region: .left .right .bottom .top .center
        .width .height, .cols(0.55, 0.45) / .rows(...) to split it, and .column() for a working
        column inside it."""
        top = self.header.get_bottom()[1] - 0.25 if self.header else 3.7
        # 0.1 above the caption strip (-2.85): a label right on the line still touches a two-line
        # caption. Narration off keeps the same strip for the bubbles with no target.
        bottom = -2.75
        hw = config.frame_width / 2 - 0.4
        return Region(self, -hw, hw, bottom, top)

    def fit(self, mob, region=None, smallest_font=None):
        """Scale mob down (never up) to fit region (default: area()) and centre it there. With
        smallest_font, a gate if its text would end up under MIN_FONT. Returns mob."""
        r = region or self.area()
        s = min(1.0, r.width / max(mob.width, 1e-6), r.height / max(mob.height, 1e-6))
        if smallest_font and smallest_font * s < MIN_FONT:
            self._gate(("fit", _describe(mob), round(mob.height, 1)), f"{_describe(mob)}: too much for its "
                       f"area (text would shrink to {smallest_font * s:.0f}, minimum {MIN_FONT}). Split it.")
        mob.scale(s).move_to(r.center)
        return mob

    def column(self, region=None, gap=0.25):
        """A working column: put() stacks lines down from the top of region (default: area()),
        left-aligned, each by its measured height. A gate when a line would pass the bottom."""
        return Column(self, region or self.area(), gap)

    # -- bubbles and spoken lines --------------------------------------------------------------
    def _blockers(self, target):
        """What a bubble must not cover: everything on screen except the target's own ancestors."""
        frame_area = config.frame_width * config.frame_height
        out = []

        def visit(m):
            if m is target or len(m.get_all_points()) == 0:
                return
            holds_target = isinstance(target, Mobject) and target in m.get_family()
            big = m.width * m.height > 0.35 * frame_area
            # A scattered group's box can swallow the target although no member touches it.
            around = isinstance(target, Mobject) and overlaps(m, target, pad=0)
            if (holds_target or big or around) and m.submobjects:
                for sub in m.submobjects:
                    visit(sub)
            elif not big:           # a full-frame leaf is a background, not a blocker
                out.append(m)

        for m in self.mobjects:
            visit(m)
        return out

    def say(self, text, target=None, direction=UP, avoid=None, keep=False, max_width=5.0, hold=None,
            place_only=False):
        """Pop a bubble, hold it for its reading time, remove it unless keep=True. Returns the bubble.

        avoid=None keeps the bubble off everything on screen. Pass a list to choose yourself.
        hold overrides the reading time (seconds); set it when `text` is a Mobject.
        place_only=True: return None instead of fading objects out when there is no clear spot.
        """
        if avoid is None:
            blockers = self._blockers(target)
        else:
            blockers = list(avoid) + ([self.header] if self.header else [])
        # If the bubble does not fit as asked, a wider and flatter one often does.
        widths = [max_width] + ([w for w in (7.0, 9.0) if w > max_width] if isinstance(text, str) else [])
        b, hidden = None, []
        # 1. Beside the target, at each width.
        for w in widths:
            try:
                b = TextBubble(text, target=target, direction=direction, avoid=blockers, max_width=w)
                break
            except ValueError:
                pass
        # 2. Anywhere clear on screen, without a tail.
        if b is None and target is not None:
            for w in widths:
                try:
                    b = TextBubble(text, target=None, avoid=blockers, max_width=w)
                    break
                except ValueError:
                    pass
        # 3. Make room: a wide bubble at the bottom (or top), and whatever it would cover fades out
        #    while it is read, then comes back. The target itself is never hidden.
        if b is None and place_only:
            return None
        if b is None:
            b, hidden = self._make_room(text, target, blockers, max(widths))
        if hidden:                         # dim to nothing in place: the scene's objects stay as they are
            for m in hidden:
                m.save_state()
            self.play(*[m.animate.set_opacity(0) for m in hidden], run_time=0.4)
        self.play(b.pop_in(), run_time=0.6)
        if hold is None:
            hold = read_time(text if isinstance(text, str) else getattr(text, "tex_string", ""))
        if hold > 0:
            self.wait(hold)
        if not keep:
            self.play(b.pop_out(), run_time=0.4)
            if hidden:
                self.play(*[Restore(m) for m in hidden], run_time=0.4)
        elif hidden:
            self._gate(("kept-hid", str(text)[:40]), f"say(keep=True) found no clear spot for '{str(text)[:40]}', "
                       "so it hid what it covered and that never comes back. Clear space or drop keep=True.")
        return b

    def _make_room(self, text, target, blockers, width):
        """Last resort for say(): put the bubble in a band and return it with the blockers it covers."""
        protect = set()
        if isinstance(target, Mobject):
            protect = {id(m) for m in target.get_family()}

        def place(w, band):
            b = TextBubble(text, target=None, avoid=[], max_width=w)
            if band == "bottom":
                b.to_edge(DOWN, buff=0.3)
            else:
                top = self.header.get_bottom()[1] - 0.2 if self.header else 3.7
                b.move_to([0, top - b.height / 2, 0])
            covered = [m for m in blockers if m is not self.header and overlaps(b.box, m, pad=0.15)]
            if isinstance(target, Mobject):
                hits_target = overlaps(b.box, target, pad=0.15)
            elif target is not None:
                tp = np.array(target, dtype=float)
                hits_target = (b.box.get_left()[0] - 0.15 <= tp[0] <= b.box.get_right()[0] + 0.15
                               and b.box.get_bottom()[1] - 0.15 <= tp[1] <= b.box.get_top()[1] + 0.15)
            else:
                hits_target = False
            covered = [m for m in covered if not any(id(f) in protect for f in m.get_family())]
            return b, covered, hits_target

        best = None
        for w in (max(width, 9.0), 12.0):
            for band in ("bottom", "top"):
                b, covered, hits_target = place(w, band)
                if not hits_target and (best is None or len(covered) < len(best[1])):
                    best = (b, covered)
        if best is None:                           # the target fills the frame: bottom band anyway
            b, covered, _ = place(12.0, "bottom")
            best = (b, [m for m in covered if id(m) not in protect])
        logger.info(f"say: no clear spot for {str(text)[:40]!r}; made room by fading {len(best[1])} object(s)")
        return best

    def voice(self, text, explains=(), target=None, direction=UP, **kw):
        """`with self.voice("Spoken line.", target=thing):` around the animations it explains.
        What happens follows the brief:
          narration on  -> spoken (Kokoro, af_heart) with the line in the caption strip;
          narration off -> the same words as a bubble beside `target`, held for its reading time.
        One lesson source renders either way. `explains` is accepted for old lessons and ignored."""
        if not self.brief["narration"]:
            return _BubbleLine(self, text, target, direction)
        prof = self.brief["profile"]
        kw.setdefault("speed", prof["speed"])
        kw.setdefault("gap", prof["gap"])
        if self.brief.get("voice") and "voice" not in kw:
            kw["voice"] = self.brief["voice"]
        inner = super().voice(text, **kw)
        return _Captioned(self, inner, text)     # narration on means captions on

    def _show_caption(self, text):
        cap = wrap_text(re.sub(r"\s+", " ", text), max_width=config.frame_width - 2.0,
                        font_size=CAPTION_FONT, color=GRAY_A if self.brief["narration"] else WHITE)
        line = _LINE_WIDTH.get(("Ag height", CAPTION_FONT))
        if line is None:
            line = _LINE_WIDTH[("Ag height", CAPTION_FONT)] = Text("Ag", font_size=CAPTION_FONT).height
        if cap.height > 2.9 * line:
            self._gate(("caption", text[:40]), f"the spoken line '{text[:40]}...' needs more than 2 caption lines. "
                       "Split it into two voice() lines.")
        cap.move_to(DOWN * 3.3)
        self._caption = cap
        self.add(cap)

    def _hide_caption(self):
        if self._caption is not None:
            self.remove(self._caption)
            self._caption = None

    def tear_down(self):
        """Check the last frame, save the spoken lines' timings (for the .srt) and warn about
        animations running past their line."""
        self._check_frame()
        name = type(self).__name__
        for e in self._voice_log:
            if e["drift"] > MAX_DRIFT:
                msg = (f"{name}: the animations under '{e['text'][:40]}...' run {e['drift']:.1f}s past the "
                       "spoken line. Shorten the run_times or say more.")
                print(f"WARNING: {msg}", flush=True)
                self._part["warnings"].append(msg)
        self._part["voice"] = [{"start": e["start"], "duration": e["duration"], "text": e["text"],
                                "spoken": not e.get("silent", False),
                                "voice": e.get("voice"), "speed": e.get("speed")} for e in self._voice_log]
        self._save_part()
        super().tear_down()

    def clear_screen(self, keep=(), everything=False):
        """Fade out everything but the section label, the caption strip and `keep`.
        `everything` is accepted for old lessons and changes nothing."""
        keep = list(keep) + [m for m in (self.header, self._caption) if m is not None]
        # Everything inside a kept item is kept too: VGroup(chart, label) made just for this call is
        # not on the scene itself, but its parts are.
        kept = {id(f) for k in keep for f in (k.get_family() if hasattr(k, "get_family") else [k])}
        # A kept item that sits inside a group on the scene (FadeIn(a, b) or LaggedStart(...) can add
        # one) would fade with its group: open such groups (no points of their own) so it stays.
        opened = True
        while opened:
            opened = False
            for i, m in enumerate(self.mobjects):
                if id(m) in kept or len(m.points) or not m.submobjects:
                    continue
                if any(id(f) in kept for f in m.get_family()[1:]):
                    self.mobjects[i:i + 1] = list(m.submobjects)
                    seen = set()     # a part may also be on the scene by itself: keep its first place
                    self.mobjects[:] = [x for x in self.mobjects if not (id(x) in seen or seen.add(id(x)))]
                    opened = True
                    break
        gone = [m for m in self.mobjects if id(m) not in kept]
        # A Line or Arrow always has points of its own (a DashedLine keeps them in its dashes).
        broken = [m for m in gone if any(isinstance(p, TipableVMobject) and not isinstance(p, DashedLine)
                                         and len(p.points) == 0 for p in m.get_family())]
        for m in broken:
            # Fading it out would crash ("Arrow has no points"); take it off and report the cause.
            self._gate(("empty", _describe(m)), f"{_describe(m)} holds an Arrow or Line with no points, which crashes "
                       "a fade. It comes from TransformFromCopy(text, arrow) or (arrow, dashed line): use "
                       "FadeTransform(src.copy(), dst) instead.")
            self.remove(m)
        gone = [m for m in gone if not any(m is b for b in broken)]
        for m in gone:
            # An updater would keep resetting what the fade changes (always_redraw, a readout): stop it.
            m.clear_updaters()
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=0.5)

    def readout(self, label, value_fn, decimals=2, font_size=30, color=WHITE):
        """A live number for motion driven by values: VGroup(MathTex(label), DecimalNumber).
        The number is set from value_fn() every frame and kept just right of the label, in the same
        LaTeX type at the same size. A value that rounds to zero shows as 0.00, never -0.00.
            x_read = self.readout(r"x =", lambda: t.get_value()).next_to(ax, UP)"""
        lab = MathTex(label, font_size=font_size, color=color)
        num = DecimalNumber(0, num_decimal_places=decimals, font_size=font_size, color=color)

        def update(m):
            v = float(value_fn())
            m.set_value(0.0 if round(v, decimals) == 0 else v)
            m.next_to(lab, RIGHT, buff=0.15)

        update(num)
        num.add_updater(update)
        return VGroup(lab, num)

    # -- this section's part file -------------------------------------------------
    # media/parts/<lesson>/<Section>.json holds what one section produced: its label, its gate
    # faults, its warnings and its spoken lines' timings. Each section writes only its own part, so
    # sections can render at the same time. render_sections.py merges the parts into
    # <lesson>_layout.txt (the GATES FAILED list) and <lesson>_voice.json.
    def _parts_dir(self):
        return os.path.join("media", "parts", self.lesson)

    def _save_part(self):
        os.makedirs(self._parts_dir(), exist_ok=True)
        path = os.path.join(self._parts_dir(), type(self).__name__ + ".json")
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump(self._part, f, indent=1, ensure_ascii=False)
        os.replace(path + ".tmp", path)


class Region:
    """A rectangle of the frame (scene.area()). Splits into columns or rows by fractions."""

    def __init__(self, scene, left, right, bottom, top):
        self.scene, self.left, self.right, self.bottom, self.top = scene, left, right, bottom, top

    width = property(lambda self: self.right - self.left)
    height = property(lambda self: self.top - self.bottom)
    center = property(lambda self: np.array([(self.left + self.right) / 2, (self.bottom + self.top) / 2, 0.0]))

    def cols(self, *fracs, gap=0.3):
        """Split left to right: area().cols(0.5, 0.5) -> [left half, right half], gap between."""
        usable, out, x = self.width - gap * (len(fracs) - 1), [], self.left
        for f in fracs:
            w = usable * f / sum(fracs)
            out.append(Region(self.scene, x, x + w, self.bottom, self.top))
            x += w + gap
        return out

    def rows(self, *fracs, gap=0.2):
        """Split top to bottom: area().rows(0.6, 0.4) -> [top, bottom]."""
        usable, out, y = self.height - gap * (len(fracs) - 1), [], self.top
        for f in fracs:
            h = usable * f / sum(fracs)
            out.append(Region(self.scene, self.left, self.right, y - h, y))
            y -= h + gap
        return out

    def column(self, gap=0.25):
        return Column(self.scene, self, gap)

    def __repr__(self):
        return f"Region(x {self.left:.2f}..{self.right:.2f}, y {self.bottom:.2f}..{self.top:.2f})"


class Column:
    """Working lines stacked down a region, left-aligned, spaced by their measured heights."""

    def __init__(self, scene, region, gap=0.25):
        self.scene, self.region, self.gap, self.y = scene, region, gap, region.top

    def put(self, mob, indent=0.0, gap=None):
        """Place mob as the next line (it is not added: animate it in). Returns mob."""
        r = self.region
        mob.move_to([r.left + indent + mob.width / 2, self.y - mob.height / 2, 0])
        self.y -= mob.height + (self.gap if gap is None else gap)
        return self._inside(mob)

    def beside(self, mob, ref, buff=0.3):
        """Place mob on the same line, right of ref (a line already put). Returns mob."""
        return self._inside(mob.next_to(ref, RIGHT, buff=buff))

    def _inside(self, mob):
        r = self.region
        if mob.get_bottom()[1] < r.bottom - 1e-3:
            self.scene._gate(("column", _describe(mob)), f"the working column is full: {_describe(mob)} would end at "
                             f"y {mob.get_bottom()[1]:.2f}, below the column's bottom {r.bottom:.2f}. Dim and shrink "
                             "earlier lines, start a second column (area().cols), or clear_screen(keep=...).")
        if mob.get_right()[0] > r.right + 1e-3:
            self.scene._gate(("column-wide", _describe(mob)), f"{_describe(mob)} is wider than its column (right edge "
                             f"x {mob.get_right()[0]:.2f}, column ends at {r.right:.2f}). Shorten it or widen the column.")
        return mob

    def same_place(self, old, new):
        """new where old stands (left edge and centre height), for a line rewritten in place."""
        return new.move_to([old.get_left()[0] + new.width / 2, old.get_center()[1], 0])

    def skip(self, dy):
        self.y -= dy


class _Captioned:
    """Narration on, captions on: the spoken line also sits in a strip at the bottom of the frame."""

    def __init__(self, scene, inner, text):
        self.scene, self.inner, self.text = scene, inner, text

    def __enter__(self):
        line = self.inner.__enter__()
        self.scene._show_caption(self.text)
        return line

    def __exit__(self, *exc):
        try:
            return self.inner.__exit__(*exc)
        finally:
            self.scene._hide_caption()


class _BubbleLine:
    """Narration off: the line is a bubble beside its target, on screen while the body animates,
    then held until it has been read."""

    class _Line:
        def __init__(self, scene, duration):
            self.scene, self.start, self.duration = scene, scene.renderer.time, duration

        @property
        def elapsed(self):
            return self.scene.renderer.time - self.start

        @property
        def remaining(self):
            return max(0.0, self.duration - self.elapsed)

        def frac(self, f):
            return max(0.1, self.duration * f)

        def at(self, word):
            return 0.0

        def until(self, word):
            return 0.0

    def __init__(self, scene, text, target, direction):
        self.scene, self.text, self.target, self.direction = scene, text, target, direction

    def __enter__(self):
        sc = self.scene
        self.bubble = None
        if self.target is not None:        # beside what it explains, if there is a clear spot
            self.bubble = sc.say(self.text, target=self.target, direction=self.direction, keep=True, hold=0,
                                 max_width=6.0, place_only=True)
        if self.bubble is None:            # else in the strip kept free at the bottom
            sc._show_caption(self.text)
        self.line = self._Line(sc, read_time(self.text))
        return self.line

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None:
            return False
        sc, line = self.scene, self.line
        if line.remaining > 1e-3:
            sc.wait(line.remaining)
        if self.bubble is not None:
            sc.play(self.bubble.pop_out(), run_time=0.3)
        else:
            sc._hide_caption()
        sc._voice_log.append({"text": self.text, "spoken": self.text, "start": round(line.start, 3),
                              "duration": round(line.duration, 3), "animated": round(line.elapsed, 3),
                              "drift": 0.0, "waited": 0.0, "silent": True, "cached": True})
        return False
