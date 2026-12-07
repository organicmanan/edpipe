# edpipe reference: the lesson kit and tested Manim notes

Verified against **Manim Community v0.22.1**. `examples/value_motion.py` (a full lesson) and every
pattern in §9 (`examples/reference_examples.py`) render without errors. Copy from them instead of
writing from memory.

**Manim Community (`from manim import *`) is not 3Blue1Brown's `manimlib`.**
Tutorials with `ShowCreation`, `TextMobject`, `TexMobject`, `GraphScene`,
`self.camera_frame` or `CONFIG = {...}` dicts are for the old library and fail here.

This file is a how-to. What to teach and how comes from the user, per question.

---

## 0. The lesson kit (`scripts/edpipe_kit.py`)

A lesson is `lessons/<id>.py` plus `lessons/<id>_solution.py`. The solution computes and asserts
every number; the lesson imports them. Most of a lesson is raw Manim.

```python
from edpipe_kit import *
from my_lesson_solution import ans, f1          # every number comes from here

class S01_Bag(LessonScene):
    SECTION = "The bag"                         # chapter title; small grey label, top-left
    def construct(self):
        balls = ...
        with self.voice("Three of the five balls are red."):
            self.play(FadeIn(balls))
        self.say("3 of the 5 balls are red.", target=balls, direction=DOWN)
```

| Kit | What it does |
|---|---|
| `SECTION` | The chapter title of the section, shown as the grey label. Classes are named `S` + two digits + `_`. |
| `voice(text)` | Context manager for one spoken line. Narration on: Kokoro speaks it and it shows in the caption strip. Narration off: it shows as plain text in the bottom strip (as a bubble beside `target=` when given). Put the line's animations inside the block. `with self.voice(...) as v:` gives `v.duration`, `v.remaining` and `v.frac(f)` (seconds). |
| `say(text, target=None, direction=UP, keep=False, max_width=5.0, hold=None, avoid=None)` | A bubble with a tail pointing at `target`, held for its reading time, then removed (`keep=True` leaves it and returns it). It keeps clear of everything on screen; if the asked side is taken it tries the other sides, further away, then wider. `avoid=[...]` replaces the automatic list. `hold` sets the seconds. |
| `area()` | The free `Region` above the caption strip: `.left .right .bottom .top .center .width .height`. `area().cols(0.55, 0.45)` and `.rows(0.6, 0.4)` split it. A zone of your own: `Region(self, left, right, bottom, top)`. |
| `fit(mob, region=None, smallest_font=None)` | Scales `mob` down (never up) into the region (default `area()`) and centres it. With `smallest_font`, a gate if its text would end under 22. |
| `column(region=None, gap=0.25)` / `region.column()` | A working column. `col.put(mob, indent=0)` places the next line under the last (it does not add it: animate it in). A gate if it would pass the region's bottom or right edge. `col.beside(mob, ref)` puts a piece on the same line; `col.same_place(old, new)` puts a rewritten line where the old one stands. |
| `clear_screen(keep=())` | Clears the updaters on what it removes, then fades out everything except the section label and `keep`. |
| `readout(label, value_fn, decimals=2, font_size=30, color=WHITE)` | A `MathTex` label plus a `DecimalNumber` that follows `value_fn()` every frame. Place and animate it in like any mobject. |
| `trace()` | The solution's trace (`lessons/<id>_trace.json`), a dict of arrays. A missing key stops the build and lists the keys. |
| `wrap_text(text, max_width=5.0, font_size=28, color=WHITE)` | Wrapped text for anything you place yourself. |
| `assert_no_overlaps(a, b, c, names=[...])` | Raises if any two overlap. Call it after building a layout by hand. |
| `MIN_FONT` | 22, the smallest text size the gates allow. |

```python
work, pic = self.area().cols(0.45, 0.55)
chart = self.fit(build_chart(), pic)          # your own drawing, fitted to its zone
col = work.column()
s_line = col.put(MathTex(r"S = 10", font_size=40))
```
Every gate line names the lesson line it fired at (`..., lesson line 212: ...`): go straight there.

- **Maths inside text:** text given to `say`, `voice` or `wrap_text` may hold `$...$` maths, for
  example `"so $x = \\frac{1}{2}$"`. A literal dollar sign is `\$`. Inline fractions are small; for
  a fraction the viewer must read, put it in a `MathTex` on screen and point the bubble at it.
