#!/usr/bin/env bash
# edpipe: build one lesson into one narrated video.
# Usage: build_video.sh lessons/<lesson>.py [-ql|-qm|-qh|-qk] [--check] [--all]
#   Quality: the option wins, else the brief (lessons/<lesson>_brief.json: "720p" -> -qm,
#            "1080p" -> -qh at 60 fps, "4K" -> -qk at 60 fps), else 720p. -ql (480p15) is the quick draft.
#   --check  run every layout gate without drawing a single frame (seconds, not minutes). Do this
#            first. It also starts the narration's synthesis in the background, so the render finds
#            it ready.
#   --all    render every section again. Without it only sections whose code changed are rendered.
#   Section scenes must be named S01_..., S02_... (viewing order). Only those are rendered and joined.
#   Output: videos/<lesson>.mp4 with one chapter per section, plus videos/<lesson>.srt when narrated.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
. "$here/_env.sh"
py="$EDPIPE_PY"
usage="usage: build_video.sh lessons/<lesson>.py [-ql|-qm|-qh|-qk] [--check] [--all]"
[ $# -ge 1 ] && [ -f "$1" ] || { echo "$usage"; exit 1; }
[ -x "$py" ] || { echo "edpipe: run $here/setup.sh first (no Python at $py)"; exit 1; }
f="$1"; shift
q=""; check=0; all=0
while [ $# -gt 0 ]; do
  a="$1"; shift
  case "$a" in
    -ql|-qm|-qh|-qk) q="$a";;
    --check) check=1;;
    --all) all=1;;
    *) echo "bad option $a"; echo "$usage"; exit 1;;
  esac
done
lesson_dir="$(cd "$(dirname "$f")" && pwd)"; name="$(basename "$f" .py)"
# Quality: the option wins, else the brief (lessons/<lesson>_brief.json), else 720p.
# The brief is checked either way, so a bad one stops the build here with one clear line.
bq="$(PYTHONPATH="$here" "$py" "$here/edpipe_brief.py" "$f" | tr -d '\r')" || exit 1
[ -n "$q" ] || q="$bq"
out="${EDPIPE_OUT:-$(dirname "$lesson_dir")/videos}"; mkdir -p "$out"
case "$q" in -ql) res=480p15;; -qm) res=720p30;; -qh) res=1080p60;; -qk) res=2160p60;;
  *) echo "edpipe: bad quality '$q' from the brief"; exit 1;; esac
cd "$lesson_dir"

# The sections are read from the file, so a renamed or deleted scene can never leak into the video.
scenes="$(grep -oE '^class S[0-9]{2}_[A-Za-z0-9_]*' "$name.py" | sed 's/^class //' | sort || true)"
[ -n "$scenes" ] || { echo "edpipe: no section scenes (class S01_..., S02_...) in $name.py"; exit 1; }
dup="$(echo "$scenes" | cut -c1-3 | uniq -d | tr '\n' ' ')"
[ -z "$dup" ] || { echo "edpipe: section numbers used twice: $dup"; exit 1; }

export PYTHONPATH="$here:$lesson_dir${PYTHONPATH:+:$PYTHONPATH}"
# Compiled bytecode is kept (outside the lesson folder): every section is its own Python process.
unset PYTHONDONTWRITEBYTECODE
export EDPIPE_HOME PYTHONPYCACHEPREFIX="${PYTHONPYCACHEPREFIX:-$EDPIPE_HOME/pycache}"
# A newer edpipe? One "UPDATE:" line (checked at most daily, 2 s timeout, silent if offline).
"$py" "$here/edpipe_update.py" || true
log="$(mktemp)"; trap 'rm -f "$log"' EXIT
gates="${name}_layout.txt"

# The trace is the solution's output: if the solution changed since (or never wrote it), run it first.
sol="${name}_solution.py"; tr="${name}_trace.json"
if [ -f "$sol" ] && { [ "$sol" -nt "$tr" ] && [ -f "$tr" ] || { [ ! -f "$tr" ] && grep -q 'edpipe_trace.save' "$sol"; }; }; then
  if ! "$py" "$sol" >"$log" 2>&1; then
    tail -40 "$log"; echo "edpipe: $sol FAILED (fix it, then build again)"; exit 1
  fi
  echo "SOLUTION: ran $sol (trace was stale)"
