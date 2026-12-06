# edpipe

**Give your AI agent a question sheet. Get back a narrated, exam-ready study video, drawn in
[Manim](https://www.manim.community/) the way 3Blue1Brown and Khan Academy teach.**

<p align="center">
  <img src="docs/demo.gif" width="720" alt="edpipe lesson: the tempting 3/5 for the second pick is crossed out because the bag now holds 4 balls; the product 3/5 × 2/4 = 6/20 = 3/10 is then checked against the 6 green boxes of the 20 pairs, with captions">
</p>

edpipe is a skill for AI coding agents (Claude Code, Codex, and any agent that reads
`~/.agents/skills`). You say *"make me a video for questions 1 to 3 of this sheet"*; the agent asks
four questions, solves every question in code, storyboards it, writes the Manim, checks it, looks at
it, and renders it. Windows and macOS.

- **The question on screen in 5 seconds.** No intro, no teaser, no analogy you didn't need.
- **The actual problem, drawn.** The bag, the circuit, the field, the GPU; then the picture turns
  into the working, with the question's own numbers before any symbol.
- **Every number flies out of the picture.** The 3 red balls become the 3; letters replace the
  numbers where they stand. One colour per quantity, the question always on screen, a still camera.
- **The hard step is taught like a teacher would:** the tempting wrong move is named and shown
  failing on the picture, the answer is checked on the picture, and the result gets a moment of
  silence before the video moves on.
- **Time goes where the difficulty is.** A lookup takes 30 seconds; a question with six new ideas
  gets minutes of small visual steps. The build holds every section to that budget.
- **Every number is computed, never typed:** a solution script with exact arithmetic and asserts.
- **Narrated by a free, offline voice** (Kokoro), or text bubbles only. Your choice, per lesson.
- **Built for the night before the exam.** On the hardest sheet we test with (transmission lines and
  the Smith chart), one question goes from the PDF to a checked lesson in about 25 minutes of agent
  time, with the voice made in the background while the agent works.
- **Renders fast** with [manim-turbo](https://github.com/organicmanan/manim-turbo): sections in
  parallel, only what changed, frame-identical to stock Manim.

## It asks before it writes

| Question | Choices | What it changes |
|---|---|---|
| Final render | **720p** · 1080p | output quality |
| Pace | ultra-beginner · **beginner** · medium · fast | reading time, voice speed, pauses, time budget |
| Narration | **on**: voice + captions · off: text bubbles only | audio, captions, bubbles |
| Starting point | free text: *"I know Ohm's law, never seen a BJT"* | where section 1 starts, what is never explained |
| Goal (optional) | *"exam 12 Dec, must solve Q1–Q6"* | which questions, how deep |

The answers become `lessons/<id>_brief.json`. One lesson source renders every way: change the
brief and the build re-renders.

## Anything quantitative, in plain Manim

<p align="center">
  <img src="docs/patterns.png" width="960" alt="Six example scenes: BJT common-emitter amplifier, inverting op-amp, diode load line, RC phasors, Gauss's law field lines, GPU matrix multiply">
</p>

BJT and MOSFET amplifiers, op-amps, diodes, AC phasors, electric fields and Gauss's law, how a GPU
multiplies matrices, probability, statistics. There is no component library on purpose: the agent
draws each problem in raw Manim, driven by numbers from the solution script, starting from the
annotated examples above (`examples/`).

## Fast

Lessons render through [manim-turbo](https://github.com/organicmanan/manim-turbo) (MIT), which
renders scenes in parallel, re-renders only what changed, and caches LaTeX, text and geometry,
with every frame identical to stock Manim. Measured on its benchmark (8 scenes, 720p30, every frame
compared by MD5):

| Machine | First render | Re-render everything | Nothing changed | One line changed | Frames identical |
|---|---:|---:|---:|---:|---:|
| Apple M1, 8 GB (macOS) | 13.1 → 8.1 s **1.6×** | 11.1 → 6.9 s **1.6×** | 6.9 → 0.06 s **116×** | 7.2 → 1.6 s **4.5×** | 2,523 / 2,523 |
| Intel i5-12500H laptop (Windows 11) | 32.1 → 19.4 s **1.7×** | 24.8 → 13.1 s **1.9×** | 12.3 → 0.24 s **51×** | 19.7 → 3.9 s **5.1×** | 2,523 / 2,523 |
| GitHub `windows-latest` (x64) | 26.2 → 16.4 s **1.6×** | 20.4 → 11.9 s **1.7×** | 9.8 → 0.1 s **141×** | 10.1 → 1.9 s **5.3×** | 2,523 / 2,523 |
| GitHub `windows-11-arm` | 54.8 → 30.0 s **1.8×** | 47.5 → 25.3 s **1.9×** | 26.3 → 0.2 s **132×** | 27.1 → 4.7 s **5.7×** | 2,523 / 2,523 |
| GitHub `macos-15-intel` | 36.9 → 19.2 s **1.9×** | 30.8 → 16.5 s **1.9×** | 20.1 → 0.1 s **155×** | 20.5 → 3.4 s **6.1×** | 2,523 / 2,523 |
| GitHub `macos-15` (M1, 3 vCPU) | 21.7 → 16.1 s **1.4×** | 22.2 → 14.1 s **1.6×** | 9.7 → 0.1 s **89×** | 8.4 → 1.8 s **4.6×** | 2,523 / 2,523 |

Stock Manim → manim-turbo. Full method and more numbers:
[manim-turbo benchmarks](https://github.com/organicmanan/manim-turbo#benchmarks).

For a whole edpipe lesson (the 2 min 10 s narrated example above, 3 sections, on the Windows laptop):
the dry run with every check takes **~18 s**, the 720p render with voice **40 s**, a rebuild with
nothing changed **1.5 s**.

Most of the time is the agent writing, not the computer rendering, so that is where edpipe saves
it: the storyboard is the first draft of the lesson file rather than a separate document, it gets one
focused critique instead of rounds that never converge, and the kit lays out the question band and
the working. Measured on Tutorial 7 Q4 (transmission lines, Smith chart; Opus agents, the
i5-12500H laptop, from the sheet to every gate passed):

| | Solution script | Storyboard | Critique | Scene code and checks | Total |
|---|---:|---:|---:|---:|---:|
| 1.2.0 | 1.7 min | 5.2 min | 16.4 min | 11.9 min | **35.2 min** |
| 1.3.0, two fresh runs | 3.1 / 4.9 min | 3.6 / 3.6 min | 2.8 / 4.8 min | 13.5 / 12.4 min | **23.0 / 25.6 min** |

Two blind reviewers scored the 1.3.0 videos against the 1.2.0 one on the review rubric and found no
loss: no wrong numbers in any of them, and they disagreed on which was best. These runs were
measured before the gate for lines running through labels was added; fixing what that gate lists
adds time that has not been measured yet. In 1.3.1 the agent no longer retypes the skeleton to add
the animations: in one run of four agents at once, the sheet to every gate passed took 22.4 and
22.2 min with that change and 24.2 and 28.1 min without (gate included), a gain within noise.

## What the build catches

`build_video.sh --check` runs every lesson section without drawing a frame and lists each defect a
machine can see, so the agent fixes it before rendering:

- anything cut off by the frame, covering the section label, or in the caption strip
- two pieces of text touching; a line, curve, chart rim or arrowhead running through a label;
  a bubble covering a drawing
- a Greek letter or sign on screen before it is explained; `=` in front of a rounded decimal
- a bubble over 12 words, a spoken line over 25, on-screen prose over 15
- a section that runs outside its time budget, or wipes the screen more than twice
- the question taken off the screen; a camera that moves without a reason
- a section that teaches something new without showing the wrong move failing, checking the
  answer on the picture and holding on the result

Each gate line names the lesson line it fired at. Before any animation exists, `--script` checks
the storyboard (the spoken lines, captions and each section's time budget) in seconds, and numbers
its beats; the agent then writes only the animation code, by beat number, and `--fill` puts it in
place, so the skeleton is never typed twice.

Then the agent looks: it pulls the settled frame of every beat and a fresh sub-agent reviews them
against a rubric, section by section (`references/review.md`).

## Install

### Let your agent do it

Paste this into Claude Code, Codex or any agent with a terminal:

```text
Install the edpipe skill and learn it. Repo: https://github.com/organicmanan/edpipe
Follow AGENT_INSTALL.md in that repo exactly: run the installer with --setup,
install whatever setup.sh --check reports missing (ask me before anything needs admin rights),
build the bundled two_red_balls example as a test, then read SKILL.md and tell me in five lines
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
LaTeX, ffmpeg, cairo and pango. On Windows, install these first:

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

Ask your agent:

> Make an edpipe video for question 3 on page 2 of tutorial7.pdf.

It asks the four questions, then writes `lessons/<id>_brief.json`, `lessons/<id>_solution.py` and
`lessons/<id>.py`, and builds:

```bash
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py --script  # the storyboard: lines, captions, budgets
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py --fill <file> --check  # animations in by beat number, then every check
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py --check   # every check, no rendering
~/.edpipe/skill/scripts/build_video.sh lessons/<id>.py           # at the brief's quality; -ql for a draft
```

Output in `videos/`: `<id>.mp4` with one chapter per question, and `<id>.srt` when narrated.
`--sheet` adds a one-page revision PDF.

Try the bundled lesson:

```bash
mkdir -p demo/lessons && cp ~/.edpipe/skill/examples/two_red_balls*.py demo/lessons/
~/.edpipe/skill/scripts/build_video.sh demo/lessons/two_red_balls.py -ql
```

## Updates

Agents hear about new versions on their own: the build and `setup.sh --check` print one line when
a newer edpipe is out, and manim-turbo does the same for itself:

```
UPDATE: edpipe 1.3.1 is available (installed 1.3.0). What changed: <CHANGELOG.md link>. Update: <install command>
```

`SKILL.md` tells the agent to pass it on once, with what changed, and to ask before updating.
The check reads one public file from GitHub at most once a day, with a 2 s timeout, and sends
nothing else. Turn it off with `EDPIPE_NO_UPDATE_CHECK=1` (and `MANIM_TURBO_NO_UPDATE_CHECK=1`).
Changes: [`CHANGELOG.md`](CHANGELOG.md).

## Inside

| Path | What |
|---|---|
| `SKILL.md` | The agent's instructions: the questions, the workflow, the rules |
| `AGENT_INSTALL.md` | Step-by-step install and self-test for an agent |
| `references/manim.md` | Teaching style (§0), tested Manim 0.22.1 notes, pitfalls, checklist |
| `references/storyboard.md`, `review.md`, `benchmark.md` | Storyboard format, the look-and-fix loop, the blind exam test |
| `scripts/build_video.sh` | The only build command: `--script`, `--fill`, `--check`, render, join, chapters, captions |
| `scripts/edpipe_fill.py` | Puts the animation blocks into the skeleton's numbered beats |
| `scripts/edpipe_kit.py` | `LessonScene`: the checks, `voice`, bubbles, captions, the frame (`ask`, `area`, `column`), helpers |
| `scripts/edpipe_brief.py` | The brief's format and the pace profiles |
| `scripts/edpipe_voice.py` | Offline narration (Kokoro), cached per line |
| `scripts/edpipe_post.py`, `frames.py` | Chapters and `.srt`; settled frames for the review |
| `scripts/render_sections.py`, `edpipe_fast.py` | Dry run, and the renderer used when manim-turbo is missing |
| `scripts/setup.sh`, `install.sh` | Toolchain and skill install |
| `scripts/edpipe_update.py`, `CHANGELOG.md` | Update notices; what changed in each version |
| `examples/` | `two_red_balls` (a whole lesson) and the circuit, field and GPU patterns |
| `bench/` | Practice variants and scoring for the blind benchmark |

## License

MIT
