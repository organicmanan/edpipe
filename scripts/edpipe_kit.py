"""edpipe lesson kit. Import with: from edpipe_kit import *"""
import inspect
import json
import os
import re
import string

from manim import *

import edpipe_fast  # noqa: F401  (speed-ups that leave the picture unchanged)
from edpipe_tex import tex_escape
from edpipe_voice import VoiceMixin
import edpipe_brief

BUBBLE_FILL = "#2b2d42"
BUBBLE_EDGE = "#8ecae6"
GIVEN, ASKED, ANSWER, WARN = BLUE, YELLOW, GREEN, RED
CHANGED = "#ff9f1c"      # kept for old lessons; steps() now boxes a change instead of recolouring it
SPOT = "#f1faee"         # the one highlight box (spot): off-white, so it never reads as a quantity
CROSS = GRAY_B           # the cross over a wrong move: neutral, never a quantity colour
Q_MIN_OPACITY = 0.3      # the question may be dimmed, not hidden
MIN_FONT = 22            # nothing on screen may end up smaller than this
NOTE_KINDS = ("answer", "cue", "mistake")


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------
PACE = 1.0       # text on screen is held for a full reading time: never time-pressure reading
MAX_BUBBLE_WORDS = 12   # on-screen prose is a label, not a paragraph: the explaining is spoken
MAX_TEXT_WORDS = 15     # a Text on screen; the question itself is exempt (mark it with self.question)
MAX_WIPES = 2           # clear_screen calls per section: the board keeps the working
MAX_DRIFT = 1.0         # seconds animations may run past the line they sit under


BUDGET_FACTOR = 1.0     # from the brief's pace: slower paces get more time per concept
HOLD = 2.0              # from the brief's pace: the silent hold after a hard result
MAX_SPOKEN_BUBBLE_WORDS = 25   # narration off: the spoken line is shown as a bubble instead
CAPTION_FONT = 24


def budget(n_new):
    """(min, max) seconds for a section that teaches n_new new concepts. Time follows difficulty,
    scaled by the pace the learner asked for (lessons/<id>_brief.json)."""
    # A slower pace allows more time but never demands it: the minimum only shrinks (fast pace).
    return round(30 * n_new * min(1.0, BUDGET_FACTOR)), round((45 + 75 * n_new) * BUDGET_FACTOR)


def set_pace(factor):
    """Scale every reading pause. Call once at the top of a lesson file, right after the imports.
    1.0 (the default) is a full first read (2.5 words a second plus a second to look)."""
    global PACE
    if not 0.3 <= factor <= 1.5:
        raise ValueError("set_pace: factor must be between 0.3 and 1.5")
    PACE = factor


def read_time(text):
    """Seconds a bubble is held: (2.5 words/s plus 1 s to look at it) times PACE, minimum 1.5 s.

    Pass the words themselves, or the object `wrap_text` returned. Never pass `some_text.text`:
    Manim strips the spaces from it, so a whole paragraph would count as one word."""
    text = getattr(text, "plain", text)
    if isinstance(text, str) and len(text) > 25 and " " not in text.strip():
        raise ValueError("read_time: this text has no spaces (did you pass `.text` of a Text object?). "
                         "Pass the original string or the wrap_text object.")
    words = len(re.sub(r"\\[a-zA-Z]+|[{}^_$]", " ", str(text)).split())
    return max(1.5, (words / 2.5 + 1.0) * PACE)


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
        budget = max_width / _PER_LETTER.get(font_size, font_size * 0.0118)
        k, used = 0, -1
        while i + k < len(words) and used + 1 + len(words[i + k]) <= budget:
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
_GREEK_CMDS = {"alpha", "beta", "gamma", "delta", "epsilon", "theta", "lambda", "mu", "rho", "sigma", "tau",
               "phi", "chi", "omega", "Gamma", "Delta", "Theta", "Lambda", "Sigma", "Phi", "Omega", "pi"}
_SIGN_CMDS = {"approx": r"\approx", "geq": r"\geq", "ge": r"\geq", "leq": r"\leq", "le": r"\leq",
              "neq": r"\neq", "sum": r"\sum", "sqrt": r"\sqrt", "infty": r"\infty", "int": r"\int",
              "binom": r"\binom", "cap": r"\cap", "cup": r"\cup", "mid": r"\mid", "in": r"\in"}
