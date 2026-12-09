# Installing edpipe: instructions for an AI agent

You are an AI coding agent with a terminal. Follow these steps in order to install the edpipe skill,
prove it works on this machine, and learn it. Report each step's result to the user in one line.
Ask the user before anything that needs admin rights, a password, or a sign-in; never type those yourself.

## 1. Detect the machine
- `uname -s` and `uname -m`. macOS (Darwin, arm64 only: Intel Macs are not supported), Linux, or Windows.
- **Windows:** run every command below in **Git Bash** (`C:\Program Files\Git\bin\bash.exe`), not
  PowerShell or cmd. Read every `~` as `$USERPROFILE`. If Git for Windows is missing, ask the user
  to run `winget install Git.Git`.
- **Windows on ARM64:** Manim has no ARM64 Windows builds. Use x64 Python (it runs under emulation):
  ask the user to install it with `winget install Python.Python.3.12 --architecture x64`.

## 2. git and curl
- `git --version` and `curl --version`. The repository is public: no GitHub account is needed to
  install.
  If git is missing: macOS `xcode-select --install`, Windows `winget install Git.Git`.

## 3. System dependencies
- **macOS:** Homebrew is required (`command -v brew`). If missing, give the user the command from
  https://brew.sh and wait. `setup.sh` then installs cairo, pango, ffmpeg (`ffmpeg-full`: the plain formula has no drawtext), Python and LaTeX itself.
- **Windows:** check `ffmpeg -version`, `latex --version`, `py -3 --version`. `setup.sh` installs Gyan's ffmpeg
  with winget itself when ffmpeg is missing or lacks drawtext. Ask the user to install what else is missing, one command each, then reopen Git Bash:
  `winget install Gyan.FFmpeg`, `winget install MiKTeX.MiKTeX`, `winget install Python.Python.3.12`.
  MiKTeX: let it install missing LaTeX packages on the fly (MiKTeX Console → Settings → "Always").
- **Linux (Debian/Ubuntu):** `setup.sh` uses `sudo apt-get`; ask the user first.

## 4. Install the skill and the toolchain
```bash
curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash -s -- --setup
```
This clones the skill to `~/.edpipe/skill`, links it into `~/.claude/skills`, `~/.codex/skills` and
`~/.agents/skills`, creates `~/.edpipe/venv` (Manim 0.22.1, manim-turbo, scipy, sympy, kokoro-onnx)
and downloads the voice model once (~120 MB). It takes a few minutes. Then:
```bash
~/.edpipe/skill/scripts/setup.sh --check
```
The last line must be `edpipe: toolchain OK`. If a line starts with `missing:`, fix that item
(step 3), re-run the installer, and check again. Do not continue until it is OK.

## 5. Prove it works: build the bundled lesson
```bash
mkdir -p ~/edpipe-test/lessons && cp ~/.edpipe/skill/examples/value_motion*.py ~/edpipe-test/lessons/
cd ~/edpipe-test
(. ~/.edpipe/skill/scripts/_env.sh; PYTHONPATH=~/.edpipe/skill/scripts "$EDPIPE_PY" lessons/value_motion_solution.py)
~/.edpipe/skill/scripts/build_video.sh lessons/value_motion.py -ql
```
The first line after the copy runs the solution, which writes `lessons/value_motion_trace.json`.
Expect `VIDEO: .../videos/value_motion.mp4` (one chapter
per section, with an `.srt` when narrated). A second run of the last command must print
`RENDER: nothing changed` within a few seconds. Report the render time and the video path. If
anything fails, read the printed error, fix the cause (usually a missing system dependency), and
retry; report what you changed.

## 6. Learn the skill
Read, in this order, and keep them in mind for every edpipe request:
1. `~/.edpipe/skill/SKILL.md`: the two questions to ask, the workflow, the commands.
2. `~/.edpipe/skill/references/manim.md`: tested Manim notes and motion driven by values.
3. `~/.edpipe/skill/examples/value_motion.py` and its `_solution.py`: a whole lesson.

edpipe 3 is plain Manim plus three things: a solution script with asserts, manim-turbo builds,
and optional Kokoro narration (`Narrated` + `voice()`). It has no teaching rules
and no style: you design the screen. For each video the user gives the question and how to teach
it; follow that exactly, and ask when it is unclear.

Then tell the user, in at most five lines:
- that edpipe is installed and tested
- that they give the question and how they want it taught
- the two questions you will ask: 720p, 1080p or 4K, and narration on or off
- that you send a quick draft first, fix it from their notes, then render the final

Tell them to restart the agent if the skill does not show up in its skill list.

## Updating later
When a command prints a line starting with `UPDATE:`, follow `SKILL.md` → Updates: tell the user
what changed (from `CHANGELOG.md`) and ask; on yes, re-run the command in step 4 (it updates the
skill and the manim-turbo it pins), then `setup.sh --check`.
