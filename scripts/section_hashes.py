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

A section's fingerprint covers: its own code; the helpers, constants and base classes it uses,
directly or through each other; every import and every top-level statement that binds no name
(`config.x = ...`, a call); the .py files beside the lesson that it imports (the solution script,
a shared header); the kit, the solution's trace, the brief's narration switch and the quality.
Code is compared as parsed Python, so comments, blank lines and formatting never re-render.
Editing a helper re-renders only the sections that use it.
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


def _code(node):
    """The code of a statement without comments, blank lines or formatting."""
    return ast.dump(node, include_attributes=False)


def _defines(stmt):
    """Module-level names a statement binds; None for a statement that binds no name (a call, an
    `if` block, `config.x = ...`), which may act on everything and so belongs to every section."""
    if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return {stmt.name}
    if isinstance(stmt, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
        targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
        names = {n.id for t in targets for n in ast.walk(t) if isinstance(n, ast.Name)}
        if all(isinstance(t, (ast.Name, ast.Tuple, ast.List)) for t in targets) and names:
            return names
    return None


def _used(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def _file_code(p):
    with open(p, "rb") as f:
        raw = f.read()
    try:
        return "\n".join(_code(s) for s in ast.parse(raw).body).encode()
    except (SyntaxError, ValueError):
        return raw


def hashes(path, quality):
    with open(path, encoding="utf-8") as f:
        source = f.read()
    tree = ast.parse(source)
    secs = sections(path, source)
    names = {s["name"] for s in secs}
    # Each top-level statement outside the sections: imports and statements that bind no name go
    # into every section; a helper, constant or base class only into the sections that use it,
    # directly or through other helpers. Comments and formatting never count.
    shared, by_name = [], {}
    for stmt in tree.body:
        if isinstance(stmt, ast.ClassDef) and stmt.name in names:
            continue
        if isinstance(stmt, (ast.Import, ast.ImportFrom)):
            shared.append(stmt)
            continue
        bound = _defines(stmt)
        if bound is None:
            shared.append(stmt)
        else:
            for name in bound:
                by_name.setdefault(name, []).append(stmt)
    base = hashlib.sha256(quality.encode())
    base.update("\n".join(_code(s) for s in shared).encode())
    kit = [os.path.join(here, f) for f in ("edpipe_kit.py", "edpipe_fast.py", "edpipe_voice.py",
                                           "edpipe_brief.py", "edpipe_trace.py", "edpipe_tex.py")]
    for p in local_deps(path):
        base.update(_file_code(p))
    for p in kit:
        if os.path.exists(p):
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
        h.update(_code(n).encode())
        # The module-level code it reaches: names it uses, then the names those use, and so on.
        seen, todo, deps = set(), list(_used(n)), []
        while todo:
            name = todo.pop()
            if name in seen:
                continue
            seen.add(name)
            for stmt in by_name.get(name, []):
                if stmt not in deps:
                    deps.append(stmt)
                    todo.extend(_used(stmt))
        for stmt in sorted(deps, key=lambda x: x.lineno):
            h.update(_code(stmt).encode())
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
