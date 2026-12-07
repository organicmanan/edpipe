---
name: edpipe
description: The user gives a question and how it should be taught; edpipe builds a narrated Manim video of it, rendered by manim-turbo and voiced by Kokoro, with motion driven by values, layout checks, and every number computed by a solution script. Use when the user asks for a Manim or explainer video of maths, physics, circuits or computing.
---

# edpipe: a question and how to teach it → a narrated Manim video

edpipe is tooling. It has **no teaching rules**. The user says what to teach and how, for each
question. Follow that direction exactly. When it is unclear, ask; do not fill the gap with a
teaching style of your own.

## Workflow
0. **Toolchain:** `bash <skill>/scripts/setup.sh --check`. If something is missing, say what, and ask before running `setup.sh`.
1. **Ask** (AskUserQuestion, one round, exactly two questions):
   - **Quality:** 720p, 1080p or 4K (1080p and 4K render at 60 fps; 4K takes about 2.4x the 1080p time).
   - **Narration:** on (Kokoro voice `af_heart`, with captions) or off (silent: each spoken line is shown as plain text in the bottom strip, or as a bubble beside its `target=` when given).

   The question and the teaching direction come from the user's message. If either is missing, ask for it.
2. **Read the material.** Copy questions word for word; if anything is unreadable, ask. The edpipe venv reads:
   - PDF: `pypdf` (`PdfReader(path).pages[i].extract_text()`)
   - Word: `python-docx` (`Document(path).paragraphs`)
   - PowerPoint: `python-pptx` (`Presentation(path).slides`, each shape's `.text_frame.text`)
   - If the text comes out garbled, or a page is a scan, look at the page image instead.
3. **Brief:** write `lessons/<id>_brief.json` as `{"quality": "720p", "narration": true}`. Nothing else goes in it.
4. **Solution:** `lessons/<id>_solution.py` computes every number the video shows (`Fraction`, `sympy`, `numpy`) and asserts each one. For a moving picture, save its arrays under `if __name__ == "__main__":` with `edpipe_trace.save(__file__, xs=..., ys=...)`, and run the script with the edpipe venv: `(. <skill>/scripts/_env.sh; PYTHONPATH=<skill>/scripts "$EDPIPE_PY" lessons/<id>_solution.py)`. The lesson reads them with `self.trace()`.
5. **Lesson:** `lessons/<id>.py`, one `LessonScene` subclass per section (`S01_...`, `SECTION = "chapter title"`), each spoken line as `with self.voice("...") as v:` around its animation (`v.duration`, `v.remaining` seconds, `v.frac(0.5)` to time a `run_time` to the line). Write it with the Write and Edit tools, never through a shell string (a backslash in LaTeX becomes a control character there).
6. **Gates:** `bash <skill>/scripts/build_video.sh lessons/<id>.py --check` until it prints that the gates passed. Fix every listed line before the next run.
7. **Draft:** `build_video.sh lessons/<id>.py -ql`. Send the user the video path.
8. **Notes and final:** fix what the user's notes ask for and re-render; just the changed sections re-render. Repeat as the user asks. Then render without a quality flag (the brief's quality) and send the final video.

Output: `videos/<id>.mp4` with one chapter per section, and `videos/<id>.srt` when narrated.

## Gates (`GATES FAILED`, exit code 2)
Layout checks, each listed with the lesson line it fired at:
- something cut off by the frame, or covering the section label
- two pieces of text touching
- a line, curve or arrowhead running through a label (move it, or back it: `label.add_background_rectangle()`)
- text that would render under size 22
- a bubble covering anything
- a spoken line needing more than 2 caption lines; anything in the caption strip

Animations running past their spoken line print a WARNING. A render error is exit code 1.

**Never silence a gate: fix the cause.** No hidden objects, no text under 22.

## Commands
`bash <skill>/scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--check] [--all]`
- no flag: render at the brief's quality; `-ql` 480p draft, `-qm` 720p, `-qh` 1080p60, `-qk` 4K
- `--check`: every gate, no frames drawn
- `--all`: re-render every section, not just the changed ones

A render reads a frozen copy (`lessons/.edpipe_snapshot/`), so work can go on during it. Several lessons can build at once; they share one machine-wide job limit.

## Motion driven by values
Tie the picture to a number (`ValueTracker`) and redraw it from that number (`always_redraw` or `add_updater`), so it changes continuously. `self.readout(label, value_fn, decimals=2, font_size=30, color=WHITE)` is a `MathTex` label plus a `DecimalNumber` that follows `value_fn` every frame. `clear_screen()` clears updaters itself; before a manual `FadeOut` of an updating object, call `clear_updaters()`. Arrays come from the solution's trace (the build reruns the solution when the trace is stale). The pattern, with a tested example: `references/manim.md`, "Motion driven by values".

## Updates
When a command prints `UPDATE:` (the build, `setup.sh --check`, manim-turbo): tell the user once per session, in two lines, the new version and what changed (read the linked `CHANGELOG.md`), and the update command from that line. Ask before running it, and never update in the middle of a lesson. `python <skill>/scripts/edpipe_update.py --now` checks on demand. The update also brings the manim-turbo release it was tested with.

## Files (`<skill>` = this folder)
- `scripts/build_video.sh`: the one build command (gates, render, join, chapters, captions).
- `scripts/edpipe_brief.py`: the brief (quality, narration).
- `scripts/edpipe_kit.py`: `LessonScene` (`SECTION`, `voice`, `say`, `area`, `fit`, `column`, `clear_screen`, `readout`, `trace`), `Region`/`Column`, `wrap_text`, `TextBubble`, `assert_no_overlaps`, `MIN_FONT`.
- `scripts/edpipe_trace.py`: `save()` for the solution script, `load()` behind `self.trace()`.
- `scripts/edpipe_voice.py`: offline narration (Kokoro), cached per line.
- `scripts/edpipe_post.py`: chapters and the `.srt`, after the join.
- `scripts/check_video.sh videos/<id>.mp4`: contact sheets of frames, for a visual check.
- Rendering: [manim-turbo](https://github.com/organicmanan/manim-turbo), installed by `setup.sh`. `render_sections.py` + `edpipe_fast.py` are the fallback and run `--check`.
- `references/manim.md`: tested Manim 0.22.1 notes and the motion pattern. Read it before writing a scene.
- `examples/`: working scenes to copy from: `value_motion` (a whole lesson: tracker, redrawn pictures, live readouts), circuits (`circuit_ce_amp`, `circuit_opamp`, `circuit_diode_loadline`), `rc_phasor`, `efield_gauss`, `gpu_matmul`, `reference_examples.py`. Preview one with `(. <skill>/scripts/_env.sh; cd <skill>/examples; EDPIPE_FAST=0 PYTHONPATH=../scripts "$EDPIPE_PY" -m manim_turbo render <name>.py -q l)` (add `--all` for a file with several scenes; `EDPIPE_FAST=0` because manim-turbo brings its own speed-ups, as `build_video.sh` does); `value_motion` needs its solution run first.

All scripts are bash; on Windows, run them from Git Bash. Works on Windows (x64, ARM64) and macOS (Apple Silicon, Intel). Install: `curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash -s -- --setup`. The user's own instructions override all of this.
