"""After the join: chapters (one per section) and, with narration, captions as a sidecar.

    python edpipe_post.py <lesson> <video.mp4> <clip_dir> <Section> <Section> ...
    python edpipe_post.py --pad-audio <clip_dir> <Section> ...     (before the join)

Run from the lesson folder. Chapter titles: each section's CHAPTER = "..." or its class name.
Reads media/parts/<lesson>/<Section>.json (spoken lines with their start times inside the section,
written by Narrated) and each section clip's duration. Writes:
  <video>.srt           captions as a sidecar file (narrated lessons only; nothing is drawn)
  chapters inside <video> (stream copy, no re-encode)
With captions, the finished video's audio is checked against them (sync_check): every caption must
start and end where speech starts and ends (within 0.25 s), and no speech may run outside a
caption. A mismatch prints SYNC FAILED and exits 3 (the video is left in place for a look).
    python edpipe_post.py --sync <video.mp4> <video.srt>       (the same check on its own)
--pad-audio: when some clips have an audio track and others do not (a plain Scene in a narrated
lesson), give the silent ones a silent track of the same format, so the stream-copy join works.
"""
import json
import os
import shutil
import subprocess
import sys


def ffmpeg():
    exe = os.environ.get("EDPIPE_FFMPEG") or shutil.which("ffmpeg")
    if not exe:
        try:
            import imageio_ffmpeg
            exe = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            sys.exit("edpipe_post: no ffmpeg on PATH and no imageio-ffmpeg")
    return exe


def duration(path):
    import av
    with av.open(path) as c:
        return c.duration / 1e6


