# edpipe

**Give your AI agent a question and tell it how to teach it. Get back a narrated video, drawn in
[Manim](https://www.manim.community/), with every number computed and nothing on screen broken.**

<p align="center">
  <img src="docs/demo.gif" width="720" alt="edpipe example value_motion: a point and its tangent ride y = sin x while a live readout shows the slope, with captions">
</p>

edpipe is a skill for AI coding agents (Claude Code, Codex, and any agent that reads
`~/.agents/skills`). It is tooling, not a teacher: it has no teaching rules of its own. You say
what to teach and how, for each question, and the agent turns that into a video:
- a solution script computes and asserts every number the video shows
- the Manim scene follows your direction, one chapter per section
- layout checks stop anything cut off, overlapping or too small before it renders
- pictures move continuously, driven by computed values
- a free, offline voice (Kokoro) narrates it with captions, or the lines show as on-screen text
- [manim-turbo](https://github.com/organicmanan/manim-turbo) renders it fast: sections in
  parallel, just what changed, frame-identical to stock Manim

It runs on Windows and Apple Silicon Macs.

## Anything quantitative, in plain Manim

<p align="center">
  <img src="docs/patterns.png" width="960" alt="Six example scenes: BJT common-emitter amplifier, inverting op-amp, diode load line, RC phasors, Gauss's law field lines, GPU matrix multiply">
</p>

BJT and MOSFET amplifiers, op-amps, diodes, AC phasors, electric fields and Gauss's law, how a GPU
multiplies matrices, probability, statistics, integrals. The agent draws each problem in raw Manim,
driven by the solution script's numbers, starting from the examples above (`examples/`).

## Install

### Let your agent do it

Paste this into Claude Code, Codex or any agent with a terminal:

```text
Install the edpipe skill and learn it. Repo: https://github.com/organicmanan/edpipe
Follow AGENT_INSTALL.md in that repo exactly: run the installer with --setup,
install whatever setup.sh --check reports missing (ask me before anything needs admin rights),
build the bundled value_motion example as a test, then read SKILL.md and tell me in five lines
how you will make my next video.
```

The agent follows [`AGENT_INSTALL.md`](AGENT_INSTALL.md) and ends ready to use the skill.

### Or yourself

macOS, Linux, or Windows in **Git Bash**:

```bash
curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash -s -- --setup
```

This clones the skill to `~/.edpipe/skill`, links it into `~/.claude/skills`, `~/.codex/skills`
and `~/.agents/skills`, and installs the toolchain into `~/.edpipe/venv`: Manim 0.22.1, manim-turbo,
scipy, sympy and the offline voice (Kokoro, ~120 MB downloaded once). On macOS, Homebrew installs
LaTeX, the full ffmpeg (`ffmpeg-full`), cairo and pango. On Windows, setup installs Gyan's full
ffmpeg with winget when it is missing; install these first if you prefer to do it yourself:

```powershell
winget install Gyan.FFmpeg
```
```powershell
winget install MiKTeX.MiKTeX
```
```powershell
winget install Python.Python.3.12
```

Windows ARM64: use x64 Python (Manim has no ARM64 Windows builds; it runs under emulation).
On Windows read every `~` on this page as `$USERPROFILE`. Check the toolchain any time:

```bash
~/.edpipe/skill/scripts/setup.sh --check
```

Update: re-run the install command. Uninstall: the same command with `--uninstall`.

## Use

Give your agent the question and how to teach it:

> Make an edpipe video of this integral. Start from the strips under the curve, slide one across,
> then flip them and show the two rows add to a constant.

It asks two questions:

| Question | Choices |
|---|---|
| Quality | 720p · 1080p (60 fps) · 4K (60 fps, about 2.4x the 1080p render time) |
| Narration | on: Kokoro voice with captions · off: the lines shown as on-screen text (bottom strip, or a bubble beside a target) |

The answers go in `lessons/<id>_brief.json`. Then it writes `lessons/<id>_solution.py` and
`lessons/<id>.py`, and builds:

```bash
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py --check   # every layout check, no rendering
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py -ql       # a quick draft
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py           # the final, at the brief's quality
```

1. **Draft:** you get a low-quality video first.
2. **Your notes:** tell the agent what to change. It fixes the lesson and re-renders just the
   changed sections. Repeat as often as you like.
3. **Final:** it renders at your chosen quality.

Output in `videos/`: `<id>.mp4` with one chapter per section, and `<id>.srt` beside it when
narrated.

Try the bundled lesson:

```bash
mkdir -p demo/lessons && cp ~/.edpipe/skill/examples/value_motion*.py demo/lessons/
(. ~/.edpipe/skill/scripts/_env.sh; PYTHONPATH=~/.edpipe/skill/scripts "$EDPIPE_PY" demo/lessons/value_motion_solution.py)
~/.edpipe/skill/scripts/build_video.sh demo/lessons/value_motion.py -ql
```

## Updates

Agents hear about new versions on their own: the build and `setup.sh --check` print one line when
a newer edpipe is out, and manim-turbo does the same for itself:

```
UPDATE: edpipe 2.0.0 is available (installed 1.5.0). What changed: <CHANGELOG.md link>. Update: <install command>
```

`SKILL.md` tells the agent to pass it on once, with what changed, and to ask before updating.
The check reads one public file from GitHub at most once a day, with a 2 s timeout, and sends
nothing else. Turn it off with `EDPIPE_NO_UPDATE_CHECK=1` (and `MANIM_TURBO_NO_UPDATE_CHECK=1`).
Changes: [`CHANGELOG.md`](CHANGELOG.md).

## Inside

| Path | What |
|---|---|
| `SKILL.md` | The agent's workflow, commands and gates |
| `AGENT_INSTALL.md` | Step-by-step install and self-test for an agent |
| `references/manim.md` | The lesson kit, motion driven by values, tested Manim 0.22.1 notes, common errors |
| `scripts/build_video.sh` | The one build command: `--check`, render, join, chapters, captions |
| `scripts/edpipe_kit.py` | `LessonScene`: the layout checks, `voice`, `say`, `readout`, `trace`, captions, `area`/`fit`/`column` |
| `scripts/edpipe_trace.py` | The solution's arrays for moving pictures (`save`, `load`) |
| `scripts/edpipe_brief.py` | The brief: quality and narration |
| `scripts/edpipe_voice.py` | Offline narration (Kokoro), cached per line |
| `scripts/edpipe_post.py` | Chapters and `.srt` |
| `scripts/render_sections.py`, `edpipe_fast.py` | Dry run, and the renderer used when manim-turbo is missing |
| `scripts/section_hashes.py` | Fingerprints each section, so only changed sections re-render |
| `scripts/check_video.sh` | Contact sheets of a video's frames, for a visual check |
| `scripts/setup.sh`, `install.sh` | Toolchain and skill install |
| `scripts/edpipe_update.py`, `CHANGELOG.md` | Update notices; what changed in each version |
| `examples/` | `value_motion` (a whole lesson, motion driven by values) and the circuit, field and GPU patterns |

## License

MIT
