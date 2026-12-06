"""The lesson brief: what the learner asked for, answered before any lesson is written.

lessons/<id>_brief.json, written by the agent from the user's answers (SKILL.md, step 0):

{
  "mode":      "cram" | "long",       cram: exam tomorrow, near transfer; long: own it (SKILL.md)
  "quality":   "720p" | "1080p",
  "baseline":  "what the learner already knows; where the lesson starts (free text)",
  "pace":      "ultra-beginner" | "beginner" | "medium" | "fast",
  "narration": true | false,          true: spoken + captions on screen; false: text bubbles only
  "captions":  true | false,          only with narration (default true)
  "voice":     "af_heart",            optional Kokoro voice
  "goal":      "exam on 12 Dec, must solve Q1-Q6"   optional
  "videos":    "one" | "each",        one video for the lesson, or one per question (default "one")
  "only":      ["Q2", "Q4"]           optional: render just these questions (default: all)
}

A section belongs to question n when its scene name starts S<nn>_Q<n> (S03_Q2_Mean, S04_Q2_Corr);
a section without a Q tag is a video part of its own. The kit reads pace, narration, captions and
voice; the build reads quality, videos and only.
"""
import json
import os
import re

PACES = {
    #                read-time factor, voice speed, gap after a line (s), time-budget factor,
    #                silent hold after a hard result (s)
    "ultra-beginner": dict(read=1.3, speed=0.90, gap=0.55, budget=1.8, hold=2.5),
    "beginner":       dict(read=1.1, speed=0.95, gap=0.40, budget=1.35, hold=2.0),
    "medium":         dict(read=1.0, speed=1.00, gap=0.25, budget=1.0, hold=1.5),
    "fast":           dict(read=0.8, speed=1.10, gap=0.15, budget=0.7, hold=1.0),
}
QUALITY = {"480p": "-ql", "720p": "-qm", "1080p": "-qh"}
MODES = ("cram", "long")
DEFAULT = {"mode": "cram", "quality": "720p", "baseline": "", "pace": "beginner", "narration": True,
           "captions": True, "voice": None, "goal": "", "videos": "one", "only": []}
_QTAG = re.compile(r"^S\d{2}_(Q\d+)")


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
    mode = str(brief["mode"] or "cram").strip().lower().replace("-", " ").replace("_", " ")
    brief["mode"] = {"long road": "long", "longroad": "long"}.get(mode, mode)
    if brief["mode"] not in MODES:
        raise ValueError(f"brief: mode must be 'cram' or 'long' (long road), got {brief['mode']!r}")
    if brief["videos"] not in ("one", "each"):
        raise ValueError(f"brief: videos must be 'one' or 'each', got {brief['videos']!r}")
    only = brief["only"] or []
    if isinstance(only, (str, int)):
        only = [only]
    # "Q2", "q2" and 2 name question 2; "S03" names an untagged section (a long-road part).
    brief["only"] = [o if re.fullmatch(r"S\d{2}", o) else (o if o.startswith("Q") else f"Q{o}")
                     for o in (str(x).strip().upper() for x in only)]
    brief["narration"] = bool(brief["narration"])
    brief["captions"] = bool(brief["captions"]) and brief["narration"]
    brief["profile"] = PACES[brief["pace"]]
    brief["found"] = os.path.exists(p)
    return brief


def question_of(scene):
    """'S03_Q2_Mean' -> 'Q2'; a scene without a Q tag is its own part ('S03')."""
    m = _QTAG.match(scene)
    return m.group(1) if m else scene[:3]


def selected(brief, scenes):
    """The scenes to render: all of them, or those of the questions in brief['only']."""
    if not brief["only"]:
        return list(scenes)
    groups = {question_of(s) for s in scenes}
    missing = [o for o in brief["only"] if o not in groups]
    if missing:
        raise SystemExit(f"edpipe: brief 'only' names {missing}, but the lesson has {sorted(groups)} "
                         "(sections are named S01_Q1_...; an untagged section is S03)")
    return [s for s in scenes if question_of(s) in brief["only"]]


def videos(brief, name, scenes):
    """[(output name, [scenes])]: one video, or one per question in viewing order."""
    if brief["videos"] == "one":
        return [(name, list(scenes))]
    groups = {}
    for s in scenes:
        groups.setdefault(question_of(s), []).append(s)
    return [(f"{name}_{q}", ss) for q, ss in groups.items()]


if __name__ == "__main__":
    # build_video.sh:  edpipe_brief.py <lesson.py>                -> the quality flag
    #                  edpipe_brief.py <lesson.py> --select S..    -> the scenes to render, one line
    #                  edpipe_brief.py <lesson.py> --videos S..    -> one line per video: name scenes...
    import sys
    b = load(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "--select":
        print(" ".join(selected(b, sys.argv[3:])))
    elif len(sys.argv) > 2 and sys.argv[2] == "--videos":
        name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
        for out, ss in videos(b, name, sys.argv[3:]):
            print(out, *ss)
    else:
        print(QUALITY[b["quality"]])
