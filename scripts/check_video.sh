#!/usr/bin/env bash
# Usage: check_video.sh path/to/video.mp4 [seconds_between_frames]
# Makes numbered contact-sheet pages (<video>_check_001.png, ...) for frame-by-frame review:
# one frame every N seconds (default 1), 9 per page, read left-to-right, top-to-bottom.
# Frames identical to the one before are dropped, so a held screen appears once, not many times.
# Each frame is stamped with its time in the video when this ffmpeg can draw text.
# Also saves the final frame full size as <video>_last.png.
set -euo pipefail
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/_env.sh"   # a full ffmpeg first on PATH, if installed
[ $# -ge 1 ] && [ -f "$1" ] || { echo "usage: check_video.sh video.mp4 [seconds_between_frames]"; exit 1; }
command -v ffmpeg >/dev/null || { echo "check_video: ffmpeg not found on PATH" >&2; exit 1; }
v=$1; step=${2:-1}
base="${v%.mp4}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
rm -f "${base}"_check_[0-9][0-9][0-9].png "${base}_check.png"
tiles="tile=3x3:padding=6:color=0x444444"
pages() { local n=0 f; for f in "${base}"_check_[0-9][0-9][0-9].png; do [ -e "$f" ] || continue; n=$((n + 1)); done; echo "$n"; }
# drawtext needs a font file it can open; fontconfig lookup is missing on many Windows builds.
font=""
for c in "$(command -v cygpath >/dev/null && cygpath -m "${WINDIR:-C:/Windows}")/Fonts/arial.ttf" \
         /System/Library/Fonts/Supplemental/Arial.ttf /System/Library/Fonts/Helvetica.ttc \
         /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf /usr/share/fonts/dejavu/DejaVuSans.ttf; do
  if [ -f "$c" ]; then font="$(printf '%s' "$c" | sed 's/:/\\:/')"; break; fi   # the filter needs C\:/...
done
why=""
# Not a pipe into grep -q: with pipefail, grep exiting early can kill ffmpeg and fail the test.
filters=$(ffmpeg -hide_banner -filters 2>/dev/null) || true
case "$filters" in *" drawtext "*) drawtext=1;; *) drawtext="";; esac
if [ -z "$drawtext" ]; then
  why="this ffmpeg ($(command -v ffmpeg)) was built without the drawtext filter (no libfreetype)"
elif [ -z "$font" ]; then
  why="no font file found for drawtext"
else
  # The time goes on a strip added under each frame, so it never hides part of the picture.
  stamp="scale=640:-2,pad=iw:ih+32:0:0:color=0x222222,drawtext=fontfile='$font':text='%{pts\:hms}':x=8:y=h-th-7:fontsize=22:fontcolor=white"
  if ! err=$(ffmpeg -loglevel error -y -i "$v" -vf "fps=1/$step,mpdecimate,$stamp,$tiles" -fps_mode vfr "${base}_check_%03d.png" 2>&1); then
    why="drawtext failed: $(printf '%s' "$err" | tail -n 2 | tr '\n' ' ')"
    rm -f "${base}"_check_[0-9][0-9][0-9].png
  fi
fi
if [ -n "$why" ]; then
  # No time stamps possible: keep every frame so position still tells the time.
  echo "WARNING: no time stamps: $why"
  ffmpeg -loglevel error -y -i "$v" -vf "fps=1/$step,scale=640:-2,$tiles" -fps_mode vfr "${base}_check_%03d.png" ||
    { echo "check_video: ffmpeg could not make the contact sheets of $v" >&2; exit 1; }
  echo "(frame k on page p is at ((p-1)*9 + k-1) * ${step}s)"
fi
n=$(pages)
[ "$n" -gt 0 ] || { echo "check_video: no contact-sheet pages were made from $v" >&2; exit 1; }
# The last frame of the VIDEO stream. -sseof counts from the end of the file, which is the end of
# the audio when the narration runs longer than the picture, and then finds no frame at all. So
# seek from the video stream's own length, keep overwriting with each decoded frame, and check.
rm -f "${base}_last.png"
vdur=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$v" | tr -d '\r')
case "$vdur" in ''|N/A) vdur=$dur;; esac
# 10 s back: enough to hold a frame even in a very low-fps video; -update 1 keeps the last one.
from=$(awk -v d="$vdur" 'BEGIN { s = d - 10; if (s < 0) s = 0; printf "%.3f", s }')
ffmpeg -loglevel error -y -ss "$from" -i "$v" -map 0:v:0 -update 1 "${base}_last.png"
[ -s "${base}_last.png" ] || { echo "check_video: could not extract the last frame of $v" >&2; exit 1; }
adur=$(ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 "$v" | tr -d '\r')
case "$adur" in ''|N/A) ;; *)
  awk -v a="$adur" -v d="$vdur" 'BEGIN { exit !(a > d + 0.5) }' &&
    echo "WARNING: the audio runs $(awk -v a="$adur" -v d="$vdur" 'BEGIN { printf "%.1f", a - d }')s past the last video frame";;
esac
echo "CHECK: $n page(s) ${base}_check_001.png ...  (${dur}s, frame every ${step}s, 9 per page)"
echo "LAST:  ${base}_last.png"
