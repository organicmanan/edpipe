---
name: edpipe
description: Turns a question sheet (or a single maths, statistics, physics, circuits or other quantitative problem) into a narrated Manim study video in the style of 3Blue1Brown and Khan Academy - the actual problem drawn, the picture transforming into the working, time spent where the difficulty is. Use when the user asks for a study, revision or explainer video of problems they must be able to solve themselves.
---

# edpipe: a question sheet → a narrated video that gets you exam-ready

**The bar:** after one viewing, a beginner solves unseen variants of every question on the sheet,
and it took no longer than studying a good written answer. Check it with the blind exam test
(`references/benchmark.md`) rather than assuming it. Study videos lose to a plain-text answer through teasers, forced
analogies, silent walls of text and the same time for every question. Every rule below exists to
prevent one of those.

## The shape of every video
One Manim scene per section, named `S01_...`, `S02_...` in viewing order. One section per question
(split a long one). There is no fixed opening: the first section IS the first question.

Each section:
1. **The question on screen within 5 s** (`self.question(...)` marks it exempt from the word limit).
2. **Draw the actual problem**: the chain, the circuit, the field, the data. Not an analogy.
3. **Work it with the question's own numbers**, the picture transforming step by step into the
   working. Then, if the method is new, replay the same steps with symbols. Name the idea last.
4. **The answer**, boxed, with its exact value.

Time follows difficulty. Each section declares `NEW = [...]`, the new concepts it teaches
(`[]` for a lookup or routine computation). The build allows 30·n to 45 + 75·n seconds at
`medium` pace (a slower pace raises the ceiling, `fast` lowers both): a lookup is under 45 s; a
question that introduces six ideas gets several minutes of small visual steps.

## Workflow
0. **Ask first, in one go** (AskUserQuestion, before anything else):
   - **Final render:** 720p (default) or 1080p.
   - **Pace:** ultra-beginner (slowest, nothing assumed) / beginner / medium / fast (revision).
   - **Narration:** on = spoken + captions on screen; off = text bubbles only, no sound.
   - **Starting point** (free text): what the learner already knows, what the lesson may assume.
   - Also ask, if not already clear: the **goal** (exam and date, which questions must be solved)
     and, with narration on, the **voice** (default `af_heart`; `bf_emma` British, `am_michael` male).

   Write the answers to `lessons/<id>_brief.json` (format in `scripts/edpipe_brief.py`):
   `{"quality": "720p", "pace": "beginner", "narration": true, "captions": true,
   "baseline": "...", "goal": "...", "voice": "af_heart"}`. The baseline decides where section 1
   starts and what is never explained; the pace and narration are applied by the kit and the build
   on their own. One lesson source renders either way: changing the brief re-renders, nothing else.
1. **Toolchain:** `bash <skill>/scripts/setup.sh --check`. If something is missing, tell the user
   what, and ask before running `setup.sh`.
2. **Get the exact questions** from the user's own source, and the official answers if any. Copy
   word for word. If anything is unreadable, ask. The edpipe venv reads both kinds of sheet:
   `pypdf` for a PDF (`PdfReader(path).pages[i].extract_text()`) and `python-docx` for Word
   (`Document(path).paragraphs`); if the text comes out garbled, look at the page image instead.
3. **Solve in code first:** `lessons/<id>_solution.py` computes every answer exactly (`Fraction`,
   `sympy`, `numpy` for circuits and fields) and `assert`s each against the official answer. It
   also computes every quantity the picture will show (currents, node voltages, field samples,
   operating points, read counts). If an official answer is wrong, say so in the video and report.
