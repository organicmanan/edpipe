# Changelog

Newest first. Each entry says what changed, whether you need to do anything, and whether lessons
you already made still build. Written to be read by people and by AI agents relaying an update.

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
