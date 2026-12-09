# Changelog

Newest first. Each entry says what changed, whether you need to do anything, and whether lessons
you already made still build. Written to be read by people and by AI agents relaying an update.

## 3.0.1
- **Faster rebuilds.** A section re-renders only when code it actually uses changes: its own
  code, the helpers, constants and base classes it reaches, imports, and top-level statements
  such as `config.x = ...`. Comments, blank lines and formatting never re-render anything. On a
  5-section lesson, editing a shared base class used by 3 sections now re-renders those 3
  (was all 5), and editing a helper used by one section re-renders just that one.
- Measured: edpipe's own build overhead over calling manim-turbo directly is about 3 s per build
  (26 s vs 23 s fresh at 720p). The 2x render time in the 3.0.0 benchmark came from full
  re-renders after shared-code edits, which this fixes.
- Nothing to change in your lessons. The first build after updating renders every section once.

## 3.0.0
- **Why.** A blind benchmark (one RC charging question, narration off, the same builder model,
  a blind judge) scored plain Manim + manim-turbo **79.7** and edpipe 2.0.x **61.0**. A review
  traced every fault to edpipe's own kit or docs:
  - readouts snapped to the nearest trace sample (the `int(round(k))` pattern in the docs and the
    `value_motion` example), so the dot stopped at 65.0 ms / 8.99 V instead of the exact tau;
  - narration off showed every spoken line as plain text (raw "v_C") held for a reading time:
    3 s of animation became 16 s;
  - a forced grey section header and caption strip left no freedom of layout;
  - the crossing gate let through labels with `add_background_rectangle()` (and the docs told
    agents to add one), strokes at opacity 0.4 or less, and crossings between its few samples;
  - about 35 KB of required reading.
  What earned credit was the solution script (every number right) and the turbo builds.
- **3.0.0 is plain Manim plus three things:** the solution script with asserts, manim-turbo
  incremental builds, and narration sync (Kokoro). No layout checker: the 2.x gates are gone, and
  `--check` with them.
- **Narration/caption sync check:** a narrated build checks the `.srt` against the finished video's
  audio (ffmpeg silencedetect). Every caption must start and end where its speech does (within
  0.25 s) and no speech may run uncaptioned; otherwise `SYNC FAILED`, exit 3. On its own:
  `edpipe_post.py --sync <video.mp4> <video.srt>`. The lesson API is `Narrated` + `voice()` and `trace()`.
- **Narration off does nothing:** no text on screen, no hold, and `v.duration` is 0 (so a
  `run_time` must never be `v.duration` alone). Narration is on when the brief says so and
  `EDPIPE_VOICE` is not `off`. On: the Kokoro line, a wait to the end of the line, and an `.srt`
  sidecar; nothing is burned into the picture.
- **Lessons import `edpipe_kit`** (even silent ones): the render reads a frozen copy, and the
  import is what finds images named by relative paths. A shared base class that another class
  subclasses is not a section.
- **Removed:** `LessonScene`, the section header, the caption strip, bubbles (`TextBubble`, `say`),
  `wrap_text`, reading-time holds, `Region`/`Column`/`area`/`fit`/`column`, `clear_screen`,
  `readout`, the colour constants. `SKILL.md` is one page; `references/manim.md` is less than half
  its old size and holds only tested Manim notes and the motion pattern.
- **Motion:** values come from the closed form or `np.interp` over the trace, and a sweep ends on
  the solution's exact constant (`k.animate.set_value(sol.TAU_MS)`).
- **Narration fixes:** `estimate_duration` hears numbers and single letters the way Kokoro says
  them (16 characters a second; number-heavy lines were estimated up to 28% short). In a
  `Narrated` scene `wait(0)` (e.g. `self.wait(v.until(word))` after the word) does nothing and a
  `run_time` of 0 is one frame, instead of crashing Manim. `trace()` returns numpy arrays.
  `SKILL.md` gives the speaking rate and `speed=` / `EDPIPE_VOICE_SPEED`.
- **Benchmarked against plain Manim + manim-turbo** (same RC question, 3 Opus builds each, blind
  judge): narration off 90.0 vs 88.3, narration on 90.2 vs 89.8. A tie in quality: edpipe 3 is
  the convenience layer (solution-checked numbers, one build command, narration, chapters,
  captions and their sync check), not a quality gain over plain Manim.