- **Fractions:** always `\frac`. `\tfrac` is too small at 720p.
- **Bubbles never crash a build.** When `say` finds no clear spot beside the target it tries a
  clear spot anywhere (no tail), and as a last resort fades out what a band at the bottom or top
  would cover, shows the bubble, and fades it all back. That dims the picture while the bubble is
  read, so clear the screen yourself where you can. Do not pass `avoid=[]` to force a spot.
- **Build:** `<skill>/scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--check] [--all]`.
  `--check` runs every gate with no frames drawn. Otherwise it renders the changed `S01_...`
  scenes in parallel and joins them into `videos/<id>.mp4`. It stops with `GATES FAILED` (exit
  code 2) for the layout defects listed in SKILL.md, "Gates". Set `EDPIPE_OUT` to change the
  output folder.
- Frames caught in the middle of a transform look ghosted. That is normal. Judge the settled frames.

### Raw `TextBubble`
`say` is the normal way. Use `TextBubble` directly in a plain `Scene`:
```python
b = TextBubble("Heads is 1 of the 2 sides.", target=coin, direction=UP, avoid=[eq, other_bubble])
self.play(b.pop_in()); self.wait(2); self.play(b.pop_out())
TextBubble(MathTex(r"\frac{1}{2} = 0.5"), target=eq[2], direction=DOWN)   # a Mobject as content
```
Here the bubble avoids just what is listed in `avoid`, so list every visible mobject.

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
PYTHONPATH=<skill>/scripts "$PY" -m manim -qm -s file.py SceneName  # just the last frame, as a PNG
PYTHONPATH=<skill>/scripts "$PY" -m manim -qm -a file.py            # every scene in the file
```
Run these from Git Bash on Windows; it converts the POSIX path in `PYTHONPATH` for Python. In PowerShell or cmd use a Windows path.

Quality flags: `-ql` 480p15, `-qm` 720p30, `-qh` 1080p60, `-qk` 4K.
Output goes to `media/videos/<file>/720p30/<Scene>.mp4`; `-s` images go to `media/images/<file>/`.

**Visual check.** A render without errors does not mean the picture is right. Look at it:
```bash
<skill>/scripts/check_video.sh videos/<id>.mp4          # pages <id>_check_001.png ... + <id>_last.png
(. <skill>/scripts/_env.sh; ffmpeg -loglevel error -y -ss 2.5 -i videos/<id>.mp4 -frames:v 1 t2_5.png)  # one full-size frame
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
`VGroup(*vmobjects)` is used for nearly everything. `Group` is for mixing in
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

### Motion driven by values
Tie the picture to a number and redraw it from that number, so it changes continuously instead
of jumping between still frames. A how-to, not a rule: use it where the user's direction calls
for motion.

1. **The number:** `k = ValueTracker(0)`.
2. **The picture follows it:** `always_redraw(lambda: ...)` for something whose shape changes, or
   `m.add_updater(lambda m: m.move_to(...))` for something that just moves.
3. **Move the number:** `self.play(k.animate.set_value(90), run_time=4, rate_func=linear)`.
   `smooth` (the default) eases in and out; `linear` sweeps at a steady speed.
4. **The values come from the solution script.** Compute the arrays there and save them under
   `if __name__ == "__main__":`; run the script to write `lessons/<id>_trace.json`:
   ```python
   if __name__ == "__main__":
       import edpipe_trace
       edpipe_trace.save(__file__, x=XS, f=FS, i_mid=I_MID)
   ```
   In the lesson, `T = self.trace()` and index the arrays with the tracker:
   `i = int(round(k.get_value()))`, then `T["x"][i]`. Indexing precomputed arrays also keeps
   scipy out of the closure (see the gotcha above).
5. **Readouts:** `self.readout(r"\theta =", lambda: k.get_value())` is a label plus a
   `DecimalNumber` that follows the value every frame (`decimals=2, font_size=30, color=WHITE`).
   For a number that moves with the picture, build a `DecimalNumber` inside the redraw (below).
6. **Stop before removing:** `clear_screen()` clears the updaters itself. A manual `FadeOut` of a
   redrawn or updated mobject still needs `m.clear_updaters()` first: a fade on a mobject that is
   still redrawn every frame does not take.
