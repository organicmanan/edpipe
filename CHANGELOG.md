# Changelog

Newest first. Each entry says what changed, whether you need to do anything, and whether lessons
you already made still build. Written to be read by people and by AI agents relaying an update.

## 1.3.0
- **About a third less time per question, measured on the hardest sheet we have** (Tutorial 7,
  transmission lines, Q4, from the sheet to every gate passed): 35.2 min before, 23.0 and 25.6 min
  in two fresh runs. Two blind judges scored the videos against the 1.2.0 one and found no loss
  (they disagreed on which was best; none had a wrong number).
- **The storyboard is the first draft of the lesson file**, not a separate document: the spoken
  lines are already the `self.voice(...)` calls, each beat a `# SHOW:` comment above its line;
  the animations are filled in under the same lines. Nothing is written twice.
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
