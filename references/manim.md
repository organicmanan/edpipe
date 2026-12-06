# edpipe reference: teaching rules, lesson toolkit, Manim notes

Verified against **Manim Community v0.22.1**. `examples/two_red_balls.py` (a full lesson) and every
pattern in §9 (`examples/reference_examples.py`) render without errors. Copy from them instead of
writing from memory.

**Manim Community (`from manim import *`) is not 3Blue1Brown's `manimlib`.**
Tutorials with `ShowCreation`, `TextMobject`, `TexMobject`, `GraphScene`,
`self.camera_frame` or `CONFIG = {...}` dicts are for the old library and fail here.

---

## 0. Video rules (the user's own instructions override these)

**The bar.** After one viewing a beginner can solve unseen variants of every question on the sheet,
and it took no longer than studying a good written answer. That is tested (`references/benchmark.md`).
The style comes from 3Blue1Brown and Khan Academy, and from the multimedia-learning research behind them.

### 0a. What goes in a video
1. **The question first.** Every question section opens with the question on screen within 5 s.
   No teaser, no puzzle whose answer is held back, no intro, logo or title card.
2. **Narrated.** The explaining is spoken (`with self.voice("...")`, offline Kokoro TTS). The screen
   carries the picture, the maths and short labels (12 words a bubble, 15 a Text; the question
   statement is exempt via `self.question(...)`). Never print what is being said.
3. **Every question solved, time by difficulty.** Each section declares `NEW = [...]`, the new
   concepts it teaches. Budget: at most 45 + 75·n seconds, at least 30·n. A lookup is under 45 s;
   a question that introduces six ideas gets minutes, built from many small visual steps.
4. **720p** (`-qm`) unless the user names another quality. `-ql` is for drafts.

### 0b. How to teach so it clicks (the visual style)
- **Draw the actual problem, not something it resembles.** The chain, the circuit, the charges,
  the matrix, the dice. An everyday analogy only when the sheet uses one or a hard step truly
  needs it, then shown once, mapped part by part, with where it breaks, and dropped.
- **The picture becomes the next step.** Transform, do not wipe: counted objects turn into the
  numbers, the circuit turns into its small-signal model, the area turns into the formula.
  `clear_screen` at most twice per section (a gate). The board keeps the working: earlier lines
  stay visible, dimmed, so the viewer can glance back.
- **Every number comes out of the picture.** A count, a length, a current is born from the thing
  it counts: `self.play(self.carry(three_red_balls, eq[2][0]))` flies a copy of the balls into the
  3. A number that fades in from nowhere is a number the viewer has to take on trust.
- **Numbers first, then the letters replace the numbers in place.** Work the case with the
  question's own numbers. Then each number turns into its symbol where it stands (or straight
  underneath it, `TransformFromCopy(eq[i], rule[i])`), so the viewer sees which letter is which
  number. No second, separate symbolic derivation. A definition comes after the viewer has seen
  why it is needed.
- **One colour per quantity.** A quantity has one colour in the picture and in every equation, all
  lesson long (red balls and every count of red balls: red). Colour never means "look here" or
  "this just changed": that is the spot box (`spot`), a dim, or position. A count of a mixed set
  stays white. `carry` hands the colour over for you.
- **One picture, fixed zones.** Decide where things live before the first frame (the bag left, the
  working right, the question on top) and keep them there. A new step goes into its zone; nothing
  jumps around.
- **The question stays on screen.** Dim it (`set_opacity(0.45)`) when the working needs the eye,
  never remove it (a gate) until a full-screen card (`remember`, `method`, `recap`).
- **Equation and picture change in the same beat.** When the bag loses a ball, the fraction
  changes in the same `play`. The viewer should never have to match them up later.
- **Labels on the thing, at the moment it matters.** Not a glossary box up front.
- **Motion only where change is the idea:** a distribution settling, current dots moving at a speed
  proportional to the current, a grid transforming, a load line sliding. Algebra sits still. The
  camera does not move: move the picture instead (a `MovingCameraScene` needs `CAMERA_REASON`).
- **One focus at a time.** Dim the rest (`set_opacity(0.3)`), park what is done at the side, box
  what matters. One highlight box at a time: `spot(mob)` slides it from the last thing to the next.
- **The hard step gets real time** (`references/storyboard.md`, "The hard step"): a reduced case
  first, then many one-change beats; the **tempting wrong move, named and shown failing on the
  picture** (`wrong`); the answer **put back on the picture as a check** (`check`); then **a silent
  hold** (`hold`) before moving on. A section with `NEW` must call `check` and `hold`, and `wrong` unless it sets `NO_WRONG = "..."` (a gate).
