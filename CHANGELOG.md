# Changelog

Newest first. Each entry says what changed, whether you need to do anything, and whether lessons
you already made still build. Written to be read by people and by AI agents relaying an update.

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