- **Migration:** 2.x lessons that use `LessonScene` no longer build. Rewrite each section as a
  plain `Scene` (add `Narrated` for narration), or stay on the last 2.x release, git tag `v2.0.3`.
  Briefs are unchanged.

## 2.0.3
- **Apple Silicon Macs only.** `setup.sh` stops on an Intel Mac with a clear message; the docs say
  so. Windows (x64, ARM64) is unchanged.
- **macOS:** the ffmpeg commands in `references/manim.md` run through `scripts/_env.sh`, which puts
  the keg-only `ffmpeg-full` on PATH (bare `ffmpeg` was "command not found" on a fresh Mac).
- **Windows:** `_env.sh` always puts Gyan's ffmpeg first, even when a slim ffmpeg sits earlier on
  PATH (setup kept saying "Install a full ffmpeg"), and picks the newest of several installs.
  Setup warns that winget's one-time source agreement is answered in the terminal.
- **`check_video.sh`:** the last frame is found in videos under 1 fps.
- **`install.sh`:** the learner-commit test no longer pipes into `grep -q` under pipefail.
- Nothing to change in your lessons.

## 2.0.2
- **`check_video.sh`:** the `CHECK:` line prints a bare page count on macOS (BSD `wc` padded it
  with spaces); the drawtext test no longer reports the filter missing when `grep -q` closes the
  pipe early; it now fails when no contact-sheet pages come out (it printed `CHECK: 0 page(s)` and
  exited 0), and says so on stderr when ffmpeg cannot make them or is not on PATH.
- **`setup.sh`:** the same drawtext test fix, so `--check` no longer reports drawtext missing at
  random, and Windows no longer reinstalls ffmpeg for nothing.
- Nothing to change in your lessons.

## 2.0.1
- **macOS: the full ffmpeg.** Homebrew's plain `ffmpeg` formula is now a slim build without the
  `drawtext` filter. `setup.sh` installs `ffmpeg-full` instead and puts it first on PATH.
  `setup.sh --check` now reports an ffmpeg without drawtext. **Already installed on a Mac?** Run
  `setup.sh` once (or `brew install ffmpeg-full`).
- **Windows:** `setup.sh` installs Gyan's full ffmpeg with winget itself when ffmpeg is missing or
  lacks drawtext, and finds it without reopening the terminal.
- **`check_video.sh`:** says why frames have no time stamps instead of hiding the ffmpeg error, and
  always saves the last frame: it read past the picture when the narration ran longer than the
  video, and silently saved nothing. It now warns when the audio outlasts the video.
- Nothing to change in your lessons.

## 2.0.0
- **Tooling only.** The cram and long-road teaching rules are removed. The skill no longer has an
  arc, a storyboard, a hard-step recipe, `NEW`, `check`/`hold`/`wrong`, a critique agent, review
  rounds, a learner record or a revision sheet. You give the question and how to teach it, per
  question; the agent follows that and asks when it is unclear. The last rule-based release is the
  git tag `v1.5.0-cram`.
- **Two-question setup:** 720p, 1080p or 4K (both 60 fps), and narration on (Kokoro `af_heart`, captions)
  or off (lines shown as on-screen text). The brief is just `{"quality": ..., "narration": ...}`; old fields (pace,
  voice, videos, only, captions, baseline, goal, mode) are ignored. One speaking pace, one video
  per lesson.
- **Workflow:** toolchain check, the two questions, read the material, solution script, lesson,
  `--check` until the gates pass, a `-ql` draft, your notes, the final render.
- **Motion driven by values** (`references/manim.md`): a `ValueTracker` drives `always_redraw` or
  an updater, indexing arrays the solution script saves with `edpipe_trace.save(...)`
  (`scripts/edpipe_trace.py`, new); the lesson reads them with `self.trace()`. A changed trace
  re-renders.
- **Gates trimmed to layout:** cut off by the frame or over the section label, text touching
  text, a line through a label, text under size 22, a bubble covering anything, a spoken line over
  2 caption lines or anything in the caption strip. Animations running past their line now print a
  warning instead of failing.
- **Removed gates:** `NEW`, the question shown and never removed, `check`/`hold`, symbols before
  `define`/`known`/`explains`, `=` before a rounded decimal, the number gate, word caps on bubbles
  and Text, screen wipes, `CAMERA_REASON`.
