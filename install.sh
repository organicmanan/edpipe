#!/usr/bin/env bash
# edpipe installer / updater for AI coding agents (Claude Code, Codex, and any agent that
# reads ~/.agents/skills). Safe to re-run: the first run installs, later runs update.
# Works on macOS, Linux and Windows (Git Bash).
#
#   curl -fsSL https://raw.githubusercontent.com/organicmanan/edpipe/main/install.sh | bash
#   ... | bash -s -- --setup       also install the Manim/LaTeX toolchain
#   ... | bash -s -- --uninstall   remove the skill links and ~/.edpipe/skill
set -euo pipefail
REPO="${EDPIPE_REPO:-https://github.com/organicmanan/edpipe.git}"
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) WIN=1; USER_HOME="$(cygpath -u "$USERPROFILE")";;   # $HOME may not be the profile here
  *) WIN=0; USER_HOME="$HOME";;
esac
HOME_DIR="${EDPIPE_HOME:-$USER_HOME/.edpipe}"; SKILL="$HOME_DIR/skill"
TARGETS=("$USER_HOME/.claude/skills" "$USER_HOME/.codex/skills" "$USER_HOME/.agents/skills")

# On Windows `ln -s` silently makes a copy that never updates, so a directory junction is used instead.
link() {
  if [ $WIN = 1 ]; then cmd //c mklink //J "$(cygpath -w "$2")" "$(cygpath -w "$1")" >/dev/null
  else ln -sfn "$1" "$2"; fi
}
unlink_dir() {
  if [ $WIN = 1 ]; then cmd //c rmdir "$(cygpath -w "$1")" >/dev/null; else rm "$1"; fi
}

if [ "${1:-}" = "--uninstall" ]; then
  for t in "${TARGETS[@]}"; do
    if [ -L "$t/edpipe" ]; then unlink_dir "$t/edpipe"; echo "removed $t/edpipe"; fi
  done
  rm -rf "$SKILL"; echo "edpipe uninstalled (toolchain venv kept at $HOME_DIR/venv)"; exit 0
fi

command -v git >/dev/null || { echo "edpipe needs git"; exit 1; }
mkdir -p "$HOME_DIR"
if [ -d "$SKILL/.git" ]; then
  # --rebase: the learner's reviews and owned ideas (learner/) are committed in this clone; they
  # are replayed on top of the update instead of blocking it, then pushed back by the next sync.
  git -C "$SKILL" pull --rebase --autostash --quiet || { git -C "$SKILL" rebase --abort 2>/dev/null || true
    echo "edpipe: update failed. $SKILL has diverged; fix or delete it (back up $SKILL/learner first), then re-run."; exit 1; }
  python3 "$SKILL/scripts/edpipe_learner.py" sync 2>/dev/null || python "$SKILL/scripts/edpipe_learner.py" sync 2>/dev/null || true
  echo "edpipe updated to $(cat "$SKILL/VERSION")"
else
  git clone --quiet "$REPO" "$SKILL"     # full history: the learner's commits rebase onto updates
  echo "edpipe $(cat "$SKILL/VERSION") downloaded"
fi
chmod +x "$SKILL"/scripts/*.sh "$SKILL/install.sh"

for t in "${TARGETS[@]}"; do
  mkdir -p "$t"
  if [ -L "$t/edpipe" ]; then unlink_dir "$t/edpipe"
  elif [ -e "$t/edpipe" ]; then echo "skipped $t/edpipe (a non-edpipe folder already exists there)"; continue
  fi
  link "$SKILL" "$t/edpipe" && echo "linked $t/edpipe"
done

if [ "${1:-}" = "--setup" ]; then "$SKILL/scripts/setup.sh"; else
  echo "Next: install the toolchain once with  $SKILL/scripts/setup.sh"
fi
echo "Restart your agent so it picks up the skill. Update any time by re-running this installer."
