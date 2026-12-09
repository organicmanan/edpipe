# edpipe reference: tested Manim notes

Verified against **Manim Community v0.22.1**. The examples in `examples/` render without errors;
copy from them instead of writing from memory. Read only the one or two nearest your topic.

**Manim Community (`from manim import *`) is not 3Blue1Brown's `manimlib`.** Tutorials with
`ShowCreation`, `TextMobject`, `TexMobject`, `GraphScene`, `self.camera_frame` or `CONFIG = {...}`
dicts are for the old library and fail here.

A lesson is plain Manim: `from manim import *`, one `Scene` per section (a shared base class that
another class subclasses is not a section). edpipe adds only `Narrated`/`voice()` and `trace()`
(`from edpipe_kit import Narrated, trace`), see SKILL.md. Import `edpipe_kit` in every lesson, even
a silent one: the build renders a frozen copy, and the import lets it find images named by relative
paths.

---

## 1. Environment and rendering

| Item | macOS | Windows (Git Bash) |
|---|---|---|
| edpipe home | `~/.edpipe` | `$USERPROFILE/.edpipe` (Git Bash's `$HOME` may differ) |
| Python | `~/.edpipe/venv/bin/python` | `$USERPROFILE/.edpipe/venv/Scripts/python.exe` |
| LaTeX | TeX Live (`latex`, `dvisvgm`) | MiKTeX |
| Video | `ffmpeg-full` (Homebrew, keg-only) | Gyan's ffmpeg |

The venv holds Manim 0.22.1, manim-turbo, scipy and sympy. `scripts/_env.sh` sets `EDPIPE_HOME`,
`EDPIPE_PY` and puts the full ffmpeg first on PATH; run ffmpeg through it.

Normally use `build_video.sh`. To render one scene by hand:
```bash
cd lessons
PYTHONPATH=<skill>/scripts "$EDPIPE_PY" -m manim -qm file.py SceneName     # 720p30
PYTHONPATH=<skill>/scripts "$EDPIPE_PY" -m manim -qm -s file.py SceneName  # last frame as PNG
```
Quality flags: `-ql` 480p15, `-qm` 720p30, `-qh` 1080p60, `-qk` 4K. Output goes to
`media/videos/<file>/<quality>/<Scene>.mp4`. In PowerShell or cmd, `PYTHONPATH` needs a Windows path.

**Look at the picture.** A clean render is not a right picture:
```bash
<skill>/scripts/check_video.sh videos/<id>.mp4      # contact sheets, 1 frame/s, time-stamped
(. <skill>/scripts/_env.sh; ffmpeg -loglevel error -y -ss 2.5 -i videos/<id>.mp4 -frames:v 1 f.png)
```
Frames caught mid-transform look ghosted; judge the settled frames.

---

## 2. Coordinates
- The frame is **14.22 × 8** units, origin at the centre: x from −7.1 to 7.1, y from −4 to 4.
- `UP DOWN LEFT RIGHT ORIGIN UL UR DL DR` are numpy arrays: `2*UP + LEFT` works.
- Buffers: `SMALL_BUFF` 0.1, `MED_SMALL_BUFF` 0.25, `MED_LARGE_BUFF` 0.5, `LARGE_BUFF` 1.
- Angles are radians: `PI`, `TAU`, `45*DEGREES`.
- Placement: `to_edge`, `to_corner`, `next_to(o, DOWN, buff=, aligned_edge=)`, `move_to`, `shift`,
  `align_to`, `VGroup(...).arrange(DOWN, buff=)`, `arrange_in_grid`, `scale_to_fit_width`.
- Long equations and tables overflow: `if g.width > 13: g.scale_to_fit_width(13)`.

---

## 3. Text, LaTeX and maths
- `Text("hi", font_size=36)` is Pango, not LaTeX. **Maths goes in `MathTex`**, never `Text`
  (`Text("v_C")` shows a literal underscore).
- `MathTex(r"\frac{a}{b}")`: **always raw strings.** `"\times"` is a tab plus "imes"; `\f`, `\b`,
  `\a`, `\r` break the same way, and nothing catches stray letters like "ext" on screen.
- `rf"\frac{{1}}{{{n}}}"` mixes Python values with TeX: double the literal braces.
- Parts: `MathTex(r"P(A)", "=", r"\sum_i P(A|E_i)")`, then `eq[0].set_color(YELLOW)`;
  `MathTex(r"{{a}}^2 + {{b}}^2")` splits automatically.
- `TransformMatchingTex` matches by tex substring: split both equations into the same pieces.
- Spaces in `MathTex`: `\text{...}` or `\,`. In `Tex` text mode escape `%`, `&`, `_`.
- `\frac`, not `\tfrac` (too small at 720p). `Tex`/`MathTex` render about 1.6× smaller than `Text`
  at the same `font_size`; match heights by hand when they sit side by side.
- Text under font size 22 is hard to read at 720p. Usual sizes: equations 44–56, body 28–32, labels 24–26.
- LaTeX errors: the log is in `media/Tex/*.log`.
- Write lessons with the Write/Edit tools. LaTeX sent through a shell string, heredoc or
  `python -c` loses backslashes (`\t` → tab, `<TAB>frac` in the file).
- `Code(code_string=..., language="python")`: in 0.22 it is `code_string`/`code_file`, not `code=`.

---

## 4. Graphs
```python
ax = Axes(x_range=[0, 10, 1], y_range=[0, 5, 1], x_length=10, y_length=5,
          axis_config={"include_numbers": True, "font_size": 24},
          y_axis_config={"decimal_number_config": {"num_decimal_places": 1}})
curve = ax.plot(f, x_range=[0, 10], color=BLUE)
ax.get_area(curve, x_range=(1, 3), opacity=0.4); ax.c2p(x, y); ax.p2c(point)
ax.get_vertical_line(ax.c2p(1, 2)); ax.plot_line_graph(xs, ys)
```
- Decimal data on an integer axis: set `decimal_number_config` or the tick labels round.
- Step functions: plot each piece, or `ax.plot(f, discontinuities=[1, 2], dt=0.01)`.
- PMF bars: `Rectangle`s placed with `.move_to(ax.c2p(k, 0), aligned_edge=DOWN)`.
- **Markov chains: don't use `Graph`/`DiGraph`.** It draws i→j and j→i on top of each other and has
  no self-loops or edge labels. Build it from `Circle` + `MathTex` nodes and `CurvedArrow`s
  (`angle=-0.5` separates the two directions). See `MarkovChain` in `examples/reference_examples.py`.

---

## 5. Animations and transforms
- Appear: `Create`, `Write`, `FadeIn(m, shift=UP)`, `GrowArrow`. Morph: `ReplacementTransform`
  (prefer it), `Transform`, `TransformMatchingTex`, `FadeTransform`. Emphasis: `Indicate`,
  `Circumscribe`, `Flash`.
- After `Transform(a, b)` keep using **`a`**; after `ReplacementTransform(a, b)` use **`b`**. Mixing
  them up makes old objects reappear or refuse to fade.
- Don't animate the same mobject twice in one `self.play`.
- `.animate.rotate` takes the straight-line path; use `Rotate(m, angle)`.
- `TransformFromCopy(text, arrow)` pads the arrow with empty parts (`Arrow has no points`). Use
  `FadeTransform(src.copy(), dst)`.
- `MovingCameraScene`: `self.camera.frame.save_state()`, `self.play(self.camera.frame.animate.scale(0.4).move_to(m))`,
  `self.play(Restore(self.camera.frame))`. Strokes are in scene units, so they thicken as the camera
  zooms in: thin them with the zoom. Text shown only while zoomed is sized for the zoom (`.scale(z)`).
- `ThreeDScene`: `set_camera_orientation(phi=, theta=)`; `add_fixed_in_frame_mobjects(title)` keeps 2D text flat.

---

## 6. Updaters
- `always_redraw(fn)` rebuilds every frame: for things whose shape changes. Keep it cheap: a
  `Polygon` from a few `ax.c2p` corners, not a fresh `ax.plot` or long `MathTex` per frame.
- `m.add_updater(lambda m: ...)` for something that moves or changes value.
- **Crash:** scipy inside an updater or `always_redraw` closure raises
  `TypeError: <numpy.vectorize ...> is not a Python function`. Use `math`/`numpy` there, or
  precompute in the solution. scipy at build time (`ax.plot(lambda x: norm.pdf(x))`) is fine.
- Before a `FadeOut` of an updating mobject, call `m.clear_updaters()`: a fade on a mobject that is
  still redrawn every frame does not take.

### Motion driven by values
The tracker holds a real quantity in real units: time in ms, x, an angle. Every value comes from
the closed form or from `np.interp` over the solution's trace, never from indexing the arrays with a
rounded tracker (that snaps to the nearest sample). A sweep that stops at a marked value animates to
the solution's exact constant, so the number on screen is exactly what the label says.
```python
from manim import *
import numpy as np
from edpipe_kit import trace
import rc_solution as sol                 # V_S, TAU_MS, V_TAU, all asserted

class S01_Charge(Scene):
    def construct(self):
        T = trace()                       # t (ms), v (V); the solution put TAU_MS in T["t"]
        ax = Axes(x_range=[0, 325, 65], y_range=[0, 10, 2], x_length=9, y_length=5,
                  axis_config={"include_numbers": True, "font_size": 24})
        curve = ax.plot(lambda t: sol.V_S * (1 - np.exp(-t / sol.TAU_MS)), x_range=[0, 325])
        k = ValueTracker(0)               # time in ms
        def v_at(t):
            return float(np.interp(t, T["t"], T["v"]))   # or the closed form
        dot = Dot(color=YELLOW).add_updater(
            lambda m: m.move_to(ax.c2p(k.get_value(), v_at(k.get_value()))))
        num = DecimalNumber(0, num_decimal_places=2, unit=r"\text{V}", font_size=32,
                            unit_buff_per_font_unit=0.003)   # the space before the unit
        num.move_to(ax.c2p(240, 3))       # a fixed spot, clear of the axes, ticks and curve
        num.add_updater(lambda m: m.set_value(v_at(k.get_value())))   # the value only, never the place
        self.play(Create(ax), Create(curve))
        self.add(dot, num)
        self.play(k.animate.set_value(sol.TAU_MS), run_time=3, rate_func=linear)
        dot.clear_updaters(); num.clear_updaters()
```
- `np.interp` is exact only at samples; put the marked constant in the trace's `t` array
  (`np.union1d(ts, [TAU_MS])`) or use the closed form.
- `DecimalNumber` drops spacing written inside `unit` (`r"\,\text{ms}"` shows "65.0ms"); the gap
  comes only from `unit_buff_per_font_unit` (0.003 is a normal space).
- `trace()` gives numpy arrays for lists of numbers, so `T["v"] * 2` and `T["t"][-1]` work.
- `rate_func=linear` sweeps at a steady speed; the default `smooth` eases in and out.
- The trace comes from the solution: `edpipe_trace.save(__file__, t=T_MS, v=V)` under
  `if __name__ == "__main__":`. The build reruns the solution when the trace is stale.

---

## 7. Tested patterns (`examples/reference_examples.py`)
| Scene | Shows |
|---|---|
| `TextAndMath` | Multi-part `MathTex`, colouring a part, `Circumscribe` |
| `Derivation` | `TransformMatchingTex` between matching parts |
| `NormalArea` | `Axes`, a scipy PDF, a shaded area, a computed label |
| `PoissonBars` | Bars rebuilt by `always_redraw` + `ValueTracker` (scipy-free closure) |
| `MarkovChain` | Hand-built state diagram + `Matrix` |
| `PmfTable` | `MathTable` with row labels, one cell highlighted |
| `ZoomIn` | `MovingCameraScene` zoom and restore |

---

## 8. Common errors
| Symptom | Fix |
|---|---|
| `NameError: ShowCreation / TextMobject / GraphScene` | Old manimlib API: `Create`, `Text`/`Tex`, `Axes` |
| `LaTeX compilation error` | Raw string, balanced braces, escape `%`/`&`/`_` in `Tex`. Log in `media/Tex/` |
| Stray "ext" / "imes" in LaTeX | Non-raw string. Use `r"..."` |
| `TypeError: ... numpy.vectorize ...` | scipy inside an updater (§6) |
| Old object reappears after a transform | Transform vs ReplacementTransform (§5) |
| Text touching text | Move one apart. A `Matrix` with fractions needs `v_buff=1.4` or more; fade a title out before new working |
| A line passes through text | Move the label beside the line, outside the chart or at the arrow's end. Don't hide it behind a background box |
| A label riding a moving dot or arrow gets crossed | Keep a live readout in a fixed spot clear of the axes (e.g. `move_to(ax.c2p(...))` in an empty corner of the plot); let the updater set only its value |
| Text cut off by the frame | Check `width` against 14.2 and `height` against 8 (§2) |
| Text too small | Split the text or formula over two lines or screens |
| Maths as code in `Text` | Write it with `MathTex` |
| A live number stops near, not at, the marked value | Rounded indexing or a missing sample (§6) |
| `Code(code=...)` unexpected keyword | `code_string=` |
| Rendering slow | Draft with `-ql`; a heavy `always_redraw` is the usual cause (§6) |
| Change not showing | Cache: `--disable_caching` |
| Windows: `python3` opens the Store | A stub; the scripts use the venv's `python.exe` |
| Windows: every `MathTex` fails with an 8.3 path (`C:/Users/ABCDEF~1/...`) | LaTeX reads `~` as a space. Use the long path |
| Windows: `~/.edpipe` not found | Use `$USERPROFILE/.edpipe`; the scripts do |
| Windows: ffmpeg `drawtext` draws nothing | No fontconfig: `fontfile=C\:/Windows/Fonts/arial.ttf`; `check_video.sh` does |
| macOS: `ffmpeg: command not found` | Run it through `_env.sh` (keg-only `ffmpeg-full`) |