- **Removed kit helpers:** `ask`, `question`, `define`, `known`, `steps`, `remember`, `recap`,
  `method`, `note`, `wrong`, `check`, `hold`, `spot`, `carry`, notes and parts saving, `set_pace`,
  `CHANGED`, `NOTE_KINDS`. `voice(..., explains=...)` is still accepted and ignored.
- **Removed scripts:** `edpipe_fill.py`, `edpipe_learner.py`, `make_revision_sheet.py`,
  `frames.py`. **Removed build flags:** `--script`, `--fill`, `--sheet`, `--pages`. Kept:
  `-ql|-qm|-qh|-qk`, `--check`, `--all`.
- **Removed docs:** `references/storyboard.md`, `references/review.md`,
  `references/benchmark.md`, `bench/`, `docs/v4-design/`, `docs/woo-study/`. `references/manim.md`
  keeps the tested Manim notes and drops the teaching parts.
- **Examples:** `two_red_balls` is replaced by `value_motion` (a point and its tangent ride
  y = sin x with a live slope readout, then the area under it grows), built on `LessonScene`.
- **Action needed:** none to update; a 1.5 `learner/` folder is still moved out of the skill by the
  installer. Lessons that call a removed helper (`define`, `check`, `hold`, `ask`, ...) no longer
  build: delete those calls or replace them with plain Manim.

## 1.5.0
- **Two modes, picked by the learner: Cram and Long road** (`SKILL.md`, `references/storyboard.md`).
  - **Cram** ("exam tomorrow"): the material can be sheets, previous-year questions, a theory PPT
    or bullet tutorials, taught in order of marks.
    - Each question is a few named **dots** (3–6 steps in plain words) that stay on screen.
    - The method comes first, with its stop conditions.
    - Every term gets a plain sentence before its symbol, and every letter is labelled fixed or
      random.
    - Every shortcut comes with its condition, and nothing is computed before it is needed.
    - Then 1–2 exam-style variants.
  - **Long road** ("own it"): every idea is earned from a problem that needs it. It gets one core
    picture, one kid-language sentence, and code from scratch where it fits, with hard questions
    after the video.
- **These rules come from a real learner's doubts:** all 31 content questions asked while
  cramming Tutorial 11 with a chatbot from zero (`bench/tut11/doubts.md`).
- **The critique has a seventh question, for long-road scripts only:** every case read off the same
  core picture, a kid line true in every case, after-questions that are really hard.
- **The critique has a sixth question, "Doubts left":** every question a beginner would still have
  to ask is a BLOCKER.
- **A new way to ask first:**
  - the mode
  - the material
  - render and voice
  - one video, one per question, or only some questions
  - pace
  - tiny **check questions** instead of "what do you know?", each asked once ever
  - then a plan of at most 8 lines
- **The learner's memory: `learner/owned.md` and `learner/reviews/`** (`scripts/edpipe_learner.py`).
  - What the learner has shown they know is assumed, by name, and never taught again.
  - After each render the agent offers an optional review and saves it word for word.
  - Both are committed and pushed to the edpipe repo, so every machine has them.
  - Every release starts from the open reviews, and each one becomes a rule or a gate.
- **One video per question, or some questions only:** `"videos": "each"` and `"only": ["Q2", "Q5"]`
  in the brief. Name sections `S01_Q1_...` (the `Q<n>` tag groups them). Output:
  `videos/<id>_Q<n>.mp4`.
- **Kit:** `self.dots([...])` is the dot list, with `d.show()`, `d.at(i)` and `d.done()`; a gate
  fires outside 2–7 steps or when the list is taller than its region.
  - A section with `NEW` no longer has to invent a wrong move: `NO_WRONG = "<why no learner would
    be tempted>"` lifts the `wrong()` gate, while `check()` and `hold()` stay required.
- **PowerPoint material:** `setup.sh` adds `python-pptx`.
- **Chemistry and other facts code cannot compute** are listed in the solution file with their
  source (`FACTS`).
