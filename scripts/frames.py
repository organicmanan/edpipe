#!/usr/bin/env python3
"""frames.py: pull the settled frame at the END of every beat out of a clip, for a vision review.

usage: python scripts/frames.py <video> [--beats beats.json] [--every N] [--out dir]

Where the beats come from, first match wins:
  --beats FILE   JSON list of beat START times in seconds, measured in <video>:
                 [0, 4.2, 9.0], or [{"start": 0, "label": "question"}, ...], or {"beats": [...]}.
  --every N      a beat every N seconds.
  (neither)      scene changes found by ffmpeg, select='gt(scene,0.08)'. Hits closer than
                 --gap seconds are one change. Manim on a dark board often scores below 0.08,
                 so with too few changes the threshold steps down (0.02, 0.006), and after
                 that it samples every 4 s. No stretch longer than --max-gap goes unsampled.

One frame is taken --settle seconds (default 0.15) before the next beat starts, and before the
end of the video for the last beat: the screen as the viewer last saw it, not a blur mid-move.

Output, in --out (default: <video folder>/<video name>_frames):
  frames/f_0001.png ...   one frame per beat, with "b01 0m04.1s" printed under it
  page_001.png ...        contact pages, --cols x --rows frames each (default 3 x 3)
  manifest.json           {"video", "duration", "mode", "pages", "frames": [{"frame", "time",
                          "beat", "beat_start", "beat_end", "label", "page", "cell"}]}

Standard library plus ffmpeg only. ffmpeg is taken from PATH, else from the imageio_ffmpeg package.
Exit codes: 0 done, 1 bad input, 2 ffmpeg missing or failed.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def die(msg, code=1):
    print("frames.py: " + msg, file=sys.stderr)
    sys.exit(code)


def find_ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        die("ffmpeg is not on PATH and the imageio_ffmpeg package is not installed "
            "(pip install imageio-ffmpeg)", 2)


def run(args):
    """Run ffmpeg without a shell (so paths with spaces are safe). Returns (exit code, stderr)."""
    p = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return p.returncode, p.stderr.decode("utf-8", errors="replace")


def duration_of(ff, video):
    # imageio_ffmpeg ships no ffprobe, so read the banner ffmpeg prints for its input.
    _, err = run([ff, "-hide_banner", "-i", video])
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", err)
    if not m:
        die("cannot read the length of %s (is it a video?)" % video, 2)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def read_beats(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        die("cannot read beats file %s: %s" % (path, e))
    if isinstance(data, dict):
        data = data.get("beats", data.get("starts"))
    if not isinstance(data, list) or not data:
        die("beats file must be a JSON list of start times (or of objects with \"start\")")
    starts, labels = [], []
    for b in data:
        if isinstance(b, dict):
            t = b.get("start", b.get("t", b.get("time")))
            labels.append(str(b.get("label", b.get("name", ""))))
        else:
            t = b
            labels.append("")
        if not isinstance(t, (int, float)) or isinstance(t, bool):
            die("beats file: %r is not a start time in seconds" % (b,))
        starts.append(float(t))
    order = sorted(range(len(starts)), key=lambda i: starts[i])
    return [starts[i] for i in order], [labels[i] for i in order]


def scene_changes(ff, video, threshold, gap):
    """Times where the picture starts to change. A burst of hits (one animation) counts once."""
    vf = "fps=10,scale=320:-2,select='gt(scene,%g)',showinfo" % threshold
    code, err = run([ff, "-hide_banner", "-i", video, "-an", "-vf", vf, "-f", "null", "-"])
    if code != 0:
        die("scene detection failed:\n" + err[-600:], 2)
    hits = [float(x) for x in re.findall(r"pts_time:\s*([0-9.]+)", err)]
    cuts, last = [], None
    for t in hits:
        if last is None or t - last > gap:
            cuts.append(t)
        last = t
    return cuts


def font_arg():
    """fontfile=... for drawtext, or "" to let ffmpeg pick. The drive colon must be escaped."""
    for p in (r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\arial.ttf",
              "/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
              "/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/Menlo.ttc",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans.ttf"):
        if os.path.isfile(p):
            return "fontfile='%s':" % p.replace("\\", "/").replace(":", "\\:")
    return ""


def stamp(t):
    return "%dm%04.1fs" % (int(t // 60), t - 60 * int(t // 60))


def grab(ff, video, t, dest, width, text, labelled):
    """One frame at time t, scaled to `width`, with `text` on a strip under it."""
    strip = max(22, width // 22)
    vf = "scale=%d:-2,pad=iw:ih+%d:0:0:color=0x202020" % (width, strip)
    if labelled:
        vf += (",drawtext=%stext='%s':fontcolor=white:fontsize=%d:x=8:y=h-%d"
               % (font_arg(), text, int(strip * 0.72), int(strip * 0.88)))
    err = ""
    for back in (0.0, 0.3, 1.0):          # a seek on the very last frames can return nothing
        ts = max(0.0, t - back)
        code, err = run([ff, "-hide_banner", "-loglevel", "error", "-y", "-ss", "%.3f" % ts,
                         "-i", video, "-frames:v", "1", "-an", "-vf", vf, dest])
        if code == 0 and os.path.isfile(dest) and os.path.getsize(dest) > 0:
            return ts, ""
    return None, err


def main():
    ap = argparse.ArgumentParser(
        description="Extract the settled frame at the end of each beat, tile contact pages, write a manifest.",
        epilog="Beats come from --beats, else --every, else ffmpeg scene changes "
               "(the threshold steps down, then one frame every 4 s, when it finds too few).")
    ap.add_argument("video")
    ap.add_argument("--beats", help="JSON list of beat start times (seconds in this video)")
    ap.add_argument("--every", type=float, help="no beats file: a beat every N seconds")
    ap.add_argument("--out", help="output folder (default: <video name>_frames beside the video)")
    ap.add_argument("--scene", type=float, default=0.08, help="scene-change threshold (default 0.08)")
    ap.add_argument("--gap", type=float, default=1.5, help="scene hits closer than this are one change (s)")
    ap.add_argument("--max-gap", type=float, default=12.0, help="scene mode: longest stretch without a frame (s)")
    ap.add_argument("--settle", type=float, default=0.15, help="how long before the next beat to look (s)")
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--rows", type=int, default=3)
    ap.add_argument("--width", type=int, default=640, help="width of one tile in pixels")
    a = ap.parse_args()

    video = os.path.abspath(a.video)
    if not os.path.isfile(video):
        die("no such video: " + video)
    if a.every is not None and a.every <= 0:
        die("--every must be above 0")
    if a.cols < 1 or a.rows < 1 or a.width < 160:
        die("--cols and --rows must be 1 or more, --width 160 or more")
    out = os.path.abspath(a.out) if a.out else os.path.splitext(video)[0] + "_frames"
    fdir = os.path.join(out, "frames")
    if os.path.isdir(out):                 # clear only what an earlier run of this script wrote
        for d, pat in ((fdir, r"f_\d+\.png$"), (out, r"page_\d+\.png$")):
            if os.path.isdir(d):
                for n in os.listdir(d):
                    if re.match(pat, n):
                        os.remove(os.path.join(d, n))
    os.makedirs(fdir, exist_ok=True)

    ff = find_ffmpeg()
    dur = duration_of(ff, video)

    labels = None
    if a.beats:
        mode = "beats"
        starts, labels = read_beats(a.beats)
    elif a.every:
        mode = "every"
        starts = [i * a.every for i in range(int(dur / a.every) + 1)]
    else:
        mode = "scene"
        # Manim on a dark board changes few pixels per frame, so 0.08 often finds almost nothing:
        # step the threshold down until there is about one change per 30 s, else sample.
        cuts, used = [], a.scene
        for th in sorted({a.scene, min(a.scene, 0.02), min(a.scene, 0.006)}, reverse=True):
            cuts, used = scene_changes(ff, video, th, a.gap), th
            if len(cuts) >= max(2, dur / 30):
                break
        if len(cuts) < max(2, dur / 30):
            mode, a.every = "every", 4.0
            print("frames.py: too few scene changes, sampling every 4 s instead")
            starts = [i * 4.0 for i in range(int(dur / 4.0) + 1)]
        else:
            if used != a.scene:
                print("frames.py: scene threshold lowered to %g" % used)
            a.scene = used
            starts = [0.0] + [c for c in cuts if c > 0.5]
            # A long stretch with no detected change still gets a look every --max-gap seconds.
            full = []
            for i, s0 in enumerate(starts):
                e0 = starts[i + 1] if i + 1 < len(starts) else dur
                k = max(1, int((e0 - s0) / a.max_gap + 0.999))
                full += [s0 + j * (e0 - s0) / k for j in range(k)]
            starts = full
    # Beats that start after the video ends, or last under 0.3 s, have no settled frame.
    starts = [s for s in starts if 0 <= s < dur - 0.05]
    if labels is not None and len(labels) != len(starts):
        labels = None
    if not starts:
        die("no beat starts inside the video (length %.1f s)" % dur)
    beats = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else dur
        if e - s >= 0.3 or i + 1 == len(starts):
            beats.append((i, s, e))

    # drawtext is missing from some ffmpeg builds: try once, go on without labels if it fails.
    probe = os.path.join(fdir, "f_0000.png")
    labelled = grab(ff, video, 0.0, probe, a.width, "b00 0m00.0s", True)[0] is not None
    if os.path.isfile(probe):
        os.remove(probe)
    if not labelled:
        print("frames.py: this ffmpeg cannot draw text; frames are unlabelled, times are in manifest.json")

    def one(job):
        n, (i, s, e) = job
        t = max(s, e - a.settle)
        name = "f_%04d.png" % n
        got, err = grab(ff, video, t, os.path.join(fdir, name), a.width, "b%02d %s" % (i + 1, stamp(t)), labelled)
        return n, i, s, e, got, name, err

    jobs = list(enumerate(beats, 1))
    with ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 2)) as pool:
        done = list(pool.map(one, jobs))
    bad = [d for d in done if d[4] is None]
    if bad:
        die("ffmpeg could not extract %d frame(s); first error:\n%s" % (len(bad), bad[0][6][-600:]), 2)

    per = a.cols * a.rows
    pages = []
    for p in range((len(done) + per - 1) // per):
        page = os.path.join(out, "page_%03d.png" % (p + 1))
        code, err = run([ff, "-hide_banner", "-loglevel", "error", "-y", "-start_number", str(p * per + 1),
                         "-i", os.path.join(fdir, "f_%04d.png"),
                         "-vf", "tile=%dx%d:padding=6:margin=6:color=0x101010" % (a.cols, a.rows),
                         "-frames:v", "1", page])
        if code != 0 or not os.path.isfile(page) or os.path.getsize(page) == 0:
            die("could not tile page %d:\n%s" % (p + 1, err[-600:]), 2)
        pages.append(page)

    frames = []
    for n, i, s, e, got, name, _ in done:
        k = n - 1
        frames.append({"frame": os.path.join(fdir, name), "time": round(got, 3), "beat": i + 1,
                       "beat_start": round(s, 3), "beat_end": round(e, 3),
                       "label": labels[i] if labels else "",
                       "page": pages[k // per], "cell": k % per + 1})
    manifest = os.path.join(out, "manifest.json")
    with open(manifest, "w", encoding="utf-8") as f:
        json.dump({"video": video, "duration": round(dur, 3), "mode": mode, "scene_threshold": a.scene if mode == "scene" else None, "labelled": labelled,
                   "cols": a.cols, "rows": a.rows, "pages": pages, "frames": frames}, f, indent=1)

    print("FRAMES: %d beats (%s), %d pages, video %.1f s" % (len(frames), mode, len(pages), dur))
    for p in pages:
        print("PAGE: " + p)
    print("MANIFEST: " + manifest)


if __name__ == "__main__":
    main()
