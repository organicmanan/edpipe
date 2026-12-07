"""The lesson brief: the two answers asked before a lesson is written.

lessons/<id>_brief.json, written by the agent from the user's answers (SKILL.md, step 1):

    {"quality": "720p" | "1080p" | "4K", "narration": true | false}

Nothing else. Any other key (pace, voice, videos, only, captions, baseline, goal, mode from an
older brief) is ignored silently. No brief means 720p with narration on.

Fixed: Kokoro voice af_heart, one speaking speed, captions whenever there is narration, one video
per lesson. 1080p and 4K (2160p) render at 60 fps; 4K takes about 2.4x the 1080p time.
"""
import json
import os

QUALITY = {"720p": "-qm", "1080p": "-qh", "4K": "-qk"}
VOICE = "af_heart"
PROFILE = dict(speed=1.0, gap=0.25)   # Kokoro speed; seconds of silence after each line


def path_for(lesson_file):
    return os.path.splitext(lesson_file)[0] + "_brief.json"


def load(lesson_file):
    """The brief beside a lesson file: quality, narration, captions, voice, profile."""
    raw = {}
    p = path_for(lesson_file)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            raw = json.load(f) or {}
    if not isinstance(raw, dict):
        raise ValueError(f"brief {p}: must be a JSON object like {{\"quality\": \"720p\", \"narration\": true}}")
    quality = raw.get("quality", "720p")
    if quality not in QUALITY:
        raise ValueError(f"brief {p}: \"quality\" must be \"720p\", \"1080p\" or \"4K\", got {quality!r}")
    narration = raw.get("narration", True)
    if not isinstance(narration, bool):
        raise ValueError(f"brief {p}: \"narration\" must be JSON true or false (no quotes), got {narration!r}")
    return {"quality": quality, "narration": narration, "captions": narration,
            "voice": VOICE, "profile": dict(PROFILE)}


if __name__ == "__main__":
    # build_video.sh:  edpipe_brief.py <lesson.py>   -> the manim quality flag (-qm or -qh)
    import sys
    try:
        print(QUALITY[load(sys.argv[1])["quality"]])
    except ValueError as e:                     # also a brief that is not valid JSON
        sys.exit(f"edpipe: bad {e}" if str(e).startswith("brief ") else f"edpipe: bad brief {path_for(sys.argv[1])}: {e}")
