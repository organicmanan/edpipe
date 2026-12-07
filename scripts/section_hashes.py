"""Fingerprint each section of a lesson, so the build re-renders only what changed.

Usage: python section_hashes.py lessons/<lesson>.py <quality-flag>
Prints one line per section: "<SectionName> <hash>".
       python section_hashes.py lessons/<lesson>.py --deps
Prints the .py files beside the lesson that it imports (what a render snapshot must copy).

A section's fingerprint covers: its own source, everything in the file outside the sections
(imports, helpers, constants), the .py files beside the lesson that it imports (the solution
script, a shared header), the kit, the solution's trace, the brief's narration switch and the
quality. Change any of these and the section renders again.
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
                   os.path.join(here, "edpipe_brief.py"), os.path.join(here, "edpipe_trace.py")]:
    with open(p, "rb") as f:
        base.update(f.read())
# The solution's trace (lessons/<id>_trace.json) drives what is drawn: a change re-renders.
# build_video.sh runs the solution first when the trace is older than it, or missing.
trace = os.path.splitext(os.path.abspath(path))[0] + "_trace.json"
if os.path.exists(trace):
    with open(trace, "rb") as f:
        base.update(f.read())
# Narration on or off changes every section (voice + captions, or the lines shown as text). The quality is
# already in the hash; any other key in the brief changes no frame.
sys.path.insert(0, here)
import edpipe_brief  # noqa: E402
base.update(json.dumps({"narration": edpipe_brief.load(path)["narration"],
                        "voice_env": os.environ.get("EDPIPE_VOICE", "")}).encode())  # "off" = silent

for n in sections:
    h = base.copy()
    h.update("\n".join(lines[n.lineno - 1:n.end_lineno]).encode())
    print(n.name, h.hexdigest()[:16])

