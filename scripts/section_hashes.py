"""Fingerprint each section of a lesson, so the build re-renders only what changed.

Usage: python section_hashes.py lessons/<lesson>.py <quality-flag>
Prints one line per section: "<SectionName> <hash>".

A section's fingerprint covers: its own source, everything in the file outside the sections
(imports, helpers, constants), the other .py files beside the lesson (the solution script), the
kit, the brief, the quality, and the define()/known()/remember() lines of every earlier section (the symbol
gate and recap() in a later section depend on them). Change any of these and the section renders again.
"""
import ast
import glob
import hashlib
import json
import os
import re
import sys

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
others = [p for p in sorted(glob.glob(os.path.join(folder, "*.py"))) if os.path.abspath(p) != os.path.abspath(path)]
for p in others + [os.path.join(here, "edpipe_kit.py"), os.path.join(here, "edpipe_tex.py"),
                   os.path.join(here, "edpipe_fast.py"), os.path.join(here, "edpipe_voice.py"),
                   os.path.join(here, "edpipe_brief.py")]:
    with open(p, "rb") as f:
        base.update(f.read())
# The brief (pace, narration, captions, voice) changes every section.
brief = os.path.splitext(os.path.abspath(path))[0] + "_brief.json"
if os.path.exists(brief):
    with open(brief, "rb") as f:
        base.update(f.read())

earlier = ""
for n in sections:
    body = "\n".join(lines[n.lineno - 1:n.end_lineno])
    h = base.copy()
    h.update(earlier.encode())
    h.update(body.encode())
    print(n.name, h.hexdigest()[:16])
    earlier += "\n".join(l.strip() for l in body.splitlines() if "define(" in l or "known(" in l or "remember(" in l) + "\n"

