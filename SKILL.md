---
name: edpipe
description: The user gives a question and how it should be taught; edpipe builds a Manim video of it in plain Manim scenes, with a solution script that computes every number, manim-turbo builds, and optional Kokoro narration. Use when the user asks for a Manim or explainer video of maths, physics, circuits or computing.
---

# edpipe: a question and how to teach it → a Manim video

edpipe is plain Manim plus three things: a solution script with asserts, manim-turbo incremental
builds, and narration sync (Kokoro). It has no teaching
rules and no style. Follow the user's teaching direction exactly; when it is unclear, ask. You
design the screen.

## Workflow
1. **Toolchain:** `bash <skill>/scripts/setup.sh --check`. If something is missing, say what, and ask before running `setup.sh`.
2. **Ask** (one round, exactly two questions): quality 720p, 1080p or 4K; narration on (Kokoro, `.srt` captions) or off (silent). Write `lessons/<id>_brief.json` as `{"quality": "720p", "narration": true}`. If that file already exists, use it and do not ask; if no one can answer (an unattended run), use the defaults, 720p and narration on. The question and the teaching direction come from the user's message; if either is missing, ask.
3. **Read the material.** Copy questions word for word. The venv has `pypdf`, `python-docx`, `python-pptx`; for a scan or garbled text, look at the page image. If anything is unreadable, ask.
4. **Solution:** `lessons/<id>_solution.py` computes every number the video shows (`Fraction`, `sympy`, `numpy`) and asserts each one. For moving pictures, save arrays under `if __name__ == "__main__":` with `edpipe_trace.save(__file__, t=..., v=...)`. Run it: `(. <skill>/scripts/_env.sh; PYTHONPATH=<skill>/scripts "$EDPIPE_PY" lessons/<id>_solution.py)`.
5. **Lesson:** `lessons/<id>.py`, one plain Manim `Scene` per section; class order is video order. A class that another class in the file subclasses is a shared base, not a section. `CHAPTER = "..."` names the chapter (never drawn). Every lesson imports `edpipe_kit` (`from edpipe_kit import Narrated, trace`), even a silent one: the render runs from a frozen copy, and the import is what lets it find images and files named by relative paths. `trace()` loads the solution's arrays. Write the file with Write/Edit, never a shell string (LaTeX backslashes break). On Windows, work in a long path: an 8.3 short path (`C:/Users/ABCDEF~1/...`) makes every `MathTex` fail.
   - **Narration:** `class S01(Narrated, Scene)` and `with self.voice("...") as v:` around the animations it explains. It is on when the brief says `"narration": true` and `EDPIPE_VOICE` is not `off` (`EDPIPE_VOICE=off` silences a build without editing the brief). On: the block runs as written, then waits out the rest of the spoken line plus 0.25 s. Off: `voice()` does nothing and `v.duration` is 0, so never set `run_time=v.duration` alone; use a fixed time or `max(2, v.duration)`. In a `Narrated` scene a `wait` of 0 or less does nothing and a `run_time` of 0 or less is one frame, so `self.wait(v.until("tau"))` is safe after the word.
   - **Length:** Kokoro speaks about 16 characters a second (about 14 on lines full of numbers), so 90 s holds roughly 1,300 characters of narration in total. Speed: `self.voice(text, speed=1.1)` per line or `EDPIPE_VOICE_SPEED` for all (default 1.0, range 0.5–2.0).
6. **Build:** `bash <skill>/scripts/build_video.sh lessons/<id>.py -ql`. A good build ends with `VIDEO: <path>`. When narrated, the build checks the captions against the finished audio (every caption starts and ends with its speech, within 0.25 s, and no speech is uncaptioned); `SYNC FAILED` (exit 3) lists each mismatch, so fix it and rebuild. Look at the video (`check_video.sh`, below) before sending the user that path.
7. **Notes and final:** fix what the user's notes ask; only changed sections re-render (comments and formatting never count; editing a helper or base class re-renders only the sections that use it). Then build with no quality flag (the brief's quality) and send the final.

Output: `videos/<id>.mp4`, one chapter per Scene, plus `videos/<id>.srt` when narrated.

## Motion driven by values
The tracker holds a real quantity in real units (time in ms, x, angle). Values come from the
closed form or `np.interp(k, T["t"], T["v"])`, never from indexing by a rounded tracker. A sweep that
stops at a marked value animates to the solution's exact constant (`k.animate.set_value(sol.TAU_MS)`),
so the number on screen is what the label says. Live numbers: `DecimalNumber` + `add_updater`, or
`always_redraw`. Pattern: `references/manim.md`, "Motion driven by values".

## Commands
`bash <skill>/scripts/build_video.sh lessons/<id>.py [-ql|-qm|-qh|-qk] [--all]`
- no flag: the brief's quality; `-ql` 480p draft, `-qm` 720p, `-qh` 1080p60, `-qk` 4K
- `--all`: re-render every section

Renders read a frozen copy (`lessons/.edpipe_snapshot/`), so editing can go on. `bash <skill>/scripts/check_video.sh videos/<id>.mp4` makes contact sheets for a visual check.

## Updates
When a command prints `UPDATE:`, tell the user once per session the new version, what changed (`CHANGELOG.md`) and the update command. Ask before running it; never mid-lesson. `python <skill>/scripts/edpipe_update.py --now` checks on demand.

## Files (`<skill>` = this folder)
- `scripts/edpipe_kit.py`: `Narrated` (`voice()`), `trace()`. That is the whole lesson API.
- `scripts/edpipe_trace.py`: `save()`.
- `scripts/build_video.sh`, `render_sections.py`, `edpipe_voice.py`, `edpipe_post.py`: build, render, narration, chapters and `.srt`.
- `references/manim.md`: tested Manim 0.22.1 notes, LaTeX, rendering, the motion pattern. Read it before writing a scene.
- `examples/`: working lessons to copy from (`value_motion`, circuits, `rc_phasor`, `efield_gauss`, `gpu_matmul`). Read only the one or two nearest your topic, not the whole folder.

Scripts are bash; on Windows run them from Git Bash. Windows (x64, ARM64) and macOS (Apple Silicon). Install: `curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash -s -- --setup`. The user's own instructions override all of this.