_SYMBOL_NAMES = {"^": "'small raised number' (a power)", "!": "'!' (factorial)", r"\approx": "'≈' (about)",
                 ">": "'>'", "<": "'<'", "|": "'|'", "%": "'%'"}
_ROUNDED_AFTER_EQUALS = re.compile(r"(?<![<>\\A-Za-z])=\s*(?:\\,)?\s*-?\d+\.\d{4,}")


def _symbols(tex):
    """The letters and signs in a formula that a beginner must have been told about."""
    s = re.sub(r"\\(?:text|mathrm|textbf|mathbf|textit|operatorname)\s*\{[^{}]*\}", " ", tex)
    out = set()
    for cmd in re.findall(r"\\([A-Za-z]+)", s):
        if cmd in _GREEK_CMDS:
            out.add("\\" + cmd)
        elif cmd in _SIGN_CMDS:
            out.add(_SIGN_CMDS[cmd])
    s = re.sub(r"\\[A-Za-z]+|\\.", " ", s)
    out.update(re.findall(r"[A-Za-z]", s))
    out.update(c for c in "^!><|%" if c in s)
    return out


def _explains(term):
    """What a define() term covers: the symbols inside its $...$ parts, plus signs named in words."""
    out = set()
    for part in re.findall(r"\$([^$]*)\$", term):
        out |= _symbols(part)
    low = term.lower()
    for word, sym in [("power", "^"), ("factorial", "!"), ("!", "!"), ("≈", r"\approx"), ("wavy", r"\approx"),
                      (">", ">"), ("<", "<"), ("≥", r"\geq"), ("≤", r"\leq"), ("≠", r"\neq"), ("|", "|"),
                      ("%", "%"), ("per cent", "%"), ("percent", "%"), ("square root", r"\sqrt"), ("√", r"\sqrt")]:
        if word in low:
            out.add(sym)
    return out


# Text kinds checked by the text-overlap gate, and the clear gap two of them must keep.
_TEXT_TYPES = (Text, MarkupText, MathTex, Tex, SingleStringMathTex)
MIN_TEXT_GAP = 0.05


def overlaps(a, b, pad=0.1):
    """True if the bounding boxes of mobjects a and b overlap (with padding)."""
    return not (a.get_right()[0] + pad < b.get_left()[0] or b.get_right()[0] + pad < a.get_left()[0]
                or a.get_top()[1] + pad < b.get_bottom()[1] or b.get_top()[1] + pad < a.get_bottom()[1])


def assert_no_overlaps(*mobs, names=None):
    """Raise if any two of the given mobjects overlap. Call after building a layout."""
    n = names or [f"#{k}" for k in range(len(mobs))]
    for i in range(len(mobs)):
        for j in range(i + 1, len(mobs)):
            if overlaps(mobs[i], mobs[j], pad=0):
                raise ValueError(f"Layout overlap: {n[i]} and {n[j]}")


