"""The sections of a lesson, and a fingerprint of each so the build re-renders only what changed.

Usage: python section_hashes.py lessons/<lesson>.py <quality-flag>
Prints one line per section: "<SectionName> <hash>".
       python section_hashes.py lessons/<lesson>.py --sections
Prints the section names, one per line, in video order.
       python section_hashes.py lessons/<lesson>.py --deps
Prints the .py files beside the lesson that it imports (what a render snapshot must copy).

A section is every Scene subclass defined in the lesson file (a class whose base is named
...Scene, or is such a class from the same file), in source order, except a class that another
class in the file subclasses (a shared base). Its chapter title is its CHAPTER = "..." or its name.

A section's fingerprint covers: its own source, everything in the file outside the sections
(imports, helpers, constants, shared base classes), the .py files beside the lesson that it imports
(the solution script, a shared header), the kit, the solution's trace, the brief's narration switch
and the quality. Change any of these and the section renders again.
"""
import ast
import hashlib
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))


def _base_name(b):
    if isinstance(b, ast.Name):
        return b.id
    if isinstance(b, ast.Attribute):
        return b.attr
    return ""


def sections(path, source=None):
    """[{"name", "chapter", "node"}] for the lesson's sections, in source order."""
    if source is None:
        with open(path, encoding="utf-8") as f:
            source = f.read()
    classes = [n for n in ast.parse(source).body if isinstance(n, ast.ClassDef)]
    scene = set()
    for n in classes:
        if any(_base_name(b).endswith("Scene") or _base_name(b) in scene for b in n.bases):
            scene.add(n.name)
    bases = {_base_name(b) for n in classes for b in n.bases}
    out = []
    for n in classes:
        if n.name not in scene or n.name in bases:
            continue
        chapter = n.name
        for s in n.body:
            if (isinstance(s, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "CHAPTER" for t in s.targets)
                    and isinstance(s.value, ast.Constant) and isinstance(s.value.value, str) and s.value.value.strip()):
                chapter = s.value.value
        out.append({"name": n.name, "chapter": chapter, "node": n})
    return out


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


def hashes(path, quality):
    with open(path, encoding="utf-8") as f:
        source = f.read()
    lines = source.splitlines()
    secs = sections(path, source)
    inside = set()
    for s in secs:
        n = s["node"]
        first = min([n.lineno] + [d.lineno for d in n.decorator_list])
        inside.update(range(first - 1, n.end_lineno))
    base = hashlib.sha256(quality.encode())
    base.update("\n".join(l for i, l in enumerate(lines) if i not in inside).encode())
    kit = [os.path.join(here, f) for f in ("edpipe_kit.py", "edpipe_fast.py", "edpipe_voice.py",
                                           "edpipe_brief.py", "edpipe_trace.py", "edpipe_tex.py")]
    for p in local_deps(path) + [k for k in kit if os.path.exists(k)]:
        with open(p, "rb") as f:
            base.update(f.read())
    # The solution's trace (lessons/<id>_trace.json) drives what is drawn: a change re-renders.
    trace = os.path.splitext(os.path.abspath(path))[0] + "_trace.json"
    if os.path.exists(trace):
        with open(trace, "rb") as f:
            base.update(f.read())
    # Narration on or off changes every Narrated section (voice and timing).
    sys.path.insert(0, here)
    import edpipe_brief
    base.update(json.dumps({"narration": edpipe_brief.load(path)["narration"],
                            "voice_env": os.environ.get("EDPIPE_VOICE", "")}).encode())
    out = []
    for s in secs:
        n = s["node"]
        h = base.copy()
        first = min([n.lineno] + [d.lineno for d in n.decorator_list])
        h.update("\n".join(lines[first - 1:n.end_lineno]).encode())
        out.append((s["name"], h.hexdigest()[:16]))
    return out


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--deps":
        print("\n".join(local_deps(sys.argv[1])))
    elif len(sys.argv) > 2 and sys.argv[2] == "--sections":
        print("\n".join(s["name"] for s in sections(sys.argv[1])))
    else:
        for name, h in hashes(sys.argv[1], sys.argv[2]):
            print(name, h)