- **A new benchmark, the doubt replay** (`bench/doubt_replay.md`): a blind grader marks which of the
  learner's real doubts a script answers before they arise. Arms: a chatbot answer, the 1.3.1
  rules, and the 1.5.0 rules. Results:
  - **Tutorial 11, out of 62:** chatbot 43 (4 doubts unanswered), 1.3.1 rules 48 (1 unanswered),
    1.5.0 rules 58 and 56 (two independent writers; 0 and 1 unanswered). No arm made a maths error.
  - **The rain question on the long-road check, out of 14:** chatbot 6, 1.3.1 rules 10, 1.5.0 draft
    rules 11, 1.5.0 final rules 13.
  - **Every gap the graders found became a rule:**
    - name the sheet's own terms, such as SSS
    - one line for each question's key move
    - variants that say what the method cannot do
    - a toolkit card at the end
    - shortcuts with all their conditions
    - one core picture that carries every case
    - a kid line that is true in every case shown
    - genuinely hard after-questions
  - **Still open:** the after-questions are correct but not yet JEE Advanced level. These are script
    tests by AI graders on doubts the rules were written from: the next sheet with a fresh doubt
    log, and the learner's own reviews, are the real test (`bench/doubt_replay.md`, "Limits").
- **The installer updates with `git pull --rebase`** (and clones with full history), so the
  learner's own commits survive every update.
  - `learner/owned.md` merges line by line (`.gitattributes`: `merge=union`), so two machines adding
    ideas never conflict.
  - The update check follows the repo the skill was cloned from, so a fork updates from itself.
- **Fixes:**
  - Output paths with spaces now work: the `VIDEO:` lines and `--pages` no longer break.
  - ffmpeg can no longer swallow the list of videos to join.
  - Changing the brief's `videos` or `only` re-renders nothing.
  - The revision sheet gains "Toolkit" and "Try next" (`note("toolkit", ...)`, `note("practice", ...)`).
- **Action needed:** re-run the install command with `--setup` (it installs `python-pptx`), then run
  `setup.sh --check`.
  - Lessons made with 1.3.x still build unchanged: sections named `S01_...` without a `Q` tag are
    each their own part when `"videos": "each"`.

## 1.3.1
- **The skeleton is never typed twice.** `--script` numbers every beat (`pass  # @12`); the agent
  writes only the animation code, `#@ 12` above each block (`#@ 12 after`, `#@ top` for helpers),
  and `build_video.sh lessons/<id>.py --fill <file> --check` puts it in place
  (`scripts/edpipe_fill.py`). Nothing is written unless every block fits and the lesson still
  parses; a near-miss marker, an unknown or already-filled beat, or a block run twice is refused.
  Before this, the agent retyped whole sections of the skeleton to add the animations: about half
  of everything it typed.
- **Time: about 2-4 min less per hardest question, within noise.** One run of four agents on
  Tutorial 7 Q4, all at once: sheet to first gates passed took 22.4 and 22.2 min with the fill
  step, 24.2 and 28.1 min without; the animation phase 13.2 / 11.5 against 12.2 / 16.0 min. No
  visible loss in the lessons (same exact answers, every teaching call, one critique round each).
- **Fix: `clear_screen(keep=[...])` keeps every part of a kept group.** A chart built part by part
  and kept as `VGroup(...)` made for the call was erased with no gate firing (it happened unnoticed
  in two of the four test runs).
- **Fix: `wrong(group)` / `check(group)`:** the cross and the tick can be read from any part of the
  group (`part.edpipe_cross`), instead of crashing.
- 1.3.0's notes no longer say "nothing is written twice" (it was not true until now), and its
  timings are marked as taken before the crossed-label gate.
- **Action needed:** re-run the install command. Lessons made with 1.3.0 build unchanged;
  `--script` adds a `# @N` comment to each still-empty beat.

## 1.3.0
- **About a third less time per question, measured on the hardest sheet we have** (Tutorial 7,
  transmission lines, Q4, from the sheet to every gate passed): 35.2 min before, 23.0 and 25.6 min
  in two fresh runs, measured before the crossed-label gate below was added. Two blind judges
  scored the videos against the 1.2.0 one and found no loss (they disagreed on which was best;
  none had a wrong number).
- **The storyboard is the first draft of the lesson file**, not a separate document: the spoken
  lines are already the `self.voice(...)` calls, each beat a `# SHOW:` comment above its line;
  the animations are filled in under the same lines. (The agent still retypes much of a section
  when it fills in the animations.)
- **One critique round, on what only a reader can judge** (an idea used before it is taught, a step
  with no reason, a number with no origin, a weak wrong move, where a beginner gets lost), at most
  6 items per section, BLOCKER or POLISH, with replacement lines. A section with 3+ BLOCKERs gets
  one more look. The old three open rounds never converged; the rules a machine can hold are gates.
