"""After the join: chapters (one per section) and, with narration, captions, written into the mp4.

    python edpipe_post.py <lesson> <video.mp4> <clip_dir> <S01_...> <S02_...> ...

Run from the lesson folder. Reads media/parts/<lesson>/<Section>.json (section label, spoken lines
with their start times inside the section) and each section clip's duration. Writes:
  <video>.srt           captions as a sidecar file (narrated lessons only)
  chapters inside <video> (stream copy, no re-encode)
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
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main():
    lesson, video, clips, sections = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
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
        chapters.append((offset, offset + d, part.get("section") or s))
        for line in part.get("voice", []):
            if line.get("spoken", True):
                cues.append((offset + line["start"], offset + line["start"] + line["duration"], line["text"]))
        offset += d

    brief = {}
    if os.path.exists(f"{lesson}_brief.json"):
        with open(f"{lesson}_brief.json", encoding="utf-8") as f:
            brief = json.load(f)
    narrated = brief.get("narration", True)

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
    # No embedded subtitle track: the captions are drawn into the picture already, and ffmpeg's mp4
    # muxer garbles chapters next to a mov_text track. Players pick up <video>.srt beside the mp4.
    cmd += ["-map", "0:v", "-map", "0:a?"]
    tmp = video + ".tmp.mp4"
    cmd += ["-map_metadata", "1", "-map_chapters", "1", "-c:v", "copy", "-c:a", "copy", tmp]
    subprocess.run(cmd, check=True)
    os.replace(tmp, video)
    os.remove(meta)
    print(f"CHAPTERS: {len(chapters)}" + (f"   CAPTIONS: {len(cues)} lines -> {srt}" if narrated and cues else ""))


if __name__ == "__main__":
    main()