4. **Storyboard = the lesson skeleton** (`references/storyboard.md`): write `lessons/<id>.py`
   with one header per question in the docstring (answer, `NEW` with weights, budget, picture and
   zones, colours, wrong move, check) and, per section, its beats in order: a `# SHOW:` comment
   (what changes `<-` where each new number comes from) over the exact spoken line in
   `with self.voice("..."): pass`. Run `build_video.sh lessons/<id>.py --script` (seconds: line
   lengths, captions, budgets; it also starts the narration's synthesis in the background) and fix
   what it lists. Then **one** fresh sub-agent critiques the whole file (brief in
   `references/storyboard.md`); fix its BLOCKERs; only a section with 3+ BLOCKERs gets one more look.
   Run `--script` once more after the fixes: it also numbers every beat (`pass  # @12`).
5. **Fill in the animations** under the same lines: read the two nearest examples in `examples/`,
   then write what each `# SHOW:` says, in raw Manim plus helpers you write for this video, by beat
   number: write only the new code, `#@ 12` on its own line above each block (`#@ 12 after`,
   `#@ top` for helpers), to `lessons/<id>_fill.py` and run `build_video.sh lessons/<id>.py --fill
   lessons/<id>_fill.py --check` (`references/storyboard.md`). Never retype the skeleton. One fill
   file for the whole lesson or one per section both work. After the fill, fix what the gates list
   in the lesson itself with the Edit tool and run a plain `--check`.
   Import every number from the solution script. Use the frame helpers for the question band and the
   working (`ask`, `area`, `fit`, `column`, `references/manim.md` §0d); the picture
   itself is your own code. Narration on: each line is spoken and captioned in the bottom strip.
   Narration off: the same words as a bubble beside `target` (or in the bottom strip without one),
   held for its reading time. Keep content above y = -2.85: the strip is reserved in both modes.
   Write each section's blocks in one go; write the fill file and change the lesson with the Write and Edit
   tools, never with sed, a heredoc or a Python replace typed into the shell: a backslash in LaTeX
   (`\frac`, `\times`, `\tfrac`) turns into a control character there.
6. **Dry run until the gates pass:** `bash <skill>/scripts/build_video.sh lessons/<id>.py --check`.
   Every section runs at once, about 10-40 s each, and the run prints the time per section. Each
   gate line names the lesson line it fired at and says where both objects are and how far to move
   one: fix every listed line with small edits there, then check once more, instead of fixing one
   line per run or rewriting a section.
7. **Look and fix, per section** (`references/review.md`): draft-render with `-ql`, extract the
   settled frame of each beat (`scripts/frames.py`), a fresh sub-agent with vision reviews them with
   the transcript against the rubric, fix only the failing sections, repeat (at most 3 rounds).
8. **Render:** the same command without a quality flag: it renders at the brief's quality, through
   manim-turbo (parallel, incremental, frame-identical). Output: `videos/<id>.mp4` beside
   `lessons/`, with one chapter per section, plus `videos/<id>.srt` when narrated. Only changed
   sections re-render. A render reads a frozen copy of the lesson (`lessons/.edpipe_snapshot/`),
   so the next section can be written, or a fix made, while a render runs in the background.
9. **Report:** video path and length, gate result, what the review found and fixed, anything
   unverified. When there is time, run the blind benchmark (`references/benchmark.md`).

Several lessons? Start their builds at the same time; they share one machine-wide job limit.

## Updates
If any command (the build, `setup.sh --check`, manim-turbo) prints a line starting with `UPDATE:`,
tell the user once per session, in two lines: the new version, what changed (read the linked
`CHANGELOG.md`), and the update command from that line. Ask before running it; never update in the
middle of a lesson. `python <skill>/scripts/edpipe_update.py --now` checks on demand. The edpipe
update also brings the manim-turbo release it was tested with.

## Rules
- **Draw the thing itself.** An everyday analogy only if the sheet uses one or a hard step truly
  needs it: shown once, mapped part by part, where it breaks said out loud, then dropped.
- **Transform, don't wipe.** At most 2 `clear_screen` per section. Keep earlier working on the
  board, dimmed.
- **Spoken explanation, short labels on screen.** Bubbles 12 words, Text 15 words (both gates).
  Never print the sentence being spoken.
- **Every number comes out of the picture** (`carry`), and **letters replace numbers in place**:
  no second, separate symbolic pass.
- **One colour per quantity,** in the picture and every equation. Never colour for emphasis: one
  sliding box (`spot`), a dim, or a place on the board.
- **One picture, fixed zones, still camera. The question stays on screen** (dimmed while working).
  Equation and picture change in the same beat.
- **One focus at a time;** dim the rest. **Motion only where change is the idea.**
- **The hard step gets real time:** a reduced case first, then many one-change beats; **the
  tempting wrong move named and shown failing on the picture** (`wrong`); **the answer put back
  on the picture as a check** (`check`); **a silent hold** (`hold`); the result read in words on
  the board. Recipe: `references/storyboard.md`, "The hard step".
- **Easy goes fast.** Never explain what the viewer already knows.
- **Define on first use, in the narration or a label** at the moment the symbol matters.
- **Exact answers.** `≈` for rounded values, `=` only for exact ones.
- **Never silence a gate:** no `known()` for an untaught symbol, no text under size 22, no hidden
  objects, no fake `NEW` to stretch a budget. Fix the cause.
- Circuits, fields, GPUs, anything: write it in raw Manim. There is no component library on
  purpose; copy and adapt the ~10-line helpers in the examples.
- The user's own instructions override all of this.

## The gates (`GATES FAILED`, exit code 2)
The build lists every defect a machine can catch: something cut off by the frame or covering the
section label; two pieces of text touching; a line, curve, grid line, chart rim or arrowhead
running through a label (move it, or back it: `label.add_background_rectangle()`); a Greek letter or sign shown before it is explained;
`=` in front of a long rounded decimal; a bubble over 12 words, a voice line over 25 or a Text over
15; a bubble covering anything; anything in the caption strip; a section that does not declare
`NEW`, or runs outside its time budget; more than 2 screen wipes in a section; the question
removed or faded out; a section with `NEW` that never calls `wrong`, `check` and `hold`; a moving
camera without `CAMERA_REASON`. Apart from those three calls, no gate requires a teaching device. A render error is exit code 1.

## Files (`<skill>` = this folder)
- `scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--fill <file>] [--script|--check] [--all] [--sheet] [--pages]`:
  the only build command. The flag overrides the brief's quality (`-ql` for drafts). `--fill`:
  `scripts/edpipe_fill.py`.
- `scripts/edpipe_brief.py`: the brief's format, the pace profiles, quality flags.
- `scripts/edpipe_post.py`: chapters and the `.srt`, after the join.
- `scripts/edpipe_kit.py`: `LessonScene` (gates, bubbles, voice, `question`), the frame (`ask`,
  `area`, `fit`, `column`), optional helpers `say`, `define`, `steps`, `remember`, `method`, `note`, `recap`, `clear_screen`.
- `scripts/edpipe_voice.py`: offline narration (Kokoro), cached per line; `EDPIPE_VOICE=off` for
  silent drafts.
- `scripts/frames.py`: settled frame of each beat, for the review loop.
- Rendering: [manim-turbo](https://github.com/organicmanan/manim-turbo) (installed by `setup.sh`);
  `render_sections.py` + `edpipe_fast.py` are the fallback and run `--check`.
- `references/manim.md`: **read §0 before writing a scene**; §1–§10 tested Manim 0.22.1 notes;
  §11 checklist.
- `references/storyboard.md`, `references/review.md`, `references/benchmark.md`.
- `examples/`: annotated gold scenes, every beat with its `# WHY:`. `two_red_balls` is a whole
  lesson (brief, sections, voice lines, gates). The drawing patterns are plain Manim scenes, each
  driven by its `_solution.py`: circuits (`circuit_ce_amp`, `circuit_opamp`,
  `circuit_diode_loadline`), `rc_phasor`, `efield_gauss`, `gpu_matmul`; preview one with
  `manim-turbo render examples/<name>.py -q l`. `reference_examples.py`: small raw patterns.

All scripts are bash; on Windows run them from Git Bash. Works on Windows (x64, ARM64) and macOS
(Apple Silicon, Intel). Install: `curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh |
bash -s -- --setup`.