- **`build_video.sh --script`** checks the skeleton in seconds: line lengths, captions, text the
  voice cannot say, each section's time budget.
- **The narration is synthesised in the background** after every `--script` and `--check`, so the
  render finds it ready (about 0.45 s of CPU per second of speech, off the critical path).
- **The frame, from the kit:** `ask` (the question band: full, read out, then shrunk and dimmed),
  `area` (the free rectangle under it, split with `.cols` / `.rows`), `fit`, `column` (working lines
  stacked by measured height). Every gate line names the lesson line it fired at.
- **New gate: a line, curve, grid line, chart rim or arrowhead running through a label.** Blind
  reviews found this in every video, old and new. Fix: move the label, or
  `label.add_background_rectangle()`.
- **Faster checks and renders:** bounding boxes measured once per frame, parsed SVGs cached on disk,
  the per-section check time printed, only the files a lesson imports count towards re-rendering
  (an unchanged rebuild: about 2 min to 4 s), and a render works from a frozen copy of the lesson,
  so the next section can be written while it runs (one render per lesson at a time).
- Fixes: `clear_screen(keep=...)` no longer drops kept items inside groups; `carry()` onto an Arrow
  or Line no longer crashes; a broken empty Arrow is a gate, not a crash; a `ValueTracker` and a
  `DecimalNumber`'s digits no longer trip the frame and overlap gates; images load from the lesson
  folder during a render. `setup.sh` adds `pypdf` and `python-docx` to read PDF and Word sheets.
- **Action needed:** re-run the install command. Lessons made with 1.2.0 build, but `--check` can
  now list labels crossed by lines: move them or back them. Old `<id>_storyboard.md` files are not
  read by anything and can stay or go.

## 1.2.0
- **Visual grammar, from a study of how 3Blue1Brown teaches.** Every number is carried out of the
  picture; letters replace numbers in place; one colour per quantity, with emphasis shown by one
  sliding box instead of a colour; the question stays on screen; fixed zones and a still camera.
- **The hard step gets real time:** a reduced case, small one-change beats, the tempting wrong move
  named and shown failing on the picture, the answer checked on the picture, a silent hold.
- **New kit helpers:** `carry`, `spot`, `wrong`, `check`, `hold` (`references/manim.md` §0d).
  `steps()` boxes the changed parts instead of turning them orange, and takes `colors=`.
  `clear_screen()` keeps the question (`everything=True` takes it too). The pace in the brief now
  sets the hold length.
- **New gates:** a section with `NEW` must call `wrong()`, `check()` and `hold()`; the question
  may be dimmed but not removed or faded below 0.3 before a `remember`/`method`/`recap` card; a
  `MovingCameraScene` needs `CAMERA_REASON`.
- Storyboard: new "comes from" column, Colours / Wrong move / Check lines, and "The hard step"
  recipe. Review rubric: items 10 and 11.
- **Action needed:** lessons made with 1.1.0 can fail the new gates. For each section with `NEW`,
  add the wrong-move beat, the check and a hold; keep the question on screen. Rebuild with
  `--check` to see what is missing. `examples/two_red_balls.py` shows all of it.

## 1.1.0
- **Update notices.** The build and `setup.sh --check` print one line starting with `UPDATE:` when
  a newer edpipe is out, with this changelog and the update command; `SKILL.md` tells the agent to
  pass it on and ask before updating. At most one check a day, 2 s timeout, nothing sent but the
  request; off with `EDPIPE_NO_UPDATE_CHECK=1`.
- **manim-turbo 1.1.1** (pinned by `setup.sh`): its own update notices (with an update command that
  targets the right Python), and a Windows fix.
- **Fix (Windows):** with an empty cache, `--check` or a render could crash one section when two
  sections used the same cached text or formula at the same moment. Now it makes its own copy.
- Action needed: re-run the install command (it updates manim-turbo too). Existing lessons build
  unchanged.

## 1.0.0
- First release: a question sheet to a narrated, exam-ready Manim video. The brief (quality, pace,
  narration or text bubbles, starting point), solution scripts with exact answers, storyboard,
  checks before rendering, the look-and-fix review, Kokoro voice with captions, chapters and `.srt`,
  renders through manim-turbo; circuit, field and GPU examples; Windows and macOS.