def _describe(m):
    s = getattr(m, "tex_string", None) or getattr(m, "text", None) or ""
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
      SECTION = "What a probability is"   -> small grey label, top-left
      LESSON  = "t15_q1"                  -> only if the notes file should not be named after the .py file
    """
    LESSON = None
    SECTION = ""
    NEW = None   # the new concepts this section teaches, e.g. ["two-step chance", "P squared"]; [] for none
    CAMERA_REASON = ""   # a MovingCameraScene lesson must say why the camera moves (the default is: it doesn't)

    @property
    def lesson(self):
        if self.LESSON:
            return self.LESSON
        try:
            return os.path.splitext(os.path.basename(inspect.getfile(type(self))))[0]
        except (TypeError, OSError):
            return "lesson"

    def known(self, *symbols):
        """Mark symbols as already explained without a define() bubble.

        Latin letters never need it: they are known from the start. Use it only when the bubble on
        screen explains a Greek letter or sign in words without a define() call. Everything else
        goes through define().
        """
        self._known.update(symbols)

    def setup(self):
        self.header = None
        self._flagged = set()
        # Symbols explained so far: by this section, and by every section before it in viewing order.
        # Sections render in parallel, one process each, so a section never reads the symbols an
        # earlier section defined. Such a symbol is flagged here and dropped again when
        # render_sections.py merges the parts in viewing order.
        # Latin letters are school maths and are named in words when they first appear. Greek
        # letters and signs (^ ! | and the like) still need a define() the moment they show up.
        self._known = set(string.ascii_letters)
        self._wipes = 0
        self._used = set()       # which of wrong() / check() / hold() this section has called
        self._spot = None        # the one highlight box on screen, moved by spot()
        self._q_seen = False     # the question has been on screen
        self._q_done = False     # a full-screen card (remember, method, recap) has replaced the board
        global PACE, BUDGET_FACTOR, HOLD
        try:
            self.brief = edpipe_brief.load(inspect.getfile(type(self)))
        except (TypeError, OSError):
            self.brief = edpipe_brief.load("lesson.py")
        prof = self.brief["profile"]
        PACE, BUDGET_FACTOR, HOLD = prof["read"], prof["budget"], prof.get("hold", 2.0)
        self._caption = None
        self._part = {"notes": [], "explains": [], "gates": [], "section": self.SECTION}
        self._save_part()
        if self.SECTION:
            self.header = Text(self.SECTION, font_size=24, color=GRAY_B).to_corner(UL, buff=0.3)
            self.add(self.header)

    # -- frame guard --------------------------------------------------------
    def add(self, *mobjects):
        if not getattr(self, "_q_seen", True) and any(getattr(p, "edpipe_question", False) for m in mobjects for p in m.get_family()):
            self._q_seen = True
        return super().add(*mobjects)

    def wait(self, *args, **kwargs):
        self._check_frame()
        super().wait(*args, **kwargs)

    def _check_frame(self):
        """Every held frame is checked: anything past the frame edge is logged for the build to report."""
        hw, hh = config.frame_width / 2 + 0.02, config.frame_height / 2 + 0.02
        for m in self.mobjects:
            if m is self.header or len(m.get_all_points()) == 0:
                continue
            fault = None
            if (m.get_left()[0] < -hw or m.get_right()[0] > hw
                    or m.get_bottom()[1] < -hh or m.get_top()[1] > hh):
                fault = "is cut off by the frame edge"
            elif self.header is not None and overlaps(m, self.header, pad=0):
                fault = "covers the section label (keep the top 0.8 units free)"
            elif (self._caption is not None and m is not self._caption
                  and any(len(p.points) and overlaps(p, self._caption, pad=0.05) for p in m.get_family())):
                fault = "runs into the caption strip (keep content above y = -2.85)"
            if fault:
                key = _describe(m)
                if key not in self._flagged:
                    self._flagged.add(key)
                    msg = f"{type(self).__name__} at {self.renderer.time:.1f}s: {key} {fault}"
                    logger.warning(msg)
                    self._part["gates"].append({"msg": msg})
                    self._save_part()
        self._check_bubbles()
        self._check_text_overlap()
        self._check_teaching()
        self._check_question()

    def _check_question(self):
        """The goal stays on screen: once the question is shown it may be dimmed, never removed,
        until a full-screen card (remember, method, recap) takes over the board."""
        qs = [p for m in self.mobjects for p in m.family_members_with_points()
              if getattr(p, "edpipe_question", False)]
        if not qs:
            if self._q_seen and not self._q_done:
                self._gate(("question-gone",), "the question left the screen. Keep it up (dim it with "
                           "set_opacity(0.45) if it is in the way) so the viewer always sees what is being asked.")
            return
        self._q_seen = True
        if not self._q_done and max(max(p.get_fill_opacity(), p.get_stroke_opacity()) for p in qs) < Q_MIN_OPACITY:
            self._gate(("question-hidden",), f"the question is faded below {Q_MIN_OPACITY} opacity. Dim it "
                       "(0.45), do not hide it.")

    def _check_bubbles(self):
        """A bubble's box must not cover anything visible: what the body drew after the bubble popped
        in can end up underneath it, which the text gap check does not see (box, not glyphs)."""
        frame_area = config.frame_width * config.frame_height
        bubbles = [m for m in self.mobjects if isinstance(m, TextBubble)]
        for b in bubbles:
            box = getattr(b, "box", b)
            for m in self.mobjects:
                if m is b or m is self.header or isinstance(m, TextBubble):
                    continue
                for p in m.family_members_with_points():
                    if (p.width * p.height > 0.35 * frame_area
                            or max(p.get_fill_opacity(), p.get_stroke_opacity()) < 0.05):
                        continue
                    if overlaps(box, p, pad=0.02):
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
            is_text = isinstance(m, _TEXT_TYPES)
            in_bubble = in_bubble or isinstance(m, TextBubble)   # say() already counts a bubble's words
            # A MathTex holds no points itself: its glyphs do, so read the opacity from them.
            if (isinstance(m, (Text, MarkupText)) and not inside_text and not in_bubble
                    and not getattr(m, "edpipe_question", False)
                    and len(m.original_text.split()) > MAX_TEXT_WORDS):
                self._gate(("prose", m.original_text[:40]), f"the text '{m.original_text[:40]}...' has "
                           f"{len(m.original_text.split())} words on screen (max {MAX_TEXT_WORDS}). Say it, label it "
                           "in a few words, or mark the question statement with self.question(...).")
            if is_text and not inside_text and any(
                    s.get_fill_opacity() > 0.05 or s.get_stroke_opacity() > 0.05
                    for s in m.family_members_with_points()):
                units.append(m)
            for s in m.submobjects:
                visit(s, inside_text or is_text, in_bubble)

        for m in self.mobjects:
            if m is not self.header:
                visit(m, False)
        for i in range(len(units)):
            for j in range(i + 1, len(units)):
                a, b = units[i], units[j]
                if overlaps(a, b, pad=MIN_TEXT_GAP):
                    da, db = _describe(a), _describe(b)
                    self._gate(("overlap", da, db), f"{da} touches or overlaps {db}. Text must keep a clear gap from other text: "
                               "move one, or for a Matrix with fractions use v_buff=1.4 or more.")

    def _gate(self, key, problem):
        if key not in self._flagged:
            self._flagged.add(key)
            msg = f"{type(self).__name__} at {self.renderer.time:.1f}s: {problem}"
            if key[0] == "symbol":      # an earlier section may define it: the merge decides
                self._part["gates"].append({"msg": msg, "symbol": key[1]})
            else:
                logger.warning(msg)
                self._part["gates"].append({"msg": msg})
            self._save_part()

    def _check_teaching(self):
        """Two teaching rules a machine can hold: no symbol before its define(), no '=' on a rounded value."""
        for top in self.mobjects:
            for m in top.get_family():
                if type(m) is not MathTex:
                    continue
                tex = m.tex_string
                for sym in sorted(_symbols(tex) - self._known):
                    self._gate(("symbol", sym), f"the symbol {_SYMBOL_NAMES.get(sym, sym)} is on screen in "
                               f"'{tex[:50]}' before any define() explains it. Define it the moment it appears.")
                if _ROUNDED_AFTER_EQUALS.search(tex):
                    self._gate(("rounded", tex), f"'{tex[:60]}' puts '=' before a long decimal. If the value is "
                               r"rounded write \approx; if it is exact, show it as a fraction.")

    def _area(self):
        """(centre_y, width, height) of the space below the section label (and above the captions)."""
        top = self.header.get_bottom()[1] - 0.25 if self.header else 3.7
        # The bottom strip is kept free for captions (narration on) or for the lines (narration off).
        bottom = -2.85 if (self.brief["captions"] or not self.brief["narration"]) else -3.7
        return (top + bottom) / 2, config.frame_width - 1.2, top - bottom

    def _fit(self, grp, smallest_font, what):
        """Scale grp to fit below the section label. Refuse to shrink text under MIN_FONT."""
        cy, w, h = self._area()
        s = min(1.0, w / grp.width, h / grp.height)
        if smallest_font * s < MIN_FONT:
            self._gate(("fit", what, round(grp.height, 1)), f"{what}: too much for one screen (text would shrink to "
                       f"{smallest_font * s:.0f}, minimum {MIN_FONT}). Split it into two.")
        grp.scale(s).move_to([0, cy, 0])
        return s

    # -- explanation --------------------------------------------------------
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
            max_words=None, place_only=False):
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
        if isinstance(text, str):
            words = len(re.sub(r"\$[^$]*\$", " x ", text).split())
            limit = max_words or MAX_BUBBLE_WORDS
            if words > limit:
                self._gate(("long", text[:40]), f"the bubble '{text[:40]}...' holds {words} words. "
                           f"One bubble is one thought, {limit} words at most: split it.")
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

    def define(self, term, meaning, target=None, **say_kwargs):
        """Say '<term> means <meaning>' and list it under 'Symbols and words' on the revision sheet.

        Use it the first time any symbol or technical word appears.
        """
        self._note("term", {"term": term, "meaning": meaning})
        self._known |= _explains(term)
        stop = "" if meaning.rstrip()[-1:] in ".!?" else "."
        return self.say(f"{term} means {meaning}{stop}", target=target, **say_kwargs)

    def voice(self, text, explains=(), target=None, direction=UP, **kw):
        r"""`with self.voice("Spoken line.", explains=[r"\mu"], target=thing):` around the animations
        it explains. What happens follows the brief:
          narration on  -> spoken (Kokoro) at the brief's pace, with a caption strip if captions are on;
          narration off -> the same words as a bubble beside `target`, held for its reading time.
        One lesson source renders either way. explains: symbols this line teaches (symbol gate)."""
        if explains:
            self.known(*explains)
            self._part["explains"] = sorted(set(self._part["explains"]) | set(explains))
        if not self.brief["narration"]:
            return _BubbleLine(self, text, target, direction)
        prof = self.brief["profile"]
        kw.setdefault("speed", prof["speed"])
        kw.setdefault("gap", prof["gap"])
        if self.brief.get("voice") and "voice" not in kw:
            kw["voice"] = self.brief["voice"]
        inner = super().voice(text, **kw)
        return _Captioned(self, inner, text) if self.brief["captions"] else inner

    def _show_caption(self, text):
        cap = wrap_text(re.sub(r"\s+", " ", text), max_width=config.frame_width - 2.0,
                        font_size=CAPTION_FONT, color=GRAY_A if self.brief["narration"] else WHITE)
        line = Text("Ag", font_size=CAPTION_FONT).height
        if cap.height > 2.9 * line:
            self._gate(("caption", text[:40]), f"the spoken line '{text[:40]}...' needs more than 2 caption lines. "
                       "Split it into two voice() lines.")
        cap.move_to(DOWN * 3.3)
        for m in cap.get_family():
            m.edpipe_question = True       # exempt from the prose limit, still checked for overlap
        self._caption = cap
        self.add(cap)

    def _hide_caption(self):
        if self._caption is not None:
            self.remove(self._caption)
            self._caption = None

    def question(self, mob):
        """Mark a Text/VGroup as the question statement: exempt from the on-screen word limit."""
        for m in mob.get_family():
            m.edpipe_question = True
        return mob

    # -- the visual grammar (references/manim.md §0) ---------------------------------
    def carry(self, src, dst, color=None, **kw):
        """A number is born from the picture: a copy of src flies into dst. Returns the animation,
        so the equation and the picture change in the same play().

        dst takes the quantity's colour: `color`, or src's own fill colour when every filled part of
        src has the same one (three red balls -> a red 3; a mixed bag -> the count stays white).
        """
        if color is None:
            fills = {p.get_fill_color().to_hex().lower() for p in src.family_members_with_points()
                     if p.get_fill_opacity() > 0.5}
            color = fills.pop() if len(fills) == 1 else None
        if color is not None:
            dst.set_color(color)
        return TransformFromCopy(src, dst, **kw)

    def spot(self, mob=None, **kw):
        """The one highlight: a box that slides from what it marked to `mob`. spot() with no mob
        removes it. Use it instead of recolouring: colour belongs to the quantities.
        Returns the animation."""
        if mob is None:
            old, self._spot = self._spot, None
            return FadeOut(old, **kw) if old is not None else Wait(0.01)
        box = SurroundingRectangle(mob, color=SPOT, buff=0.08, stroke_width=3, corner_radius=0.05)
        if box.height < 0.45:      # a minus sign or a dot still gets a box you can see
            box.stretch_to_fit_height(0.45)
        if box.width < 0.45:
            box.stretch_to_fit_width(0.45)
        if self._spot is None:
            self._spot = box
            return Create(box, **kw)
        return Transform(self._spot, box, **kw)

    def wrong(self, mob, mistake=None, **kw):
        """The tempting wrong move, shown failing: a grey cross over it and it dims. Show the
        reason it fails ON THE PICTURE in the same voice line. `mistake` (plain words, may hold
        $maths$) goes on the revision sheet as a trap. Returns the animation."""
        self._used.add("wrong")
        if mistake:
            self.note("mistake", mistake)
        cross = Cross(mob, stroke_color=CROSS, stroke_width=5, scale_factor=1.05)
        mob.edpipe_cross = cross
        return AnimationGroup(mob.animate.set_opacity(0.35), Create(cross), **kw)

    def check(self, mob, direction=RIGHT, **kw):
        """The answer checked against the picture: a tick beside the place where it was confirmed.
        Put the answer back on the picture first (carry it there), then tick. Returns the animation."""
        self._used.add("check")
        tick = MathTex(r"\checkmark", color=ANSWER, font_size=44).next_to(mob, direction, buff=0.15)
        mob.edpipe_tick = tick
        return Write(tick, **kw)

    def hold(self, seconds=None):
        """Silence after a hard result: the viewer looks at it. Call it outside any voice() block."""
        self._used.add("hold")
        self.wait(HOLD if seconds is None else seconds)

    def tear_down(self):
        """Section-level gates: time follows difficulty; the board keeps the working."""
        name = type(self).__name__
        if self.NEW is None:
            self._gate(("budget", "undeclared"), f"{name} does not declare NEW (the new concepts it teaches). "
                       "Set NEW = [...] on the class, [] for a pure computation or lookup.")
        else:
            lo, hi = budget(len(self.NEW))
            t = self.renderer.time
            if t > hi:
                self._gate(("budget", "long"), f"{name} runs {t:.0f}s for {len(self.NEW)} new concept(s): over its "
                           f"{hi}s budget. Cut what the viewer already knows; easy steps go fast.")
            elif t < lo:
                self._gate(("budget", "short"), f"{name} runs {t:.0f}s for {len(self.NEW)} new concept(s): under "
                           f"{lo}s. A new idea needs several small visual steps, not one bubble.")
        for e in self._voice_log:
            if e["drift"] > MAX_DRIFT:
                self._gate(("drift", e["text"][:40]), f"{name}: the animations under '{e['text'][:40]}...' run "
                           f"{e['drift']:.1f}s past the spoken line. Shorten the run_times or say more.")
        # Beats and transcript for the review loop (scripts/frames.py --beats, references/review.md).
        self._part["voice"] = [{"start": e["start"], "duration": e["duration"], "text": e["text"],
                                "spoken": not e.get("silent", False)} for e in self._voice_log]
        self._save_part()
        if self.NEW:
            missing = [h for h in ("wrong", "check", "hold") if h not in self._used]
            if missing:
                self._gate(("grammar", *missing), f"{name} teaches something new but never calls "
                           f"{', '.join(m + '()' for m in missing)}. A new idea needs the tempting wrong move "
                           "shown failing (wrong), the answer checked on the picture (check) and a silent "
                           "hold after the hard result (hold). See references/storyboard.md.")
        if isinstance(self, MovingCameraScene) and not self.CAMERA_REASON:
            self._gate(("camera",), f"{name} is a MovingCameraScene without CAMERA_REASON. Keep the camera "
                       "still and move the picture, or say why the camera has to move.")
        if self._wipes > MAX_WIPES:
            self._gate(("wipes",), f"{name} clears the screen {self._wipes} times (max {MAX_WIPES}). Keep the working "
                       "on the board; transform the picture into the next step instead of wiping it.")
        super().tear_down()

    def clear_screen(self, keep=(), everything=False):
        """Fade out the board. The question stays (the goal stays on screen) unless everything=True."""
        self._wipes += 1
        keep = list(keep) + ([self.header] if self.header else [])
        gone = [m for m in self.mobjects if not any(m is k for k in keep)
                and (everything or not getattr(m, "edpipe_question", False))]
        if everything:
            self._q_done = True
            self._spot = None
        elif self._spot is not None and any(self._spot is m for m in gone):
            self._spot = None
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=0.5)

    # -- equations ------------------------------------------------------------
    def steps(self, lines, why, pos=None, font_size=44, keep_all=False, colors=None):
        """Algebra chain written downwards, one line per step, so before and after are seen together.

        For each step: the new line grows out of the old one (matching parts glide down, the spot box
        marks what changed), a bubble pointing at it says what was done and why, then the old line dims.
        colors: {tex part: colour} for the lesson's quantities, e.g. {"R": BLUE}: a quantity keeps its
        colour in every line (colour means "which quantity", never "what just happened").

        lines: list of lists of tex parts (split so matching pieces glide), e.g.
               [[r"2x", "+", "3", "=", "11"], [r"2x", "=", "11", "-", "3"]]
        why:   one string per step, so len(why) == len(lines) - 1
        pos:   where the first line goes (default: upper middle)
        Returns the final MathTex. Earlier lines fade out unless keep_all=True.
        """
        if len(lines) < 2 or len(why) != len(lines) - 1:
            raise ValueError(f"steps: {len(lines)} lines need {len(lines) - 1} reasons, got {len(why)}")
        made = []
        for parts in lines:
            m = MathTex(*parts, font_size=font_size)
            for tex, col in (colors or {}).items():
                for p in m:
                    if p.tex_string.strip() == tex:
                        p.set_color(col)
            if m.width > 12.5:
                if font_size * 12.5 / m.width < MIN_FONT:
                    self._gate(("steps-long", " ".join(parts)[:40]),
                               f"steps: line too long to read, split it: {' '.join(parts)[:80]}")
                m.scale_to_fit_width(12.5)
            made.append(m)

        def eq_x(m):
            for p in m:
                if getattr(p, "tex_string", "").strip() in ("=", r"\approx"):
                    return p.get_center()[0]

        cur = made[0].move_to(pos if pos is not None else UP * 2.2)
        self.play(Write(cur))
        self.wait(1)
        stack = [cur]
        for nxt, reason in zip(made[1:], why):
            nxt.next_to(cur, DOWN, buff=0.4)
            a, b = eq_x(cur), eq_x(nxt)
            if a is not None and b is not None:           # line the equals signs up
                dx = a - b
                if abs(nxt.get_center()[0] + dx) + nxt.width / 2 < 6.6:
                    nxt.shift(RIGHT * dx)
            while nxt.get_bottom()[1] < -1.5 and len(stack) > 1:   # keep room for the bubble
                old = stack.pop(0)
                dy = old.get_top()[1] - stack[0].get_top()[1]
                moving = stack + ([self._spot] if self._spot is not None else [])
                self.play(FadeOut(old), *[m.animate.shift(UP * dy) for m in moving], run_time=0.5)
                nxt.shift(UP * dy)
            seen = {p.tex_string for p in cur}
            idx = [i for i, p in enumerate(nxt) if p.tex_string not in seen]
            # The line is written first, so the reason always points at something that is there.
            self.play(TransformMatchingTex(cur.copy(), nxt), run_time=1.2)
            if idx:   # one box: round the changed run, or the whole line if the changes are apart
                run = idx == list(range(idx[0], idx[-1] + 1))
                self.play(self.spot(VGroup(*[nxt[i] for i in idx]) if run else nxt), run_time=0.4)
            elif self._spot is not None:
                self.play(self.spot(), run_time=0.3)
            self.say(reason, target=nxt, direction=DOWN)
            self.play(cur.animate.set_opacity(0.4), run_time=0.5)
            stack.append(nxt)
            cur = nxt
        self.wait(1)
        gone = stack[:-1] if not keep_all else []
        if self._spot is not None:
            gone.append(self._spot)
            self._spot = None
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=0.5)
        return cur

    def remember(self, line_tex, meaning):
        """Boxed memory hook: one formula + its plain meaning. Saved for recap() and the revision sheet.

        line_tex is maths mode; wrap any words in \\text{...}.
        """
        self.clear_screen(everything=True)
        self._note("remember", {"tex": line_tex, "meaning": meaning})
        tag = Text("REMEMBER", font_size=34, color=ANSWER, weight=BOLD)
        f = MathTex(line_tex, font_size=48)
        if f.width > 11:
            if 48 * 11 / f.width < MIN_FONT:
                self._gate(("remember-long", line_tex[:40]),
                           f"remember: formula too long for one hook, split it into two: {line_tex[:60]}")
            f.scale_to_fit_width(11)
        m = wrap_text(meaning, max_width=10, font_size=30)
        grp = VGroup(tag, f, m).arrange(DOWN, buff=0.5)
        box = SurroundingRectangle(grp, color=ANSWER, buff=0.35, corner_radius=0.15)
        self._fit(VGroup(grp, box), 30, "remember")
        self.play(FadeIn(tag), Write(f), FadeIn(m), Create(box))
        self.wait(read_time(meaning) + 2)
        self.clear_screen()

    def recap(self, title="REMEMBER"):
        """Show every remember() hook of the lesson again, two to a screen. Use in the last section."""
        # Reads the other sections' parts, so render_sections.py runs a section that calls recap()
        # only after every other section has finished.
        data = self._load_parts()
        hooks = [p for scene in sorted(data) for k, p in data[scene] if k == "remember"]
        if not hooks:
            raise ValueError("recap: no remember() hooks found. Render the earlier sections first.")
        for i in range(0, len(hooks), 2):
            self.clear_screen(everything=True)
            tag = Text(title, font_size=34, color=ANSWER, weight=BOLD)
            rows = VGroup()
            for h in hooks[i:i + 2]:
                f = MathTex(h["tex"], font_size=44)
                if f.width > 11:
                    f.scale_to_fit_width(11)
                rows.add(VGroup(f, wrap_text(h["meaning"], max_width=10.5, font_size=28, color=GRAY_A))
                         .arrange(DOWN, buff=0.25))
            rows.arrange(DOWN, buff=0.7)
            self._fit(VGroup(tag, rows).arrange(DOWN, buff=0.6), 28, "recap")
            self.play(FadeIn(tag))
            for row, h in zip(rows, hooks[i:i + 2]):
                self.play(FadeIn(row, shift=UP * 0.2), run_time=0.5)
                self.wait(read_time(h["meaning"]) + 1)
            self.wait(2)
        self.clear_screen()

    def method(self, title, steps):
        """Numbered general method, saved to the revision sheet. steps: list of short strings."""
        self.clear_screen(everything=True)
        self._note("method", {"title": title, "steps": list(steps)})
        t = Text(title, font_size=34, color=ASKED)
        items = VGroup(*[wrap_text(f"{i}. {s}", max_width=11.5, font_size=28) for i, s in enumerate(steps, 1)])
        items.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self._fit(VGroup(t, items).arrange(DOWN, buff=0.5), 28, "method")
        self.play(FadeIn(t))
        for it, s in zip(items, steps):
            self.play(FadeIn(it, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(read_time(s))
        self.wait(2)
        self.clear_screen()

    def note(self, kind, text):
        """Save a line for the notes gate and the revision sheet. kind: "answer" (a final answer),
        "cue" (how to recognise the question type) or "mistake" (a trap). Text may hold $maths$."""
        if kind not in NOTE_KINDS:
            raise ValueError(f"note: kind must be one of {NOTE_KINDS}, got {kind!r}")
        tex_escape(text)   # fail now, not when the sheet is built
        self._note(kind, text)

    # -- this section's part file -------------------------------------------------
    # media/parts/<lesson>/<Section>.json holds what one section produced: its revision notes, the
    # symbols its define() calls explain, and its gate faults. Each section writes only its own
    # part, so sections can render at the same time. render_sections.py merges the parts into
    # <lesson>_notes.json and <lesson>_layout.txt.
    def _parts_dir(self):
        return os.path.join("media", "parts", self.lesson)

    def _save_part(self):
        os.makedirs(self._parts_dir(), exist_ok=True)
        path = os.path.join(self._parts_dir(), type(self).__name__ + ".json")
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump(self._part, f, indent=1, ensure_ascii=False)
        os.replace(path + ".tmp", path)

    def _load_parts(self):
        """Notes of every other section that has a part: {section: [[kind, payload], ...]}."""
        out = {}
        if os.path.isdir(self._parts_dir()):
            for name in sorted(os.listdir(self._parts_dir())):
                if name.endswith(".json") and name[:-5] != type(self).__name__:
                    with open(os.path.join(self._parts_dir(), name), encoding="utf-8") as f:
                        out[name[:-5]] = json.load(f)["notes"]
        return out

    def _note(self, kind, payload):
        if [kind, payload] not in self._part["notes"]:
            self._part["notes"].append([kind, payload])
            if kind == "term":
                self._part["explains"] = sorted(set(self._part["explains"]) | _explains(payload["term"]))
            self._save_part()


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
                                 max_words=MAX_SPOKEN_BUBBLE_WORDS, max_width=6.0, place_only=True)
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
