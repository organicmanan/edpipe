# Installing edpipe: instructions for an AI agent

You are an AI coding agent with a terminal. Follow these steps in order to install the edpipe skill,
prove it works on this machine, and learn it. Report each step's result to the user in one line.
Ask the user before anything that needs admin rights, a password, or a sign-in; never type those yourself.

## 1. Detect the machine
- `uname -s` and `uname -m`. macOS (Darwin, arm64 or x86_64), Linux, or Windows.
- **Windows:** run every command below in **Git Bash** (`C:\Program Files\Git\bin\bash.exe`), not
  PowerShell or cmd. Read every `~` as `$USERPROFILE`. If Git for Windows is missing, ask the user
  to run `winget install Git.Git`.
- **Windows on ARM64:** Manim has no ARM64 Windows builds. Use x64 Python (it runs under emulation):
  ask the user to install it with `winget install Python.Python.3.12 --architecture x64`.

## 2. git and curl
- `git --version` and `curl --version`. The repository is public: no GitHub account is needed to
  install. Syncing the learner's reviews and owned ideas (`scripts/edpipe_learner.py`) pushes to
  the repo the skill was cloned from, which needs write access to it (for example, your own fork, given to the installer as
  `EDPIPE_REPO`). Without it, they stay on this machine.
  If git is missing: macOS `xcode-select --install`, Windows `winget install Git.Git`.

## 3. System dependencies
- **macOS:** Homebrew is required (`command -v brew`). If missing, give the user the command from
  https://brew.sh and wait. `setup.sh` then installs cairo, pango, ffmpeg, Python and LaTeX itself.
- **Windows:** check `ffmpeg -version`, `latex --version`, `py -3 --version`. Ask the user to install
  what is missing, one command each, then reopen Git Bash:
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
mkdir -p ~/edpipe-test/lessons && cp ~/.edpipe/skill/examples/two_red_balls*.py ~/edpipe-test/lessons/
cd ~/edpipe-test
~/.edpipe/skill/scripts/build_video.sh lessons/two_red_balls.py --check
~/.edpipe/skill/scripts/build_video.sh lessons/two_red_balls.py -ql
```
Expect `GATES: passed` from both, then `VIDEO: .../videos/two_red_balls.mp4` (about 2 minutes,
narrated, captioned, 3 chapters). A second run of the last command must print
`RENDER: nothing changed` within a few seconds. Report the render time and the video path. If
anything fails, read the printed error, fix the cause (usually a missing system dependency), and
retry; report what you changed.

## 6. Learn the skill
Read, in this order, and keep them in mind for every edpipe request:
1. `~/.edpipe/skill/SKILL.md`: the questions to ask first, the workflow, the rules, the gates.
2. `~/.edpipe/skill/references/manim.md` §0: the teaching and visual style.
3. `~/.edpipe/skill/examples/two_red_balls.py`: a whole lesson, every beat with its `# WHY:`.
4. Skim `~/.edpipe/skill/references/storyboard.md` and `review.md`.

Then tell the user, in at most five lines:
- that edpipe is installed and tested
- what you will ask before each video: the mode (Cram or Long road), the material, render and voice, one video or one per question, pace, and a few tiny check questions on what they already know
- that they can start with "cram: <sheet>" or "long road: <topic>"

Tell them to restart the agent if the skill does not show up in its skill list.

## Updating later
When a command prints a line starting with `UPDATE:`, follow `SKILL.md` → Updates: tell the user
what changed (from `CHANGELOG.md`) and ask; on yes, re-run the command in step 4 (it updates the
skill and the manim-turbo it pins), then `setup.sh --check`. The update keeps the learner's files: their
`learner/` commits are replayed on top of it.
