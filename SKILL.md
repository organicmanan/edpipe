---
name: edpipe
description: Turns a question sheet, a set of exam material (sheets, previous-year questions, a theory PPT, bullet tutorials) or a question or topic the learner wants to truly understand into narrated Manim study videos - the actual problem drawn, every term said in plain words, the solution as a few named steps, time spent where the difficulty is. Two modes - Cram (exam tomorrow) and Long road (own it from scratch). Use when the user asks for a study, revision, cram or explainer video of maths, statistics, physics, circuits, chemistry or computing they must be able to solve or explain themselves.
---

# edpipe: material → narrated videos that make you able to do it yourself

**The bar:** the video beats a chatbot answer on the same material: fewer doubts left over, in less time. A doubt the learner still has to ask an LLM after watching is a defect in the video. When a video loses, find the defect and fix it; never conclude that text wins. Check it with the doubt replay (`bench/doubt_replay.md`), the long-road check (`bench/long_road.md`) and the exam test (`references/benchmark.md`) rather than assuming it. Study videos lose to text for these reasons:
- an undefined word, or a letter whose role is unsaid
- a missing step or a missing method
- work done before it is needed
- a teaser, a forced analogy, or a silent wall of text
- the same time for every step

Every rule below prevents one of those.

## Two modes (the learner picks)
- **Cram: exam tomorrow.** *Got it* means "I can do this question tomorrow with new numbers, with full confidence."
  - Teach exactly what the material's questions need, in order of marks.
  - Each solution is a few named **dots**.
  - Plain algebra; a picture only at the hard step.
  - Then 1–2 exam-style variants. Nothing harder.
- **Long road: own it.** *Got it* means "I can replay the picture in my head, explain it to a five-year-old, and solve hard (JEE Advanced-level) questions without stress."
  - Every idea is earned from a problem that needs it. Full rigour, nothing ornamental.
  - Each idea gets one core picture and one kid-language sentence.
  - Code from scratch where it fits.
  - Hard questions come after the video, never before.

The mode belongs to the request, not the subject: the same rain question can be either. The rules for each mode are in `references/storyboard.md`, "Cram" and "Long road".

## The shape of every video
- **Sections.** One Manim scene per section, named `S01_Q1_...`, `S02_Q2_...` in viewing order. The `Q<n>` tag says which question a section belongs to; a long question can span several sections. A long-road idea with no question number drops the tag (`S03_Gradient`).
- **No fixed opening.** The first section IS the first question (cram) or the first problem (long road).

Each section:
1. **The question or problem on screen within 5 s** (`self.ask(...)`).
2. **Cram: the dots.** The solution as 3–6 named steps in plain words, shown dim at the start (`self.dots`). The current one is lit while it is worked, and all of them stay on screen at the end.
3. **Draw the actual problem**: the chain, the circuit, the field, the data, the bundle of random curves. Not an analogy.
4. **Work it with the question's own numbers.** Every term gets a plain sentence the moment it first matters, and every letter is labelled fixed or random when it appears. Nothing is computed before the step that needs it. Then, if the method is new, the numbers turn into symbols in place.
5. **The answer**, boxed, with its exact value.

Time follows difficulty. Each section declares `NEW = [...]`, the new concepts it teaches (`[]` for a lookup or routine computation). The build allows 30·n to 45 + 75·n seconds at `medium` pace (a slower pace raises the ceiling, `fast` lowers both).

## Workflow
0. **Ask first** (AskUserQuestion, one go, then one short follow-up for the checks):
   - **Mode:** Cram (exam tomorrow) or Long road (own it).
   - **Material:** the sheet, PDFs, PPT or Word files, previous-year questions, a question, or a topic.
     - Cram: which sheets or questions must be done, if not all.
     - Long road: a small question (one video) or a topic (a series).
   - **Render:** 720p (default) or 1080p; voice on (spoken plus captions) or off (text bubbles, no sound). With voice: `af_heart` (default), `bf_emma` (British) or `am_michael` (male).
   - **Videos:** all questions in one video, one video per question, or only some questions.
   - **Pace:** ultra-beginner / beginner (default) / medium / fast (revision).

   **Baseline:** run `python <skill>/scripts/edpipe_learner.py owned` first. Every idea listed there is assumed by name and never asked about or taught again. For each prerequisite the material needs that is not on the list:
   - Ask one tiny **check question** that shows whether the learner can do it, e.g. "What is the mean of a die roll?" or "d/dx of sin(x²)?". Never ask "do you know X?".
   - Ask at most 3 checks in cram, or offer "starting from zero". Ask as many as needed on the long road. One AskUserQuestion of up to 4 checks per round.
   - For a correct answer, run `edpipe_learner.py own "<idea>" --how "check: <question>"`.
   - A wrong or skipped answer goes into the plan's "will teach" list.

   **The plan:** show it in at most 8 lines, then wait for the learner to say go or change one thing:
   - mode
   - "assumed known" (from the owned file and the checks)
   - "will teach"
   - the order of questions (cram: by marks; previous-year questions say what is asked most)
   - the dots of each question (cram), or the series split (long road)
   - the planned videos

   Write `lessons/<id>_brief.json` (format in `scripts/edpipe_brief.py`):
   ```json
   {"mode": "cram", "quality": "720p", "pace": "beginner", "narration": true, "captions": true,
    "baseline": "...", "goal": "...", "voice": "af_heart", "videos": "one", "only": []}
   ```
   - `mode`: `"cram"` or `"long"` (long road).
   - `videos`: `"one"` or `"each"` (one video per question).
   - `only`: a subset such as `["Q2", "Q5"]`, or `"S03"` for an untagged section. Only the chosen
     sections are rendered and joined; every section is still checked.

   One lesson source renders any way. Changing pace, voice, narration or captions re-renders; changing `videos` or `only` only re-joins.
