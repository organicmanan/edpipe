"""Fingerprint each section of a lesson, so the build re-renders only what changed.

Usage: python section_hashes.py lessons/<lesson>.py <quality-flag>
Prints one line per section: "<SectionName> <hash>".
       python section_hashes.py lessons/<lesson>.py --deps
Prints the .py files beside the lesson that it imports (what a render snapshot must copy).

A section's fingerprint covers: its own source, everything in the file outside the sections
(imports, helpers, constants), the .py files beside the lesson that it imports (the solution
script, a shared header), the kit, the brief, the quality, and the define()/known()/remember() lines
of every earlier section (the symbol gate and recap() in a later section depend on them). Change any
of these and the section renders again.
"""
import ast
import hashlib
import json
import os
import re
import sys

def local_deps(path):
    """The .py files beside the lesson that it imports, directly or through each other (a shared
    header, the solution script). Other files in the folder (other lessons, scratch copies) are not
    part of this lesson and must not make it render again."""
    folder, seen, todo = os.path.dirname(os.path.abspath(path)), [], [os.path.abspath(path)]
    while todo:
        with open(todo.pop(), encoding="utf-8") as f:
            tree = ast.parse(f.read())
        names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
        names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.level == 0 and n.module]
        for name in names:
            p = os.path.join(folder, name.split(".")[0] + ".py")
            if os.path.exists(p) and p not in seen and p != os.path.abspath(path):
                seen.append(p)
                todo.append(p)
    return sorted(seen)


if len(sys.argv) > 2 and sys.argv[2] == "--deps":
    print("\n".join(local_deps(sys.argv[1])))
    sys.exit(0)

path, quality = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
folder = os.path.dirname(os.path.abspath(path))
with open(path, encoding="utf-8") as f:
    source = f.read()
lines = source.splitlines()
sections = sorted((n for n in ast.parse(source).body
                   if isinstance(n, ast.ClassDef) and re.match(r"S\d\d_", n.name)), key=lambda n: n.name)
inside = set()
for n in sections:
    inside.update(range(n.lineno - 1, n.end_lineno))

base = hashlib.sha256(quality.encode())
base.update("\n".join(l for i, l in enumerate(lines) if i not in inside).encode())
for p in local_deps(path) + [os.path.join(here, "edpipe_kit.py"), os.path.join(here, "edpipe_tex.py"),
                   os.path.join(here, "edpipe_fast.py"), os.path.join(here, "edpipe_voice.py"),
                   os.path.join(here, "edpipe_brief.py")]:
    with open(p, "rb") as f:
        base.update(f.read())
# The brief's pace, narration, captions and voice change every section. Its other fields (mode,
# goal, which videos, which questions) change no frame, so they must not force a re-render.
brief = os.path.splitext(os.path.abspath(path))[0] + "_brief.json"
if os.path.exists(brief):
    import json
    with open(brief, encoding="utf-8") as f:
        b = json.load(f)
    base.update(json.dumps({k: b.get(k) for k in ("pace", "narration", "captions", "voice")},
                           sort_keys=True).encode())

earlier = ""
for n in sections:
    body = "\n".join(lines[n.lineno - 1:n.end_lineno])
    h = base.copy()
    h.update(earlier.encode())
    h.update(body.encode())
    print(n.name, h.hexdigest()[:16])
    earlier += "\n".join(l.strip() for l in body.splitlines() if "define(" in l or "known(" in l or "remember(" in l) + "\n"

