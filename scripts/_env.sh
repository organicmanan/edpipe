# Sourced by the edpipe scripts. Sets EDPIPE_HOME (default ~/.edpipe) and EDPIPE_PY (the venv's Python).
# On Windows (Git Bash) $HOME is not always the user profile and a venv has Scripts/, not bin/.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) EDPIPE_OS=windows; _home="$(cygpath -u "$USERPROFILE")"; _bin=Scripts/python.exe;;
  Darwin) EDPIPE_OS=mac; _home="$HOME"; _bin=bin/python;;
  *) EDPIPE_OS=linux; _home="$HOME"; _bin=bin/python;;
esac
EDPIPE_HOME="${EDPIPE_HOME:-$_home/.edpipe}"
EDPIPE_PY="${EDPIPE_PY:-$EDPIPE_HOME/venv/$_bin}"
