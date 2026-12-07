#!/usr/bin/env bash
# edpipe: one-time toolchain setup (macOS with Homebrew, Debian/Ubuntu, or Windows with Git Bash).
# Creates ~/.edpipe/venv with manim + scipy + sympy + the offline voice (kokoro-onnx, ~75 MB of wheels)
# and downloads the Kokoro-82M int8 voice model (~115 MB) once into ~/.edpipe/voice. Idempotent.
# Usage: setup.sh          install everything
#        setup.sh --check  only verify, change nothing
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
. "$here/_env.sh"
V="$EDPIPE_HOME/venv"
# check_video.sh stamps each frame's time with ffmpeg's drawtext filter, which slim builds leave out
# (Homebrew's plain `ffmpeg` formula among them; `ffmpeg-full` has it).
# Not a pipe into grep -q: with pipefail, grep exiting early can kill ffmpeg and fail the test.
has_drawtext() { local f; f=$(ffmpeg -hide_banner -filters 2>/dev/null) || true; case "$f" in *" drawtext "*) return 0;; esac; return 1; }
FULL_FFMPEG_HINT="macOS: brew install ffmpeg-full   Windows: winget install Gyan.FFmpeg   Debian/Ubuntu: apt install ffmpeg"
check() {
  local ok=1 c
  for c in ffmpeg ffprobe latex pdflatex dvisvgm; do command -v "$c" >/dev/null || { echo "missing: $c"; ok=0; }; done
  if command -v ffmpeg >/dev/null && ! has_drawtext; then
    echo "missing: the drawtext filter in $(command -v ffmpeg) (a slim build). $FULL_FFMPEG_HINT"; ok=0
  fi
  if [ -x "$EDPIPE_PY" ] && "$EDPIPE_PY" -W ignore -c "import manim, scipy, sympy; print('manim', manim.__version__)"; then :; else
    echo "missing: $V with manim/scipy/sympy"; ok=0
  fi
  if [ -x "$EDPIPE_PY" ] && "$EDPIPE_PY" -W ignore -c "import pypdf, docx, pptx"; then :; else
    echo "missing: pypdf / python-docx / python-pptx (reading the user's PDF, Word or PowerPoint material)"; ok=0
  fi
  if [ -x "$EDPIPE_PY" ] && "$EDPIPE_PY" -W ignore "$here/edpipe_voice.py" --check; then :; else ok=0; fi
  if [ -x "$EDPIPE_PY" ] && "$EDPIPE_PY" -m manim_turbo --version; then :; else
    echo "missing: manim-turbo (the build falls back to the slower render_sections.py)"; ok=0
  fi
  "${EDPIPE_PY:-python3}" "$here/edpipe_update.py" --now 2>/dev/null || true
  if [ $ok = 1 ]; then echo "edpipe: toolchain OK"; else echo "edpipe: toolchain incomplete"; return 1; fi
}
if [ "${1:-}" = "--check" ]; then check; exit $?; fi

# A Python that really runs (on Windows `python3` can be a Store stub that only opens the Store).
find_python() {
  local c
  for c in "py -3" python3 python; do
    if $c -c "import sys; sys.exit(not (3, 10) <= sys.version_info < (3, 14))" >/dev/null 2>&1; then echo "$c"; return; fi
  done
  return 1
}
case "$EDPIPE_OS" in
  mac)
    [ "$(uname -m)" = arm64 ] || { echo "edpipe supports Apple Silicon Macs only (this Mac is $(uname -m))."; exit 1; }
    command -v brew >/dev/null || { echo "Install Homebrew first: https://brew.sh"; exit 1; }
    # ffmpeg-full, not ffmpeg: the plain formula is a slim build without drawtext.
    HOMEBREW_NO_AUTO_UPDATE=1 brew install pkgconf cairo pango ffmpeg-full python@3.13
    command -v latex >/dev/null || HOMEBREW_NO_AUTO_UPDATE=1 brew install texlive
    command -v dvisvgm >/dev/null || HOMEBREW_NO_AUTO_UPDATE=1 brew install dvisvgm
    . "$here/_env.sh"      # puts the keg-only ffmpeg-full first on PATH
    PY="$(brew --prefix python@3.13)/bin/python3.13";;
  windows)
    if ! command -v ffmpeg >/dev/null || ! has_drawtext; then
      if command -v winget >/dev/null; then
        echo "Installing Gyan's full ffmpeg build (winget install Gyan.FFmpeg)..."
        echo "(the first winget use on this machine asks you to accept its source agreement: answer it here)"
        winget install -e --id Gyan.FFmpeg || true
        . "$here/_env.sh"  # finds the new install without reopening the terminal
      fi
      command -v ffmpeg >/dev/null && has_drawtext ||
        { echo "Install a full ffmpeg, reopen the terminal, re-run:  winget install Gyan.FFmpeg"; exit 1; }
    fi
    command -v latex >/dev/null || { echo "Install MiKTeX, reopen the terminal, re-run:  winget install MiKTeX.MiKTeX"; exit 1; }
    PY="$(find_python)" || { echo "Install Python 3.10-3.13:  winget install Python.Python.3.12"; exit 1; };;
  *)
    if command -v apt-get >/dev/null; then
      sudo apt-get update
      sudo apt-get install -y build-essential python3-dev python3-venv libcairo2-dev libpango1.0-dev pkg-config ffmpeg \
        texlive texlive-latex-extra texlive-fonts-extra dvisvgm
    else
      echo "Unsupported OS: install cairo, pango, ffmpeg, a LaTeX distribution and dvisvgm yourself."
    fi
    PY="$(find_python)" || { echo "Python 3.10+ not found"; exit 1; };;
esac
mkdir -p "$EDPIPE_HOME"
# shellcheck disable=SC2086
[ -x "$EDPIPE_PY" ] || $PY -m venv "$V"
# A venv made by uv has no pip; use uv for it then.
pip_install() {
  if "$EDPIPE_PY" -m pip --version >/dev/null 2>&1; then "$EDPIPE_PY" -m pip install -q "$@"
  elif command -v uv >/dev/null; then uv pip install -q --python "$EDPIPE_PY" "$@"
  else "$EDPIPE_PY" -m ensurepip -q && "$EDPIPE_PY" -m pip install -q "$@"; fi
}
pip_install --upgrade pip
pip_install "manim>=0.22.1,<0.23" scipy sympy
# Reading the user's sheet: PDF and Word (pure-Python wheels, about 1 MB).
pip_install "pypdf>=5" "python-docx>=1.1" "python-pptx>=1.0"
# Voice: kokoro-onnx = onnxruntime + espeak-ng (bundled by espeakng-loader); no torch, no admin.
# Wheels: win_amd64, win_arm64, macOS arm64 (14+).
pip_install "kokoro-onnx>=0.6.1,<0.7"
"$EDPIPE_PY" -W ignore "$here/edpipe_voice.py" --fetch >/dev/null
# Renderer: manim-turbo (public, MIT): parallel, incremental, frame-identical to stock Manim.
TURBO_REF="${EDPIPE_TURBO_REF:-v1.1.1}"
pip_install --upgrade "manim-turbo[ffmpeg] @ https://github.com/organicmanan/manim-turbo/archive/refs/tags/$TURBO_REF.zip"
check
