"""The lesson brief: what the learner asked for, answered before any lesson is written.

lessons/<id>_brief.json, written by the agent from the user's answers (SKILL.md, step 0):

{
  "quality":   "720p" | "1080p",
  "baseline":  "what the learner already knows; where the lesson starts (free text)",
  "pace":      "ultra-beginner" | "beginner" | "medium" | "fast",
  "narration": true | false,          true: spoken + captions on screen; false: text bubbles only
  "captions":  true | false,          only with narration (default true)
  "voice":     "af_heart",            optional Kokoro voice
  "goal":      "exam on 12 Dec, must solve Q1-Q6"   optional
}

The kit reads it (pace, narration, captions, voice), the build reads the quality.
"""
import json
import os

PACES = {
    #                read-time factor, voice speed, gap after a line (s), time-budget factor,
    #                silent hold after a hard result (s)
    "ultra-beginner": dict(read=1.3, speed=0.90, gap=0.55, budget=1.8, hold=2.5),
    "beginner":       dict(read=1.1, speed=0.95, gap=0.40, budget=1.35, hold=2.0),
    "medium":         dict(read=1.0, speed=1.00, gap=0.25, budget=1.0, hold=1.5),
    "fast":           dict(read=0.8, speed=1.10, gap=0.15, budget=0.7, hold=1.0),
}
QUALITY = {"480p": "-ql", "720p": "-qm", "1080p": "-qh"}
DEFAULT = {"quality": "720p", "baseline": "", "pace": "beginner", "narration": True, "captions": True,
           "voice": None, "goal": ""}


def path_for(lesson_file):
    base = os.path.splitext(lesson_file)[0]
    return base + "_brief.json"


def load(lesson_file):
    """The brief beside a lesson file, checked; defaults when there is none."""
    brief = dict(DEFAULT)
    p = path_for(lesson_file)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            brief.update(json.load(f))
    if brief["pace"] not in PACES:
        raise ValueError(f"brief: pace must be one of {list(PACES)}, got {brief['pace']!r}")
    if brief["quality"] not in QUALITY:
        raise ValueError(f"brief: quality must be one of {list(QUALITY)}, got {brief['quality']!r}")
    brief["narration"] = bool(brief["narration"])
    brief["captions"] = bool(brief["captions"]) and brief["narration"]
    brief["profile"] = PACES[brief["pace"]]
    brief["found"] = os.path.exists(p)
    return brief


if __name__ == "__main__":      # build_video.sh: print the quality flag for a lesson
    import sys
    print(QUALITY[load(sys.argv[1])["quality"]])
