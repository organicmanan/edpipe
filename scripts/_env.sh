# Sourced by the edpipe scripts. Sets EDPIPE_HOME (default ~/.edpipe) and EDPIPE_PY (the venv's Python).
# On Windows (Git Bash) $HOME is not always the user profile and a venv has Scripts/, not bin/.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) EDPIPE_OS=windows; _home="$(cygpath -u "$USERPROFILE")"; _bin=Scripts/python.exe;;
  Darwin) EDPIPE_OS=mac; _home="$HOME"; _bin=bin/python;;
  *) EDPIPE_OS=linux; _home="$HOME"; _bin=bin/python;;
esac
EDPIPE_HOME="${EDPIPE_HOME:-$_home/.edpipe}"
# Prefer a full ffmpeg (with the drawtext filter) over a slim one: Homebrew's ffmpeg-full is
# keg-only, and a fresh winget install of Gyan's build is not on PATH until a new terminal.
# Always first, even when it is already somewhere later on PATH behind a slim build.
_ff=""
if [ "$EDPIPE_OS" = mac ] && [ -x /opt/homebrew/opt/ffmpeg-full/bin/ffmpeg ]; then
  _ff=/opt/homebrew/opt/ffmpeg-full/bin
elif [ "$EDPIPE_OS" = windows ] && [ -n "${LOCALAPPDATA:-}" ]; then
  # The newest version when several are installed (sort -V, not the glob's text order).
  _ff="$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin 2>/dev/null |
         sort -V | tail -n 1 || true)"
  [ -n "$_ff" ] && [ -x "$_ff/ffmpeg.exe" ] || _ff=""
fi
if [ -n "$_ff" ]; then
  PATH=":$PATH:"; PATH="${PATH//:$_ff:/:}"; PATH="${PATH#:}"; PATH="$_ff:${PATH%:}"
fi
export PATH
unset _ff
EDPIPE_PY="${EDPIPE_PY:-$EDPIPE_HOME/venv/$_bin}"