def stamp(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def pad_audio(clips, sections):
    import av
    have, missing = None, []
    for s in sections:
        p = os.path.join(clips, s + ".mp4")
        if not os.path.exists(p):
            continue
        with av.open(p) as c:
            a = [st for st in c.streams if st.type == "audio"]
            if a:
                have = have or (a[0].codec_context.name, a[0].codec_context.sample_rate,
                                a[0].codec_context.channels if hasattr(a[0].codec_context, "channels")
                                else a[0].codec_context.layout.nb_channels)
            else:
                missing.append(p)
    if have is None or not missing:
        return
    codec, rate, ch = have
    for p in missing:
        tmp = p + ".pad.mp4"
        subprocess.run([ffmpeg(), "-nostdin", "-loglevel", "error", "-y", "-i", p, "-f", "lavfi", "-i",
                        f"anullsrc=r={rate}:cl={'mono' if ch == 1 else 'stereo'}", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", codec, "-shortest", tmp], check=True)
        os.replace(tmp, p)
    print(f"AUDIO: silent track added to {len(missing)} section(s) without narration")


SYNC_TOL = 0.25      # seconds; measured offsets on Kokoro lines are 0.05-0.09 s


def speech(video):
    """Speech intervals in the video's audio, from ffmpeg silencedetect (below -40 dB for 0.12 s =
    silence). None when the video has no audio track."""
    import re
    r = subprocess.run([ffmpeg(), "-nostdin", "-hide_banner", "-i", video, "-map", "0:a:0?", "-af",
                        "silencedetect=noise=-40dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    if "silencedetect" not in r.stderr:
        return None
    end = duration(video)
    gaps = [(float(a), float(b)) for a, b in re.findall(
        r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)", r.stderr)]
    tail = re.findall(r"silence_start: ([\d.]+)(?![\s\S]*silence_end)", r.stderr)
    if tail:
        gaps.append((float(tail[0]), end))
    out, t = [], 0.0
    for a, b in gaps:
        if a - t > 1e-3:
            out.append((t, a))
        t = b
    if end - t > 0.12:
        out.append((t, end))
    return out


def sync_check(video, cues):
    """Captions vs the audio actually in the finished video. Returns a list of problems."""
    sp = speech(video)
    if sp is None:
        return ["the video has no audio track, but it has captions"]
    bad = []
    for i, (a, b, text) in enumerate(cues, 1):
        line = f"caption {i} ({stamp(a)}, '{text[:40]}')"
        if not any(abs(x - a) <= SYNC_TOL for x, _ in sp):
            near = min(sp, key=lambda iv: abs(iv[0] - a))[0] if sp else None
            bad.append(f"{line}: no speech starts at its start" +
                       (f" (nearest speech start {near - a:+.2f} s)" if near is not None else ""))
        if not any(abs(y - b) <= SYNC_TOL for _, y in sp):
            bad.append(f"{line}: speech does not end at its end ({stamp(b)})")
    for x, y in sp:
        covered = sum(max(0.0, min(y, b) - max(x, a)) for a, b, _ in cues)
        if (y - x) - covered > SYNC_TOL:
            bad.append(f"speech at {stamp(x)}-{stamp(y)} has no caption")
    return bad


def read_srt(path):
    import re
    def sec(t):
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    with open(path, encoding="utf-8") as f:
        blocks = f.read().strip().split("\n\n")
    cues = []
    for blk in blocks:
        m = re.search(r"(\S+) --> (\S+)\n(.*)", blk, re.S)
        if m:
            cues.append((sec(m.group(1)), sec(m.group(2)), m.group(3).strip()))
    return cues


def report_sync(video, cues):
    bad = sync_check(video, cues)
    if bad:
        print("SYNC FAILED (narration and captions disagree):")
        print("\n".join(bad))
        sys.exit(3)
    print(f"SYNC: {len(cues)} captions match the narration (within {SYNC_TOL} s)")


def main():
    if sys.argv[1] == "--sync":
        report_sync(sys.argv[2], read_srt(sys.argv[3]))
        return
    if sys.argv[1] == "--pad-audio":
        pad_audio(sys.argv[2], sys.argv[3:])
        return
    lesson, video, clips, sections = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import section_hashes
    titles = {x["name"]: x["chapter"] for x in section_hashes.sections(f"{lesson}.py")}
    offset, chapters, cues = 0.0, [], []
    for s in sections:
        clip = os.path.join(clips, s + ".mp4")
        if not os.path.exists(clip):
            continue
        d = duration(clip)
        part = {}
        p = os.path.join("media", "parts", lesson, s + ".json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                part = json.load(f)
        chapters.append((offset, offset + d, titles.get(s) or s))
        for line in part.get("voice") or []:
            if line.get("spoken", True):
                cues.append((offset + line["start"], offset + line["start"] + line["duration"], line["text"]))
        offset += d

    import edpipe_brief
    narrated = edpipe_brief.load(f"{lesson}.py")["narration"] and os.environ.get("EDPIPE_VOICE", "").lower() not in (
        "off", "0", "none", "silent", "false")

    meta = video + ".ffmeta"
    with open(meta, "w", encoding="utf-8") as f:
        f.write(";FFMETADATA1\n")
        for a, b, title in chapters:
            title = title.replace("=", r"\=").replace(";", r"\;").replace("#", r"\#")
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(a * 1000)}\nEND={int(b * 1000)}\ntitle={title}\n")
    cmd = [ffmpeg(), "-nostdin", "-loglevel", "error", "-y", "-i", video, "-i", meta]
    srt = os.path.splitext(video)[0] + ".srt"
    if narrated and cues:
        with open(srt, "w", encoding="utf-8") as f:
            for i, (a, b, text) in enumerate(cues, 1):
                f.write(f"{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n\n")
    elif os.path.exists(srt):           # left by a narrated build: it no longer matches
        os.remove(srt)
    # No embedded subtitle track: ffmpeg's mp4 muxer garbles chapters next to a mov_text track.
    # Players pick up <video>.srt beside the mp4.
    cmd += ["-map", "0:v", "-map", "0:a?"]
    tmp = video + ".tmp.mp4"
    cmd += ["-map_metadata", "1", "-map_chapters", "1", "-c:v", "copy", "-c:a", "copy", tmp]
    subprocess.run(cmd, check=True)
    os.replace(tmp, video)
    os.remove(meta)
    print(f"CHAPTERS: {len(chapters)}" + (f"   CAPTIONS: {len(cues)} lines -> {srt}" if narrated and cues else ""))
    if narrated and cues:
        report_sync(video, cues)


if __name__ == "__main__":
    main()
