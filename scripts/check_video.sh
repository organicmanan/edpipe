#!/usr/bin/env bash
# Usage: check_video.sh path/to/video.mp4 [seconds_between_frames]
# Makes numbered contact-sheet pages (<video>_check_001.png, ...) for frame-by-frame review:
# one frame every N seconds (default 1), 9 per page, read left-to-right, top-to-bottom.
# Frames identical to the one before are dropped, so a held screen appears once, not many times.
# Each frame is stamped with its time in the video when this ffmpeg can draw text.
# Also saves the final frame full size as <video>_last.png.
set -euo pipefail
[ $# -ge 1 ] && [ -f "$1" ] || { echo "usage: check_video.sh video.mp4 [seconds_between_frames]"; exit 1; }
v=$1; step=${2:-1}
base="${v%.mp4}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
rm -f "${base}"_check_[0-9][0-9][0-9].png "${base}_check.png"
tiles="tile=3x3:padding=6:color=0x444444"
pages() { ls "${base}"_check_[0-9][0-9][0-9].png 2>/dev/null | wc -l; }
# drawtext needs a font file it can open; fontconfig lookup is missing on many Windows builds.
font=""
for c in "$(command -v cygpath >/dev/null && cygpath -m "${WINDIR:-C:/Windows}")/Fonts/arial.ttf" \
         /System/Library/Fonts/Supplemental/Arial.ttf /System/Library/Fonts/Helvetica.ttc \
         /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf /usr/share/fonts/dejavu/DejaVuSans.ttf; do
  if [ -f "$c" ]; then font="$(printf '%s' "$c" | sed 's/:/\\:/')"; break; fi   # the filter needs C\:/...
done
if [ -n "$font" ]; then
  # The time goes on a strip added under each frame, so it never hides part of the picture.
  stamp="scale=640:-2,pad=iw:ih+32:0:0:color=0x222222,drawtext=fontfile='$font':text='%{pts\:hms}':x=8:y=h-th-7:fontsize=22:fontcolor=white"
  ffmpeg -loglevel error -y -i "$v" -vf "fps=1/$step,mpdecimate,$stamp,$tiles" -fps_mode vfr "${base}_check_%03d.png" 2>/dev/null || true
fi
if [ "$(pages)" = 0 ]; then
  # No time stamps possible: keep every frame so position still tells the time.
  ffmpeg -loglevel error -y -i "$v" -vf "fps=1/$step,scale=640:-2,$tiles" -fps_mode vfr "${base}_check_%03d.png"
  echo "(no time stamps: frame k on page p is at ((p-1)*9 + k-1) * ${step}s)"
fi
ffmpeg -loglevel error -y -sseof -0.1 -i "$v" -frames:v 1 "${base}_last.png"
echo "CHECK: $(pages) page(s) ${base}_check_001.png ...  (${dur}s, frame every ${step}s, 9 per page)"
echo "LAST:  ${base}_last.png"