7. **Keep the redraw cheap.** The object is rebuilt every frame, so build it from few points: a
   `Rectangle` or `Polygon` from a few `ax.c2p` corners, not a fresh `ax.plot` or a long `MathTex`.
   A heavy redraw slows the whole render.

A second pattern: a thin strip slides along a curve, with its height in a number that moves with it.
```python
T = self.trace()                                   # x, f: the curve sampled at 91 points
k = ValueTracker(0)
dw = 0.03                                          # strip width, in x units

def strip():
    i = int(round(k.get_value()))
    x, y = T["x"][i], T["f"][i]
    return Polygon(ax.c2p(x - dw / 2, 0), ax.c2p(x + dw / 2, 0),
                   ax.c2p(x + dw / 2, y), ax.c2p(x - dw / 2, y),
                   color=BLUE, fill_opacity=0.8, stroke_width=1)

def readout():
    i = int(round(k.get_value()))
    d = DecimalNumber(T["f"][i], num_decimal_places=2, font_size=30, color=BLUE)
    d.add_background_rectangle()                   # stays readable over the curve
    return d.next_to(ax.c2p(T["x"][i], T["f"][i]), UL, buff=0.25)

bar = always_redraw(strip)
num = always_redraw(readout)
with self.voice("Slide one strip across, from the left end to the right end."):
    self.play(FadeIn(bar), FadeIn(num), run_time=0.6)
    self.play(k.animate.set_value(90), run_time=4.0, rate_func=linear)
with self.voice("In the middle the height is one half."):
    self.play(k.animate.set_value(T["i_mid"]), run_time=2.0)
bar.clear_updaters(); num.clear_updaters()
self.play(FadeOut(bar), FadeOut(num))
```
Where the readout would sit on a flat part of the curve or leave the frame, switch its side by
index (`if i > 60: ... next_to(..., DR)`).

---

## 7. Scenes and cameras

| Class | Use |
|---|---|
| `Scene` | Default 2D |
| `MovingCameraScene` | Zoom and pan (the dive into a GPU in `examples/gpu_matmul.py`): `self.camera.frame.save_state()`, `self.play(self.camera.frame.animate.scale(0.4).move_to(m))`, `self.play(Restore(self.camera.frame))` |
| `ThreeDScene` | 3D: `self.set_camera_orientation(phi=70*DEGREES, theta=-45*DEGREES)`, `ThreeDAxes`, `Surface(lambda u,v: ax.c2p(u,v,f(u,v)), u_range=..., v_range=...)`, `self.begin_ambient_camera_rotation(rate=0.2)`, `self.add_fixed_in_frame_mobjects(title)` keeps 2D text flat |

Background colour: add `config.background_color = "#1e1e1e"` at the top of the file, or
`self.camera.background_color = WHITE` in `construct` (then make the text dark).

---

## 8. Colours and sizes

Named colours: `WHITE BLACK GRAY GREY RED GREEN BLUE YELLOW ORANGE PURPLE PINK TEAL GOLD MAROON`,
each with `_A` (light) to `_E` (dark) shades, or any hex string `"#58C4DD"`.

- Sizes: equations 44–56, body text 28–32, labels 24–26. Nothing below 22 (`MIN_FONT`, a gate).
- The grey `SECTION` label sits in the top-left corner; keep everything else out of the top 0.8
  units of the frame (covering the label is a gate).
- `Indicate(m, color=...)` recolours for a moment; `Indicate(m, color=WHITE)` keeps the colour.

---

## 9. Tested pattern index (`examples/reference_examples.py`)

Raw Manim patterns in plain `Scene`s. In a lesson, wrap them in a `LessonScene` (§0).

| Scene | Shows |
|---|---|
| `TextAndMath` | Multi-part `MathTex`, colouring a part, `Circumscribe`, `FadeIn(shift=)` |
| `Derivation` | `TransformMatchingTex` between lines split into matching parts |
| `NormalArea` | `Axes` with numbers, a scipy PDF, a shaded area, a computed probability label |
| `PoissonBars` | PMF bars rebuilt live by `always_redraw` + `ValueTracker` (scipy-free closure) |
| `MarkovChain` | Hand-built state diagram (curved two-way arrows, self-loops, labels) + `Matrix` |
| `PmfTable` | `MathTable` with row labels, highlighting one cell |
| `ZoomIn` | `MovingCameraScene` zoom and restore |
| `Bubbles` | Raw `TextBubble` callouts with explicit `avoid` lists |