- **End by reading the result in words, on the board** ("so the second pick is counted in the
  changed bag"), pointing at the line it reads.
- **Easy goes fast.** Do not explain what the viewer already knows. A routine step is written and passed.
- **Predict, then reveal**, at most once per section, on the step that matters ("which is bigger?").
- **Every step has a reason**, spoken; a settled line on screen is always a true statement.
- **`≈` for every rounded value**, `=` only for exact ones.

### 0c. Hard boundaries (no exceptions)
1. **Data comes only from the user's source.** If the source is unclear, ask.
2. **A solution script comes first:** `<id>_solution.py` computes every answer exactly (and every
   physical quantity the picture shows: currents, voltages, field samples, operating points) and
   `assert`s it against the official answer when there is one.
3. **The lesson imports its numbers from that script.** No number is typed by hand into a scene;
   computed values drive the animation (dot speed, colours, positions).
4. If a computed answer disagrees with the official one, check it a second way and tell the user.
5. **Fix root causes.** Never hide objects or shrink text below 22 to dodge a gate.

### 0d. Lesson toolkit (`scripts/edpipe_kit.py`): mechanics, not a shape to fill
The kit gives layout checks, bubbles that keep clear of everything, the voice, and section saving.
`define`, `steps`, `remember`, `method`, `note`, `recap`, `carry` and `spot` are optional helpers.
A section with `NEW` must call `check` and `hold`, and `wrong` unless the class sets `NO_WRONG = "<why no learner would be tempted>"` (a gate); nothing else is required.
Most of a lesson is raw Manim plus helpers you write for this video (see the `examples/`).
A lesson is `lessons/<id>.py` plus `lessons/<id>_solution.py`. See `examples/two_red_balls.py`.
```python
from edpipe_kit import *
from two_red_balls_solution import ans, f1, f2, tex      # every number comes from here

class S02_Chance(LessonScene):
    SECTION = "What a chance is"                 # small grey label, top-left
    NEW = []                                     # the concepts it teaches; [] for none
    def construct(self):
        balls = ...                              # the picture first
        self.play(FadeIn(balls))
        self.say("3 of the 5 balls are red.", target=balls, direction=DOWN)
        eq = MathTex(r"P(\text{red})", "=", r"\frac{3}{5}").move_to(DOWN * 2)
        self.play(FadeIn(eq[0], eq[1], eq[2][1]),          # the numbers come out of the balls:
                  self.carry(balls[:3], eq[2][0]),         # 3 red balls -> a red 3
                  self.carry(balls, eq[2][2]))             # all 5 balls -> a white 5
        self.define(r"$P(\text{red})$", "the probability, or chance, that the ball is red", target=eq[0])
        self.remember(r"P(\text{something}) = \frac{\text{ways it can happen}}{\text{all equally likely ways}}",
                      "Count the ways you want. Divide by all the ways.")
```
| Helper | What it does |
|---|---|
| `say(text, target=None, direction=UP, keep=False, max_width=5.0, hold=None, avoid=None)` | Bubble with a tail pointing at `target`, held for its reading time, then removed (`keep=True` leaves it and returns it). It keeps clear of **everything on screen** by itself; if the asked side is taken it tries the other sides, further away, then a wider bubble, and raises if nothing fits. `avoid=[...]` replaces the automatic list. `hold` sets the seconds yourself. |
| `define(term, meaning, target=None, **say_options)` | `say("<term> means <meaning>")` and adds the pair to "Symbols and words" on the revision sheet. Use it for every symbol and technical word, once, at first use. |
| `steps(lines, why, pos=None, font_size=44, keep_all=False, colors=None)` | A derivation written downwards. `lines` is a list of lists of TeX parts; `why` has one reason per step (`len(lines) - 1`, checked). For each step the new line grows out of the old one with the `=` signs lined up, the spot box marks the changed parts, a bubble pointing at it gives the reason, then the old line dims. `colors={"R": BLUE}` keeps each quantity's colour in every line. Long chains scroll up. Returns the last line. |
| `carry(src, dst, color=None)` | Returns `TransformFromCopy(src, dst)` (a `FadeTransform` of a copy when either is an Arrow or Line) and gives `dst` the quantity's colour (`color`, or `src`'s fill when all of it is one colour). Play it with the rest of the beat. |
| `spot(mob)` / `spot()` | The one highlight box: created on the first call, slides to `mob` on the next, removed by `spot()`. Returns the animation. |
| `wrong(mob, mistake=None)` | The tempting wrong move: grey cross, dimmed to 0.35. `mistake` goes on the revision sheet as a trap. Show why it fails on the picture in the same voice line. The cross is `mob.edpipe_cross`. Returns the animation. |
| `check(mob, direction=RIGHT)` | A green tick beside `mob`, the place on the picture where the answer was confirmed. Returns the animation. |
| `hold(seconds=None)` | Silence after a hard result, as long as the brief's pace says (1–2.5 s). Outside any `voice` block. |
| `remember(line_tex, meaning)` | Boxed memory hook: a formula (maths mode; words inside `\text{...}`) and its plain meaning. Saved for `recap` and the revision sheet. |
| `recap(title="REMEMBER")` | Shows every `remember` hook of the lesson again, two per screen. Call it in the last section. |
| `method(title, steps)` | Numbered list on a clear screen, saved to the revision sheet. |
| `note(kind, text)` | Saved for the notes gate and the optional revision sheet. `kind` is `"answer"` (a final answer), `"cue"` (how to spot the question type), `"mistake"` (a trap), `"toolkit"` (an identity or integral the sheet used) or `"practice"` (a cram variant or long-road question to try next, with its answer); anything else raises. |
| `clear_screen(keep=(), everything=False)` | Fades out everything except the section label, the question and `keep` (`everything=True` takes the question too). |
| `wrap_text(text, max_width=5.0, font_size=28, color=WHITE)` | Wrapped text for anything you place yourself. |
| `read_time(text)` | Seconds needed to read `text` (a string or a `wrap_text` object). |
| `set_pace(factor)` | Scales every reading pause (default 0.5). Call once at the top of the lesson file. |
| `known(r"\lambda")` | Tells the symbol gate that the bubble on screen explains this Greek letter or sign in words. Latin letters never need it. Not a way round `define`. |
| `assert_no_overlaps(a, b, c, names=[...])` | Raises if any two overlap. Call it after building a layout by hand. |