fi

report_gates() {
  if [ -s "${name}_warnings.txt" ]; then
    echo "WARNINGS (not gates; fix if they show in the video):"; sed 's/^/WARNING: /' "${name}_warnings.txt"
  fi
  if [ -s "$gates" ]; then
    echo "GATES FAILED (each line is a defect; the video is a draft until this list is empty):"
    cat "$gates"
    exit 2
  fi
  echo "GATES: passed. Nothing cut off or over the section label, no text touching text or crossed by a line,"
  echo "       no text under size 22, no bubble covering anything, every spoken line fits 2 caption lines."
}

warm_voice() {
  # Synthesise the recorded spoken lines in the background (2 threads, detached, one at a time per
  # machine), so the render finds them cached: Kokoro takes about 0.45 s per second of speech.
  local vj="$lesson_dir/${name}_voice.json"
  if [ "${EDPIPE_WARM:-1}" != 0 ] && [ -s "$vj" ] && [ "$vj" -nt "$lesson_dir/$name.py" ]; then
    ( EDPIPE_VOICE_THREADS=2 "$py" "$here/edpipe_voice.py" --warm "$vj" </dev/null >/dev/null 2>&1 & )
  fi
}

if [ "$check" = 1 ]; then
  # Every section runs with no frames drawn, all at the same time. Bubble placement, the frame
  # guard and the layout gates all run exactly as in a real render.
  # shellcheck disable=SC2086
  if ! "$py" "$here/render_sections.py" check "$name.py" - - - $scenes -- $scenes >"$log" 2>&1; then
    # Every crashed section, then every gate defect from the sections that ran: one run, the whole list.
    cat "$log"
    if [ -s "$gates" ]; then echo "GATES FAILED as well:"; cat "$gates"; fi
    warm_voice
    echo "edpipe: check FAILED (fix every item above, then check again)"; exit 1
  fi
  grep -a "^check time per section" "$log" || true
  warm_voice
  report_gates
  echo "NEXT:  render with the same command without --check."
  exit 0
fi

# Renderer: manim-turbo (parallel, frame-identical, shared caches) when installed, else render_sections.py.
turbo=0
if [ "${EDPIPE_TURBO:-1}" != 0 ] && "$py" -c "import manim_turbo" 2>/dev/null; then turbo=1; fi
tq="${q#-q}"
# Render from a frozen copy of the lesson and the files it imports, so the lesson can be edited (the
# next section written, a fix made) while this render runs: section processes start at different
# times and would otherwise read whatever the file holds then. The render works inside the copy's
# folder, which keeps its own media/ (clips reused by the next build); the merged voice
# timings and the gate list are copied back beside the lesson at the end.
snap="$lesson_dir/.edpipe_snapshot/$name"
mkdir -p "$snap"
# One render of a lesson at a time: a second build would overwrite the copy the first is reading.
lock="$snap/.lock"
if ! mkdir "$lock" 2>/dev/null; then
  other="$(cat "$lock/pid" 2>/dev/null || true)"
  if [ -n "$other" ] && kill -0 "$other" 2>/dev/null; then
    echo "edpipe: another build of $name is rendering (pid $other). Wait for it to finish, then build again."; exit 1
  fi
  rm -rf "${lock:?}"; mkdir "$lock"          # left behind by a build that was killed