`examples/value_motion.py` is a whole lesson: two sections, voice lines, the layout helpers and
motion driven by values (a tracker, redrawn pictures, live readouts) together.

---

## 10. Common errors and fixes

| Symptom | Cause / fix |
|---|---|
| `... has a line or shape (Circle) running through it` | A grid line, curve, chart rim, wire or arrowhead crosses the label, so the number under it cannot be read. Move the label clear (beside the line, outside the chart, at the end of the arrow), or give it a backing: `label.add_background_rectangle()`. A label sitting on a printed chart scale needs the backing |
| `NameError: ShowCreation / TextMobject / GraphScene` | Old manimlib API. Use `Create`, `Text`/`Tex`, `Axes` |
| `LaTeX compilation error` | Use a raw string `r"..."`, balance braces, escape `%`/`&`/`_` in `Tex` text mode. The log is in `media/Tex/*.log` |
| Text in `MathTex` shows no spaces | Use `\text{...}` or `\,` inside maths |
| `TypeError: ... numpy.vectorize ... not a Python function` | scipy inside an updater (§6) |
| Gate: "holds an Arrow or Line with no points" (was the crash `Arrow has no points`) | `TransformFromCopy(text, arrow)` or `(arrow, dashed line)` pads the arrow with empty parts. Use `FadeTransform(src.copy(), dst)` |
| `AssertionError`/`substring not found` while patching the lesson, or `<TAB>frac` in the file | LaTeX sent through a shell string: `\t`, `\f`, `\b` became control characters. Edit the lesson with the Edit tool |
| Old object reappears after a transform | Transform vs ReplacementTransform confusion (§5) |
| `GATES FAILED: ... touches or overlaps ...` | Two pieces of text are closer than 0.05 units, or on top of each other: a `Matrix` with fractions and the default row gap (use `v_buff=1.4` or more), a title left on screen above new working (fade it out first), an arrow label on a node letter. Move one of them. Never hide the gate |
| `TextBubble: no clear spot ...` | From `TextBubble` used directly; `say` falls back instead. The screen is too full: fade out what is no longer needed, shorten the text or move the target (§0) |
| `... minimum 22). Split it into two.` | The text or formula is too long for the space. Split it over two screens or lines |
| LaTeX shows stray letters such as "ext" or "imes" | A non-raw string turned `\t`, `\f`, `\a`, `\b` or `\r` into a control character (`"\times"` is a tab plus "imes"). No gate catches it. Always write TeX as `r"..."` or `rf"..."` |
| `GATES FAILED`: cut off / covers the section label | Something crossed the frame edge or sat on the section label while the picture was held. Move or resize it; check `width` against 14.2 and `height` against 8 (§2) |
| A group's bounding box blocks a bubble although the spot looks empty | Members of one `VGroup` are far apart (one ball moved away from the rest). `say` looks inside a group when the target lies in its box; otherwise regroup the objects |
| Scene missing from the video | Section classes must be named `S` + two digits + `_`, each number used once. A scene defined in another file and imported is not rendered |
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
| Rendering slow | Draft with `-ql`. A heavy `always_redraw` (a new `ax.plot` or `MathTex` every frame) is a common cause: build the redrawn object from few points (§6) |
| Change not showing | Cache. Re-run with `--disable_caching` |

---

## 11. Build checklist

1. **Maths:** the solution script runs and its asserts pass; every number on screen is imported
   from it or its trace.
2. **TeX:** every TeX string is raw (`r"..."`/`rf"..."`), so no `\text`, `\frac` or `\alpha` lost its backslash to a
   control character.
3. **Gates:** `--check` and then the render both pass. Every failed gate names the section, the
   lesson line and the object.
4. **Frames (when a visual check is wanted):** `scripts/check_video.sh videos/<id>.mp4` (§1), then
   look for overlapping text, labels, arrows or bubbles; a tail crossing an object; leftovers from
   an earlier section; a LaTeX typo. A full-size frame: `(. <skill>/scripts/_env.sh; ffmpeg -ss <t> -i video.mp4 -frames:v 1 f.png)`.
   Run ffmpeg through `_env.sh`: it puts the full build first on PATH (on a Mac, Homebrew's
   keg-only `ffmpeg-full` is not on PATH otherwise).