**The frame (use these instead of hand-placing the question and the working; they never place the
picture's own parts).** Every lesson so far wrote the same question band and row list by hand, and
almost every first-check defect was a line placed into the band or the caption strip.

| Helper | What it does |
|---|---|
| `ask(text, short=None, read=[...], font_size=22, dim=0.45)` | The question band. The full question at the top while its spoken lines `read` are said (the first fades it in), then it shrinks to `short` and dims, and stays. Marks it as the question (gates). Returns it, also as `self.q`. |
| `dots(steps, region=None, font_size=24)` | The question's dots (cram): its solution as 3–6 named steps in plain words, placed down a narrow region (default `area().cols(0.27, 0.73)[0]`, so the working goes in `area().cols(0.27, 0.73)[1]`). Returns a `Dots` group: `self.play(d.show())` once (all dim), `self.play(d.at(i))` as step i (from 0) starts (it brightens, a small grey pointer moves beside it), `self.play(d.done())` at the end (all full strength). Saved to the revision sheet as the question's method. A gate outside 2–7 steps or when the list is taller than its region. |
| `area()` | The free `Region` under the question band and 0.1 above the caption strip: `.left .right .bottom .top .center .width .height`. `area().cols(0.55, 0.45)` and `.rows(0.6, 0.4)` split it (gap included). A zone of your own: `Region(self, left, right, bottom, top)`. |
| `fit(mob, region=None, smallest_font=None)` | Scales `mob` down (never up) into the region (default `area()`) and centres it there. With `smallest_font`, a gate if its text would end under 22. |
| `column(region=None, gap=0.25)` / `region.column()` | A working column. `col.put(mob, indent=0)` places the next line under the last, left-aligned, by its measured height (it does not add it: animate it in). A gate, with the lesson line, if it would pass the region's bottom or right edge. `col.beside(mob, ref)` puts a piece on the same line (checked the same way); `col.same_place(old, new)` puts a rewritten line where the old one stands. |

```python
self.ask(Q_TEXT, short=Q_SHORT, read=["Question four.", "A 75 ohm line, VSWR 10 ..."])
work, pic = self.area().cols(0.45, 0.55)
chart = self.fit(build_chart(), pic)          # the picture: your own code, fitted to its zone
col = work.column()
s_line = col.put(MathTex(r"S = 10", font_size=40))
```
Every gate line names the lesson line it fired at (`..., lesson line 212: ...`): go straight there.

- **Maths inside text:** any text given to `say`, `define`, `wrap_text`, `note` or the
  second argument of `remember` may hold `$...$` maths, for example `"so $x = \\frac{1}{2}$"`. A
  literal dollar sign is `\$`. Inline fractions are small; for a fraction the viewer must read, put
  it in a `MathTex` on screen and point the bubble at it.
- **Fractions:** always `\frac`. `\tfrac` and `\dfrac` are not used: `\tfrac` is too small at 720p.
- **Unsimplified first.** Show a fraction as counted (`\frac{2}{4}`), and simplify as its own step.
- **`SECTION`** is the only class attribute needed. The lesson name is taken from the file name.
- **Colours:** see §8.
- **Bubbles never crash a build.** When `say` finds no clear spot beside the target it tries a
  clear spot anywhere (no tail), and as a last resort fades out what a band at the bottom or top
  would cover, shows the bubble, and fades it all back. That works but costs the tail and a moment
  of the picture: when the log says "made room", clear the screen yourself if you can.
  Do not pass `avoid=[]` to force a spot. `say(keep=True)` that had to make room is a gate.
- **Build:** `<skill>/scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--script|--check] [--all] [--sheet] [--pages]`.
  `--script` checks the storyboard skeleton (lines, captions, budgets). `--check` runs every gate
  with no frames drawn. Both start synthesising the narration in the background. Otherwise it renders the changed `S01_...` scenes
  in parallel, joins them into `videos/<id>.mp4`, and stops with `GATES FAILED` (exit code 2) for
  anything past the frame edge or over the section label, two pieces of text touching, a line or
  shape running through a label, a Greek letter or sign shown before its
  `define`, `=` in front of a decimal with 4+ places, a bubble over 12 words, a voice line over 25,
  on-screen prose over 15, a bubble covering anything, anything in the caption strip, a section
  outside its time budget, more than 2 screen wipes, the question removed or faded below 0.3, a
  section with `NEW` that never calls `check` and `hold`, or `wrong` (unless `NO_WRONG` says why), a dot
  list outside 2-7 steps or taller than its region, or a moving camera without
  `CAMERA_REASON`. `--sheet` adds `videos/<id>_revision.pdf`; `--pages` adds contact
  sheets. Set `EDPIPE_OUT` to change the output folder.
- Frames caught in the middle of a transform look ghosted. That is normal. Judge the settled frames.

### Raw `TextBubble`
`say` is the normal way. Use `TextBubble` directly only in a plain `Scene`:
```python
b = TextBubble("Heads is 1 of the 2 sides.", target=coin, direction=UP, avoid=[eq, other_bubble])
self.play(b.pop_in()); self.wait(read_time("Heads is 1 of the 2 sides.")); self.play(b.pop_out())
TextBubble(MathTex(r"\frac{1}{2} = 0.5"), target=eq[2], direction=DOWN)   # a Mobject as content
```
Here the bubble only avoids what is listed in `avoid`, so list every visible mobject.

---

## 1. Environment and running

| Item | macOS / Linux | Windows (Git Bash) |
|---|---|---|
| edpipe home | `~/.edpipe` | `$USERPROFILE/.edpipe` (Git Bash's `$HOME` may be a different folder) |
| Python | `~/.edpipe/venv/bin/python` | `$USERPROFILE/.edpipe/venv/Scripts/python.exe` |
| LaTeX | TeX Live (`latex`, `pdflatex`, `dvisvgm`) | MiKTeX |
| Video | `ffmpeg`, `ffprobe` | `ffmpeg`, `ffprobe` |

The venv holds Manim 0.22.1, scipy and sympy (numpy and networkx come with Manim). `scripts/_env.sh`
sets `EDPIPE_HOME` and `EDPIPE_PY` for the other scripts. `scripts/setup.sh --check` verifies everything.
Lessons live in `./lessons/` in the user's project; videos go to `./videos/`.

Normally use `build_video.sh`. To render single scenes by hand (`$PY` is the Python above):
```bash
cd lessons
PYTHONPATH=<skill>/scripts "$PY" -m manim -qm file.py SceneName     # 720p30
PYTHONPATH=<skill>/scripts "$PY" -m manim -qm -s file.py SceneName  # last frame as PNG only
PYTHONPATH=<skill>/scripts "$PY" -m manim -qm -a file.py            # every scene in the file
```
Run these from Git Bash on Windows; it converts the POSIX path in `PYTHONPATH` for Python. In PowerShell or cmd use a Windows path.

Quality flags: `-ql` 480p15, `-qm` 720p30, `-qh` 1080p60, `-qk` 4K.
Output goes to `media/videos/<file>/720p30/<Scene>.mp4`; `-s` images go to `media/images/<file>/`.

**Visual check.** A render without errors does not mean the picture is right. Look at it:
```bash
<skill>/scripts/check_video.sh videos/<id>.mp4          # pages <id>_check_001.png ... + <id>_last.png
ffmpeg -loglevel error -y -ss 2.5 -i videos/<id>.mp4 -frames:v 1 t2_5.png    # one full-size frame
```
`check_video.sh` takes one frame per second (second argument changes that), drops frames identical
to the one before, stamps each with its time, and tiles 9 per page.

---

## 2. Coordinate system and layout

- The frame is **14.22 wide × 8 tall** units, with the origin at the centre. x runs
  from −7.1 to 7.1 and y from −4 to 4. Content near the edges gets clipped, so keep
  0.5 units of margin.
- Direction constants: `UP DOWN LEFT RIGHT ORIGIN UL UR DL DR`, and `OUT IN` for 3D.
  They are numpy arrays, so `2*UP + LEFT` works.
- Buffers: `SMALL_BUFF` 0.1, `MED_SMALL_BUFF` 0.25, `MED_LARGE_BUFF` 0.5, `LARGE_BUFF` 1.
- Angles are in radians. Use `PI`, `TAU`, `DEGREES` (`45*DEGREES`).

| Method | Use |
|---|---|
| `m.to_edge(UP, buff=0.5)` | Stick to an edge |
| `m.to_corner(UR)` | Corner |
| `m.next_to(other, DOWN, buff=0.3, aligned_edge=LEFT)` | Relative placement |
| `m.move_to(point_or_mobject, aligned_edge=DOWN)` | Absolute placement |
| `m.shift(2*RIGHT)` | Move by a vector |
| `m.align_to(other, LEFT)` | Line up one edge |
| `VGroup(a,b,c).arrange(DOWN, buff=0.4, aligned_edge=LEFT)` | Stack |
| `VGroup(...).arrange_in_grid(rows=2, cols=3, buff=0.5)` | Grid |
| `m.scale(0.7)`, `m.scale_to_fit_width(6)`, `m.match_height(o)` | Size |
| `m.get_center()/get_top()/get_bottom()/get_left()/get_right()/get_corner(UR)` | Points |
| `m.width`, `m.height` | Size (properties) |

**Avoiding overflow:** after building a layout, call
`if group.width > 13: group.scale_to_fit_width(13)`. Long equations and tables
are the usual culprits.

---

## 3. Mobjects (things on screen)

### Text and maths
| Class | Notes |
|---|---|
| `Text("hi", font_size=36, color=BLUE, weight=BOLD)` | Plain text (Pango, not LaTeX). Unicode is fine. `t2c={"word": RED}` colours substrings |
| `MarkupText('<span fgcolor="red">x</span> y')` | Pango markup |
| `Paragraph("line1", "line2", alignment="left")` | Multi-line |
| `MathTex(r"\frac{a}{b}")` | Maths mode. **Always use raw strings `r"..."`** |
| `Tex(r"Text with $x^2$")` | Text mode |
| `DecimalNumber(0.5, num_decimal_places=3)`, `Integer(5)` | Numbers you can animate |

**Addressing parts of an equation:** pass several strings, then index them.
```python
eq = MathTex(r"P(A)", "=", r"\sum_i P(A|E_i)P(E_i)")
eq[0].set_color(YELLOW)               # by argument
MathTex(r"E[X] + E[Y]", substrings_to_isolate=["X", "Y"]).set_color_by_tex("X", RED)
MathTex(r"{{a}}^2 + {{b}}^2")         # double braces split it into parts automatically
```
`font_size` defaults to 48. Sizes used in lessons are in §8.

### Shapes
`Circle(radius=1, color=BLUE, fill_opacity=0.5)`, `Square(2)`,
`Rectangle(width=4, height=2)`, `RoundedRectangle(corner_radius=0.2)`,
`Polygon(p1,p2,p3)`, `Dot(point, radius=0.08)`, `Line(a, b)`,
`DashedLine(a,b)`, `Arrow(a, b, buff=0)`, `DoubleArrow`, `Vector(dir)`,
`CurvedArrow(a, b, angle=-0.5)` (negative curves to the right of travel),
`Arc(radius, start_angle, angle)`, `Annulus`, `Ellipse`, `Triangle`.

Style: `.set_color(c)`, `.set_fill(c, opacity=0.5)`, `.set_stroke(c, width=3)`,
`.set_opacity(0.5)`, `.set_z_index(5)` (draws on top).

### Annotations
`SurroundingRectangle(m, color=YELLOW, buff=0.1)`, `BackgroundRectangle(m)`,
`Brace(m, DOWN)` + `brace.get_text("n")` / `brace.get_tex("n")`,
`BraceLabel(m, r"n", brace_direction=UP)`, `Underline(m)`, `Cross(m)`.

### Groups
`VGroup(*vmobjects)` is used for nearly everything. `Group` is only for mixing in
non-vector objects (ImageMobject). Groups support indexing, `.add()`, `.remove()`,
iteration and `.arrange()`.

### Tables and matrices
```python
MathTable([["0","1"],["0.5","0.5"]], row_labels=[MathTex("x"), MathTex("P")],
          include_outer_lines=True)
t.get_cell((row, col))      # 1-indexed, counting the label row and column
t.get_rows()[i], t.get_columns()[j], t.get_entries((r, c))
self.play(t.create())       # animates a table nicely

Matrix([[0.5,0.5],[0.2,0.8]], h_buff=1.3)   # also IntegerMatrix, DecimalMatrix
m.get_rows()[0], m.get_columns()[1], m.get_entries()[k], m.get_brackets()
```

### Code
`Code(code_string="x = 1", language="python")`. In 0.22 the parameter names are
`code_string` / `code_file`, **not** `code=`.

---

## 4. Graphs and plots

```python
ax = Axes(
    x_range=[xmin, xmax, step], y_range=[ymin, ymax, step],
    x_length=10, y_length=5,
    axis_config={"include_numbers": True, "font_size": 24},
    y_axis_config={"decimal_number_config": {"num_decimal_places": 1}},
    tips=True,
)
labels = ax.get_axis_labels(x_label="x", y_label="f(x)")
curve = ax.plot(lambda x: norm.pdf(x), x_range=[-3, 3], color=BLUE)
area  = ax.get_area(curve, x_range=(-1, 1), color=BLUE, opacity=0.4)
rects = ax.get_riemann_rectangles(curve, x_range=[0, 2], dx=0.2)
lbl   = ax.get_graph_label(curve, r"\phi(x)", x_val=2, direction=UR)
pt    = ax.c2p(x, y)                      # graph coords -> screen point
xy    = ax.p2c(point)                     # screen point -> graph coords
ax.input_to_graph_point(x, curve)         # point on the curve
ax.get_vertical_line(ax.c2p(1, 0.24))     # dashed drop line
ax.get_lines_to_point(ax.c2p(1, 0.24))    # to both axes
ax.plot_line_graph(xs, ys, add_vertex_dots=True)
```
- **Integer-valued y-axis but decimal data?** Set `decimal_number_config`, as above, or the tick labels will be rounded.
- **Discontinuous functions** (step CDFs): plot each piece separately, or use
  `ax.plot(f, discontinuities=[1,2], dt=0.01)`.
- **Bars for a PMF:** build `Rectangle`s with `ax.c2p` and `.move_to(ax.c2p(k,0), aligned_edge=DOWN)`
  (see `PoissonBars`). If a bar at x=0 overlaps the y-axis, start `x_range` at −1.
- `BarChart(values, bar_names=[...], y_range=[0,1,0.2])` is a quick alternative.
- `NumberLine(x_range=[0,10,1], include_numbers=True)`, `NumberPlane()` for a grid.

### State diagrams (Markov chains)
**Don't use `Graph`/`DiGraph` for Markov chains.** It draws i→j and j→i
on top of each other, and has no self-loops or edge labels. Swapping edges with
`.become()` doesn't stick, because the graph keeps repositioning them. Build the
diagram by hand with `Circle` + `MathTex` nodes, `CurvedArrow` edges
(`angle=-0.5` makes the two directions separate), a high-angle `CurvedArrow` for
self-loops, and labels placed at
`mid + normalize(mid - chord_mid) * 0.25`. See `MarkovChain` in `reference_examples.py`.
`Graph` is still fine for plain undirected or one-way diagrams (`layout="circular"`/`"spring"`/dict).

---

## 5. Animations

| Group | Animations |
|---|---|
| Appear | `Create` (shapes and lines), `Write` (text and maths), `FadeIn(m, shift=UP)`, `GrowFromCenter`, `GrowArrow`, `DrawBorderThenFill`, `SpinInFromNothing` |
| Disappear | `FadeOut(m, shift=DOWN)`, `Uncreate`, `Unwrite`, `ShrinkToCenter` |
| Morph | `Transform(a, b)` (a stays in scene, looking like b), `ReplacementTransform(a, b)` (b replaces a; **prefer this**), `TransformMatchingTex(a, b)` (equation steps), `TransformMatchingShapes`, `FadeTransform` |
| Emphasis | `Indicate`, `Circumscribe`, `Flash(point)`, `Wiggle`, `FocusOn`, `ApplyWave` |
| Copy/move | `TransformFromCopy(a, b)`, `MoveAlongPath(dot, path)`, `Rotate(m, PI/2)` |
| Numbers | `ChangeDecimalToValue(dec, 5)`, `Count` via a ValueTracker (§6) |
| Composite | `AnimationGroup(a, b, lag_ratio=0)`, `LaggedStart(*anims, lag_ratio=0.2)`, `Succession(a, b)` |

`.animate` syntax: `self.play(m.animate.shift(RIGHT).set_color(RED).scale(0.5))`.
It interpolates the start and end states. For rotations use `Rotate(m, angle)`,
because `.animate.rotate` takes the straight-line path.

`self.play(...)` options: `run_time=2`, `rate_func=smooth|linear|there_and_back|rush_into|rush_from`, `lag_ratio`.
Other scene calls: `self.add(m)` (instant), `self.remove(m)`, `self.wait(1)`,
`self.clear()`, `self.play(*[FadeOut(m) for m in self.mobjects])` (clear with fade).

**Transform pitfalls:**
- After `Transform(a, b)`, keep using **`a`**; `b` is not in the scene. With
  `ReplacementTransform(a, b)`, use **`b`**. Mixing these up is the main cause
  of "the old object reappears" or "the object won't fade".
- `TransformMatchingTex` matches by **tex substring**, so split the equation into
  the same pieces (§3) in both versions or everything just cross-fades.
- Don't animate the same mobject twice in one `self.play`.

---

## 6. Updaters and live values

```python
t = ValueTracker(1.0)
num = always_redraw(lambda: MathTex(rf"\lambda={t.get_value():.2f}").to_corner(UR))
dot.add_updater(lambda m: m.move_to(ax.c2p(t.get_value(), f(t.get_value()))))
self.add(num, dot)
self.play(t.animate.set_value(5), run_time=3)
dot.clear_updaters()   # stop following
```
- `always_redraw(fn)` rebuilds the mobject every frame. Use it for things whose
  shape changes, such as bars, curves or labels with text.
- `add_updater(lambda m, dt: ...)` is for time-based motion, using the `dt` argument.
- **GOTCHA (crashes):** don't call **scipy** functions inside an updater or
  `always_redraw` closure. Manim's render cache hashes the closure and throws
  `TypeError: <numpy.vectorize ...> is not a Python function`. Use `math`/`numpy`
  formulas inside updaters, or precompute values. Calling scipy at build time,
  for example in `ax.plot(lambda x: norm.pdf(x))`, is fine. `--disable_caching`
  also avoids the crash.
- Use an f-string with `rf"..."` when mixing LaTeX braces and Python values, and
  double the literal braces: `rf"\frac{{1}}{{{n}}}"`.

---

## 7. Scenes and cameras

| Class | Use |
|---|---|
| `Scene` | Default 2D |
| `MovingCameraScene` | In a lesson the camera stays still: move the picture. When the camera move IS the idea (the dive into a GPU in `examples/gpu_matmul.py`), set `CAMERA_REASON = "..."` on the section (a gate). Zoom and pan: `self.camera.frame.save_state()`, `self.play(self.camera.frame.animate.scale(0.4).move_to(m))`, `self.play(Restore(self.camera.frame))` |
| `ThreeDScene` | 3D: `self.set_camera_orientation(phi=70*DEGREES, theta=-45*DEGREES)`, `ThreeDAxes`, `Surface(lambda u,v: ax.c2p(u,v,f(u,v)), u_range=..., v_range=...)`, `self.begin_ambient_camera_rotation(rate=0.2)`, `self.add_fixed_in_frame_mobjects(title)` keeps 2D text flat |

Background colour: add `config.background_color = "#1e1e1e"` at the top of the file, or
`self.camera.background_color = WHITE` in `construct` (then make the text dark).

---

## 8. Colours and style (the same in every video)

Named colours: `WHITE BLACK GRAY GREY RED GREEN BLUE YELLOW ORANGE PURPLE PINK TEAL GOLD MAROON`,
each with `_A` (light) to `_E` (dark) shades, or any hex string `"#58C4DD"`.

**Colour belongs to the quantities.** Before the first scene, write the lesson's colour map: one
colour per quantity (`RED_BALL = "#e63946"` for red balls and every count of them, `I_C` for a
current, a node's voltage for the node), and use it in the picture and in every equation all lesson
long. A count of a mixed set stays white. Pick quantity colours that are not the answer green.

Roles are shown by shape and place, not by colour, so they never clash with a quantity:
| Role | Shown by |
|---|---|
| where to look now | `spot(mob)`: one off-white box that slides (`SPOT`) |
| a wrong move | `wrong(mob)`: grey cross (`CROSS`) and dimmed |
| the answer | green box (`ANSWER`), `check` tick, `REMEMBER` boxes |
| what is done | dimmed (`set_opacity(0.4)`) or parked at the side |
| the question | on top, dimmed to 0.45 while working, never removed |

`GIVEN`, `ASKED`, `WARN` and `CHANGED` still exist for old lessons. Do not colour a part of an
equation to mark it as changed or important, and do not `Indicate(..., color=...)` with a colour:
`Indicate(m, color=WHITE)` or `spot(m)`.

- Sizes: equations 44–56, body text 28–32, labels 24–26. Nothing below 22 (`MIN_FONT`).
- No title text. The grey `SECTION` label in the top-left corner is the only heading; keep
  everything else out of the top 0.8 units of the frame.
- Pace: about 1 s `wait` after each new object so it can be seen before the next thing happens.
  Keep any single `play` under 3 s unless it is a slow sweep.
- Transform, don't wipe: earlier working stays on the board, dimmed. At most 2 `clear_screen` per section.

---

## 9. Tested pattern index (`examples/reference_examples.py`)

Raw Manim patterns in plain `Scene`s. In a lesson, wrap them in a `LessonScene` and use the §0d helpers.

| Scene | Shows |
|---|---|
| `TextAndMath` | Multi-part `MathTex`, colouring a part, `Circumscribe`, `FadeIn(shift=)` |
| `Derivation` | `TransformMatchingTex` between lines split into matching parts (what `steps` does for you) |
| `NormalArea` | `Axes` with numbers, a scipy PDF, a shaded area, a computed probability label |
| `PoissonBars` | PMF bars rebuilt live by `always_redraw` + `ValueTracker` (scipy-free closure) |
| `MarkovChain` | Hand-built state diagram (curved two-way arrows, self-loops, labels) + `Matrix` |
| `PmfTable` | `MathTable` with row labels, highlighting one cell |
| `ZoomIn` | `MovingCameraScene` zoom and restore |
| `Bubbles` | Raw `TextBubble` callouts with explicit `avoid` lists |

`examples/two_red_balls.py` is a whole three-question lesson: the bag drawn, the counted balls
turning into fractions, a grid that lists every pair, the product built from the fractions already
on the board, the general rule named last; later questions reuse the picture and go faster.

---

## 10. Common errors and fixes

| Symptom | Cause / fix |
|---|---|
| `... has a line or shape (Circle) running through it` | A grid line, curve, chart rim, wire or arrowhead crosses the label, so the number under it cannot be read. Move the label clear (beside the line, outside the chart, at the end of the arrow), or give it a backing: `label.add_background_rectangle()`. A label sitting on a printed chart scale needs the backing |
| `NameError: ShowCreation / TextMobject / GraphScene` | Old manimlib API. Use `Create`, `Text`/`Tex`, `Axes` |
| `LaTeX compilation error` | Use a raw string `r"..."`, balance braces, escape `%`/`&`/`_` in `Tex` text mode. The log is in `media/Tex/*.log` |
| Text in `MathTex` shows no spaces | Use `\text{...}` or `\,` inside maths |
| `TypeError: ... numpy.vectorize ... not a Python function` | scipy inside an updater (§6) |
| Gate: "holds an Arrow or Line with no points" (was the crash `Arrow has no points`) | `TransformFromCopy(text, arrow)` or `(arrow, dashed line)` pads the arrow with empty parts. Use `self.carry(src, dst)` or `FadeTransform(src.copy(), dst)` |
| `AssertionError`/`substring not found` while patching the lesson, or `<TAB>frac` in the file | LaTeX sent through a shell string: `\t`, `\f`, `\b` became control characters. Edit the lesson with the Edit tool |
| Old object reappears after a transform | Transform vs ReplacementTransform confusion (§5) |
| `GATES FAILED: ... touches or overlaps ...` | Two pieces of text are closer than 0.05 units, or on top of each other: a `Matrix` with fractions and the default row gap (use `v_buff=1.4` or more), a title left on screen above new working (fade it out first), an arrow label on a node letter. Move one of them. Never hide the gate |
| `TextBubble: no clear spot ...` | Only from `TextBubble` used directly; `say` falls back instead. The screen is too full: fade out what is no longer needed, shorten the text or move the target (§0d) |
| `steps: N lines need N-1 reasons` | One reason per step; the first line has none |
| `... minimum 22). Split it into two.` | The text or formula is too long for the space. Split it over two screens or lines |
| `GATES FAILED`: the symbol … is on screen before any define() | A Greek letter or sign (`^`, `!`, `≈`, `>`) stood in a held `MathTex` before a `define` covered it (Latin letters are always allowed). Write the formula, then call `define(r"$\lambda$", ...)` (or `define("The wavy sign ≈", ...)`) before the first `wait` or `say`. A define in an earlier section counts |
| LaTeX shows stray letters such as "ext" or "imes" | A non-raw string turned `\t`, `\f`, `\a`, `\b` or `\r` into a control character (`"\times"` is a tab plus "imes"). No gate catches it. Always write TeX as `r"..."` or `rf"..."` |
| `GATES FAILED`: puts '=' before a long decimal | The value is rounded: use `r"\approx"` as the relation. If it is exact, show the fraction |
| `GATES FAILED`: the lesson has 0 of 'answer' … | A required part is missing. Add the `note("answer", ...)`, `note("cue", ...)`, `note("mistake", ...)`, `remember` or `method` it names |
| `read_time: this text has no spaces` | You passed `obj.text`. Manim strips the spaces, so a paragraph was held for 2 s. Pass the string or the `wrap_text` object |
| `GATES FAILED`: cut off / covers the section label | Something crossed the frame edge or sat on the section label while the picture was held. Move or resize it; check `width` against 14.2 and `height` against 8 (§2) |
| A group's bounding box blocks a bubble although the spot looks empty | Members of one `VGroup` are far apart (one ball moved away from the rest). `say` looks inside a group when the target lies in its box; otherwise regroup the objects |
| Scene missing from the video | Section classes must be named `S` + two digits + `_`, each number used once. Scenes only imported from another file are not rendered |
| Two Graph arrows overlap | Build the diagram by hand (§4) |
| `Code(code=...)` unexpected keyword | Use `code_string=` |
| Multi-line `Text` looks cramped | Pass `line_spacing=1.0`, or use `wrap_text` |
| `Tex`/`MathTex` looks smaller than `Text` at the same `font_size` | It is, by about 1.6×. `wrap_text` and the bubbles correct for it; when placing `Tex` next to `Text` by hand, match heights with `match_height` on a shared letter |
| Windows: `python3` opens the Store or does nothing | It is a stub. The scripts use the venv's `python.exe` |
| Windows: `drawtext` crashes or draws nothing in ffmpeg | No fontconfig. Pass `fontfile=` with the drive colon escaped (`C\:/Windows/Fonts/arial.ttf`); `check_video.sh` does |
| Windows: ffmpeg concat cannot open the clips | Absolute POSIX paths in the list file. Put the list next to the clips and use bare file names; `build_video.sh` does |
| Windows: `~/.edpipe` not found in Git Bash | `$HOME` is not always the profile folder. Use `$USERPROFILE/.edpipe`; the scripts do |
| Python snippet run through a bash heredoc loses backslashes | The shell eats `\\`. Put LaTeX strings in a `.py` file, never in an inline `python -c`/heredoc |
| Windows: every `MathTex` fails when `--media_dir` is an 8.3 short path (`C:/Users/ABCDEF~1/...`) | LaTeX treats `~` as a non-breaking space. Use the long path (`C:/Users/First Last/...`) |
| Rendering slow | Draft with `-ql`, deliver at `-qm`. Don't go higher unless asked |
| Change not showing | Cache. Re-run with `--disable_caching` |

---

## 11. QA checklist (every build)

The video is the learner's **only study resource**. A wrong number, an undefined word, a typo, an
overlapping label or a clipped equation is a failure. Nothing is delivered until steps 1–4 pass.

1. **Source:** the questions, their data and any official answers come from what the user
   supplied. Say which file and which questions the video uses.
2. **Maths:** the solution script runs and its asserts pass. Every number on screen is imported from it.
3. **Build output:** `--check` and then the render both print `GATES: passed`. Every failed gate
   names the section, the time and the object.
4. **Teaching:** go through the lesson file section by section and check:
   - [ ] every Greek letter, sign and technical word is introduced with `define` at its first use
   - [ ] each section opens on its question within 5 s, with no teaser or intro
   - [ ] the actual problem is drawn (the circuit, the field, the data), not an analogy for it
   - [ ] the picture turns into the working: every number is carried out of the picture (`carry`)
   - [ ] numbers come before symbols, and each symbol replaces its number in place
   - [ ] one colour per quantity, the same in the picture and every equation; nothing coloured for emphasis
   - [ ] the question stays on screen; the picture keeps its zones; the camera stays still
   - [ ] each new idea: reduced case first, the wrong move failing on the picture, the answer
         checked on the picture, a hold, and the result read out in words on the board
   - [ ] the time matches the difficulty: routine steps fast, the new idea in small steps (`NEW`)
   - [ ] every question on the sheet is solved and boxed, with a `note("answer", ...)`
   - [ ] every explanation is a `voice()` line of one thought (25 words at most)
   - [ ] every TeX string is raw (`r"..."`/`rf"..."`), so no `\t`, `\f` or `\a` became a control character
5. **Frames (when the user wants a visual check, or `references/review.md` runs):** build with
   `--pages` and read every contact-sheet page (`videos/<id>_check_NNN.png`, one frame per
   second, repeated frames dropped, time printed under each) and `videos/<id>_last.png`. Check:
   - [ ] no text, label, arrow, bubble or tail lying on top of another object
   - [ ] no bubble tail crossing an object on its way to its target
   - [ ] no half-built equation standing as a settled line
   - [ ] nothing left over from an earlier step
   - [ ] no LaTeX typo or missing symbol
   - [ ] arrows and tails pointing at the right thing
   For a closer look grab a full-size frame: `ffmpeg -ss <t> -i video.mp4 -frames:v 1 f.png`.
6. **Revision sheet (only with `--sheet`):** open `videos/<id>_revision.pdf`. One page, every
   section filled, formulas readable.
7. Fix the root cause of anything that fails, rebuild, and repeat from step 3.
8. Deliver at 720p (higher only if asked). Tell the user which checks were done, and say plainly
   what could not be verified (for example, frames not looked at because `--pages` was not run).
