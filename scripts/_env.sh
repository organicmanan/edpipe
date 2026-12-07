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
for _ff in /opt/homebrew/opt/ffmpeg-full/bin /usr/local/opt/ffmpeg-full/bin; do
  [ -x "$_ff/ffmpeg" ] && { PATH="$_ff:$PATH"; break; }
done
if [ "$EDPIPE_OS" = windows ] && [ -n "${LOCALAPPDATA:-}" ]; then
  for _ff in "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin; do
    [ -x "$_ff/ffmpeg.exe" ] && { case ":$PATH:" in *":$_ff:"*) ;; *) PATH="$_ff:$PATH";; esac; break; }
  done
fi
export PATH
unset _ff
EDPIPE_PY="${EDPIPE_PY:-$EDPIPE_HOME/venv/$_bin}"