1. **Toolchain:** `bash <skill>/scripts/setup.sh --check`. If something is missing, tell the user what, and ask before running `setup.sh`.
2. **Get the exact material** from the user's own files, and the official answers if any. Copy questions word for word; if anything is unreadable, ask. The edpipe venv reads:
   - PDF: `pypdf` (`PdfReader(path).pages[i].extract_text()`)
   - Word: `python-docx` (`Document(path).paragraphs`)
   - PowerPoint: `python-pptx` (`Presentation(path).slides`, each shape's `.text_frame.text`)
   - If the text comes out garbled, or a page is a scan, look at the page image instead.

   For cram:
   - **Theory slides:** keep only what the questions use.
   - **Previous-year questions:** note how each question type is twisted. That decides the variants and the order.
   - **Bullet tutorials** with no solutions are solved in step 3 like any sheet.

   For a long-road topic, write the series plan: the ideas in order, split where one idea needs another, at most about 6 new concepts per video. Render video 1 first.
3. **Solve in code first:** `lessons/<id>_solution.py` computes every answer exactly (`Fraction`, `sympy`, `numpy` for circuits and fields) and `assert`s each against the official answer.
   - It also computes every quantity the picture will show, and the answers to the cram variants and the long-road questions.
   - If an official answer is wrong or a question has a typo, say so in the video and in the report.
   - The cram variants and the long-road questions go on the revision sheet with `note("practice",
     "<question> Answer: <answer>")`, and the identities used with `note("toolkit", ...)`.
   - **Chemistry and other facts that code cannot compute:** list each one in the solution file as `FACTS = {"claim": "source (book, page or URL)"}`. A fact with no source is not used.
4. **Storyboard = the lesson skeleton** (`references/storyboard.md`). Write `lessons/<id>.py`:
   - The docstring has one header per question: answer, `NEW` with weights, budget, the mode's fields (cram: dots, terms, letters, shortcuts, variants; long road: problem first, core picture, kid line, code, questions after), picture and zones, colours, wrong move, check.
   - Each section has its beats in order: a `# SHOW:` comment (what changes `<-` where each new number comes from) over the exact spoken line in `with self.voice("..."): pass`.

   Then:
   1. Run `build_video.sh lessons/<id>.py --script`. It takes seconds: line lengths, captions, budgets. It also starts the narration's synthesis in the background. Fix what it lists.
   2. **One** fresh sub-agent critiques the whole file (brief in `references/storyboard.md`); fix its BLOCKERs. Only a section with 3+ BLOCKERs gets one more look.
   3. Run `--script` once more after the fixes; it also numbers every beat (`pass  # @12`).
5. **Fill in the animations** under the same lines:
   - Read the two nearest examples in `examples/`.
   - Write what each `# SHOW:` says, in raw Manim plus helpers you write for this video, by beat number. Write only the new code, with `#@ 12` on its own line above each block (`#@ 12 after`, `#@ top` for helpers), to `lessons/<id>_fill.py`.
   - Run `build_video.sh lessons/<id>.py --fill lessons/<id>_fill.py --check` (`references/storyboard.md`). Never retype the skeleton. One fill file for the whole lesson, or one per section, both work.
   - After the fill, fix what the gates list in the lesson itself with the Edit tool, and run a plain `--check`.

   Further rules:
   - Import every number from the solution script.
   - Use the frame helpers for the question band, the dots and the working (`ask`, `area`, `fit`, `column`, `dots`; `references/manim.md` §0d). The picture itself is your own code.
   - Narration on: each line is spoken and captioned in the bottom strip. Narration off: the same words appear as a bubble beside `target` (or in the bottom strip without one), held for its reading time. Keep content above y = -2.85: the strip is reserved in both modes.
   - Write each section's blocks in one go. Write the fill file and change the lesson with the Write and Edit tools, never with sed, a heredoc or a Python replace typed into the shell: a backslash in LaTeX (`\frac`, `\times`, `\tfrac`) turns into a control character there.
6. **Dry run until the gates pass:** `bash <skill>/scripts/build_video.sh lessons/<id>.py --check`.
   - Every section runs at once, about 10–40 s each, and the run prints the time per section.
   - Each gate line names the lesson line it fired at, says where both objects are, and says how far to move one.
   - Fix every listed line with small edits there, then check once more. Don't fix one line per run, and don't rewrite a section.
7. **Look and fix, per section** (`references/review.md`):
   1. Draft-render with `-ql`.
   2. Extract the settled frame of each beat (`scripts/frames.py`).
   3. A fresh sub-agent with vision reviews the frames with the transcript against the rubric.
   4. Fix only the failing sections, and repeat (at most 3 rounds).
8. **Render:** the same command without a quality flag. It renders at the brief's quality through manim-turbo (parallel, incremental, frame-identical).
   - Output: `videos/<id>.mp4`, or `videos/<id>_Q<n>.mp4` per question with `"videos": "each"`. Each video has one chapter per section, plus a `.srt` beside it when narrated.
   - Only changed sections re-render.
   - A render reads a frozen copy of the lesson (`lessons/.edpipe_snapshot/`), so the next section can be written, or a fix made, while a render runs in the background.
9. **Report:** the video paths and lengths, the gate result, what the review found and fixed, and anything unverified.
   - On the long road, give the questions-after in chat (they are on the revision sheet with `--sheet`). For each one the learner solves, run `edpipe_learner.py own "<idea>" --how "<lesson>: <question>"`.
   - Then offer the **optional review**: "Anything confusing, slow, ugly, or a doubt you still had?" Save the answer word for word with `python <skill>/scripts/edpipe_learner.py review <id> "<text>"`. It is committed and pushed to the edpipe repo, so every machine has it.

Several lessons? Start their builds at the same time; they share one machine-wide job limit.

## Updates
- **When a command prints `UPDATE:`.** If any command (the build, `setup.sh --check`, manim-turbo) prints a line starting with `UPDATE:`, tell the user once per session, in two lines: the new version and what changed (read the linked `CHANGELOG.md`), and the update command from that line. Ask before running it, and never update in the middle of a lesson.
  - `python <skill>/scripts/edpipe_update.py --now` checks on demand.
  - The edpipe update also brings the manim-turbo release it was tested with.
  - An update keeps the learner's files: `learner/` commits are rebased on top of it.
- **When improving edpipe itself** (a new release), first run `python <skill>/scripts/edpipe_learner.py reviews`.
  - Every open review becomes a rule, a gate or a fix in the skill: what failed once must not be possible again.
  - Then mark it handled: `edpipe_learner.py done <file> <version> "<what changed>"`.
  - The changelog names the reviews each release handled.

## Rules
- **Every term gets a plain sentence before its symbol,** at the moment it first matters, in the narration or a label (`define`). That includes words the sheet takes for granted (WSS, autocorrelation, tau).
- **Every letter is labelled fixed (a constant) or random** when it first appears. Say why only random letters go inside E[ ] or an average.
- **Every shortcut comes with its condition:** "E[AB] = E[A]E[B] because A and B are independent". Never "always".
- **Compute nothing before the step that needs it.** If a value will be needed later, compute it then.
- **The method before the arithmetic.** When questions share a procedure (a test, a classification, a recipe), it goes on screen as the dots first, with its stop conditions and edge cases. Every question then runs it.
- **Draw the thing itself.** Use an everyday analogy only if the sheet uses one, or a hard step truly needs it (or, on the long road, as the one kid sentence): shown once, mapped part by part, where it breaks said out loud, then dropped.
- **Transform, don't wipe.** At most 2 `clear_screen` per section. Keep earlier working on the board, dimmed.
- **Spoken explanation, short labels on screen.** Bubbles 12 words, Text 15 words (both gates). Never print the sentence being spoken.
- **Every number comes out of the picture** (`carry`), and **letters replace numbers in place**: no second, separate symbolic pass.
- **One colour per quantity,** in the picture and every equation. Never colour for emphasis: one sliding box (`spot`), a dim, or a place on the board.
- **One picture, fixed zones, still camera. The question stays on screen** (dimmed while working). Equation and picture change in the same beat.
- **One focus at a time;** dim the rest. **Motion only where change is the idea.**
- **The hard step gets real time:**
  - a reduced case first, then many one-change beats
  - **the tempting wrong move named and shown failing on the picture** (`wrong`), when a learner would really be tempted. If no such move exists, say why in `NO_WRONG = "..."`.
  - **the answer put back on the picture as a check** (`check`)
  - **a silent hold** (`hold`)
  - the result read in words on the board

  Recipe: `references/storyboard.md`, "The hard step".
- **Easy goes fast.** Never explain what the viewer already owns (`learner/owned.md`, the checks).
- **The whiteboard-era teacher, in the voice** (the look stays Manim):
  - say each decision before the step ("I want the mean, so…")
  - call routine steps easy
  - give the hard step a plain reason
  - aim difficulty words at the material, never at the learner
  - no jokes, praise or hooks
- **Exact answers.** `≈` for rounded values, `=` only for exact ones.
- **Never silence a gate:** no `known()` for an untaught symbol, no text under size 22, no hidden objects, no fake `NEW` to stretch a budget, no `NO_WRONG` when a real tempting mistake exists. Fix the cause.
- Circuits, fields, GPUs, molecules, anything: write it in raw Manim. There is no component library on purpose; copy and adapt the ~10-line helpers in the examples.
- The user's own instructions override all of this.

## The gates (`GATES FAILED`, exit code 2)
The build lists every defect a machine can catch:
- something cut off by the frame or covering the section label
- two pieces of text touching
- a line, curve, grid line, chart rim or arrowhead running through a label (move it, or back it: `label.add_background_rectangle()`)
- a Greek letter or sign shown before it is explained
- `=` in front of a long rounded decimal
- a bubble over 12 words, a voice line over 25 or a Text over 15
- a bubble covering anything
- anything in the caption strip
- a section that does not declare `NEW`, or runs outside its time budget
- more than 2 screen wipes in a section
- the question removed or faded out
- a section with `NEW` that never calls `check` and `hold`, or `wrong` (unless `NO_WRONG` says why)
- a dot list outside 2–7 steps, or taller than its region
- a moving camera without `CAMERA_REASON`

Apart from those calls, no gate requires a teaching device. A render error is exit code 1.

## Files (`<skill>` = this folder)
- `scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--fill <file>] [--script|--check] [--all] [--sheet] [--pages]`: the only build command.
  - The flag overrides the brief's quality (`-ql` for drafts).
  - The brief's `videos` and `only` choose the output videos.
  - `--fill`: `scripts/edpipe_fill.py`.
- `scripts/edpipe_brief.py`: the brief's format, the modes, pace profiles, quality flags, and the question groups.
- `scripts/edpipe_learner.py`: the learner's memory in `learner/` (`owned.md`, `reviews/`), synced through the edpipe GitHub repo.
- `scripts/edpipe_post.py`: chapters and the `.srt`, after the join.
- `scripts/edpipe_kit.py`: `LessonScene` (gates, bubbles, voice, `question`), the frame (`ask`, `area`, `fit`, `column`, `dots`), and optional helpers `say`, `define`, `steps`, `remember`, `method`, `note`, `recap`, `clear_screen`.
- `scripts/edpipe_voice.py`: offline narration (Kokoro), cached per line. `EDPIPE_VOICE=off` for silent drafts.
- `scripts/frames.py`: the settled frame of each beat, for the review loop.
- Rendering: [manim-turbo](https://github.com/organicmanan/manim-turbo), installed by `setup.sh`. `render_sections.py` + `edpipe_fast.py` are the fallback and run `--check`.
- `references/manim.md`: **read §0 before writing a scene**. §1–§10 are tested Manim 0.22.1 notes; §11 is a checklist.
- `references/storyboard.md`, `references/review.md`, `references/benchmark.md`.
- `examples/`: annotated gold scenes, every beat with its `# WHY:`.
  - `two_red_balls` is a whole lesson (brief, sections, voice lines, gates).
  - The drawing patterns are plain Manim scenes, each driven by its `_solution.py`: circuits (`circuit_ce_amp`, `circuit_opamp`, `circuit_diode_loadline`), `rc_phasor`, `efield_gauss`, `gpu_matmul`.
  - Preview one with `manim-turbo render examples/<name>.py -q l`.
  - `reference_examples.py`: small raw patterns.

All scripts are bash; on Windows, run them from Git Bash. Works on Windows (x64, ARM64) and macOS (Apple Silicon, Intel). Install: `curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash -s -- --setup`.