fi
echo $$ > "$lock/pid"
trap 'rm -f "$log"; rm -rf "${lock:?}"' EXIT
rm -f "$snap"/*.py "$snap"/*_brief.json "$snap"/*_trace.json
cp "$name.py" "$snap/"
if [ -f "${name}_brief.json" ]; then cp "${name}_brief.json" "$snap/"; fi
if [ -f "${name}_trace.json" ]; then cp "${name}_trace.json" "$snap/"; fi
while IFS= read -r d; do
  d="${d%$'\r'}"
  if [ -n "$d" ]; then cp "$d" "$snap/"; fi
done < <("$py" "$here/section_hashes.py" "$name.py" --deps)
export PYTHONPATH="$snap:$PYTHONPATH"
# Images and other files the lesson opens by name are still found in the lesson folder (edpipe_kit).
export EDPIPE_LESSON_DIR="$lesson_dir"
cd "$snap"
src="$name.py"
if [ "$turbo" = 1 ]; then clips="media/turbo/$name/$tq"; else clips="media/videos/$name/$res"; fi
mkdir -p "$clips"
# Which sections changed since they were last rendered at this quality? (edpipe's fingerprint also
# covers the kit, the lesson's own imports, the trace and the brief, which a plain renderer can't see.)
state="$clips/_hashes.txt"; touch "$state"
new="$("$py" "$here/section_hashes.py" "$src" "$q")"
todo=""
for s in $scenes; do
  h="$(echo "$new" | awk -v s="$s" '$1==s{print $2}')"
  old="$(awk -v s="$s" '$1==s{print $2}' "$state")"
  if [ "$all" = 1 ] || [ "$h" != "$old" ] || [ ! -f "$clips/$s.mp4" ] || [ ! -f "media/parts/$name/$s.json" ]; then
    todo="$todo $s"
  fi
done
if [ -n "$todo" ]; then
  echo "RENDER:$todo"
  # One process per section, all at once (render_sections.py). A section that succeeds is recorded
  # at once, so after a failure only the failed sections render again.
  echo "$new" > "$clips/_new_hashes.txt"
  if [ "$turbo" = 1 ]; then
    # manim-turbo's own speed-ups replace edpipe_fast's (same patches, applied once).
    # shellcheck disable=SC2086
    if ! EDPIPE_FAST=0 "$py" -m manim_turbo render "$src" $todo -q "$tq" --all -o "$clips/_changed.mp4" >"$log" 2>&1; then
      tail -60 "$log"; echo "edpipe: render FAILED"; exit 1
    fi
    rm -f "$clips/_changed.mp4"
    for s in $todo; do
      awk -v s="$s" '$1!=s' "$state" > "$state.tmp"; mv "$state.tmp" "$state"
      echo "$new" | awk -v s="$s" '$1==s' >> "$state"
    done
    # Every rendered section wrote its part (gates, real voice timings): merge them.
    # shellcheck disable=SC2086
    "$py" "$here/render_sections.py" merge "$src" - - - -- $scenes
  else
    # shellcheck disable=SC2086
    if ! "$py" "$here/render_sections.py" render "$src" "$q" "$state" "$clips/_new_hashes.txt" $todo -- $scenes >"$log" 2>&1; then
      tail -60 "$log"; echo "edpipe: render FAILED"; exit 1
    fi
  fi
else
  echo "RENDER: nothing changed, every section reused"
  # shellcheck disable=SC2086
  "$py" "$here/render_sections.py" merge "$src" - - - -- $scenes
fi

# Join the clips into one video. The list sits next to the clips and names them relatively, which
# every ffmpeg build can read.
: > "$clips/_join.txt"
for s in $scenes; do
  [ -f "$clips/$s.mp4" ] || { echo "edpipe: $s was not rendered"; exit 1; }
  echo "file '$s.mp4'" >> "$clips/_join.txt"
done
ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i "$clips/_join.txt" -c copy "$out/$name.mp4"
# Chapters (one per section) and, when narrated, the .srt beside the video.
# shellcheck disable=SC2086
"$py" "$here/edpipe_post.py" "$name" "$out/$name.mp4" "$clips" $scenes </dev/null
# The merged results belong beside the lesson (the next --check and the voice warm-up read them there).
for x in _voice.json _layout.txt _warnings.txt; do
  if [ -f "$name$x" ]; then cp "$name$x" "$lesson_dir/"; else rm -f "$lesson_dir/$name$x"; fi
done
echo "SECTIONS: $(echo $scenes)"
echo "CLIPS: $(cd "$clips" && { pwd -W 2>/dev/null || pwd; })   (one <Section>.mp4 per section)"
# Paths the user can open: Windows-style under Git Bash (cygpath -m), unchanged elsewhere.
winpath() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else echo "$1"; fi; }
echo "VIDEO: $(winpath "$out/$name.mp4")"
if [ -f "$out/$name.srt" ]; then echo "CAPTIONS: $(winpath "$out/$name.srt")"; fi
report_gates
echo "DONE."
