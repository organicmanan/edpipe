"""Fill a lesson skeleton's beats with their animations, by beat number, without retyping it.

The skeleton (references/storyboard.md) is one `with self.voice("..."): pass` per spoken line.
`build_video.sh --script` numbers every empty beat on its `pass` line:

    # SHOW: label "75 ohm" under the wires <- "75-ohm line"
    with self.voice("The line is 75 ohms."):
        pass  # @12

The agent then writes only the new code, in a fill file, under one marker per beat:

    #@ 12
    z0 = MathTex(r"75\\,\\Omega", font_size=26).next_to(wires, DOWN)
    self.play(FadeIn(z0))
    #@ 12 after
    self.hold()
    #@ top
    def wire(a, b): ...

`#@ N` replaces the `pass` of beat N (the block plays while the line is spoken); `#@ N after` goes
after beat N's `with` block; `#@ top` goes before the first section class (helpers for this video).
Write the code at column 0: it is indented to fit. The beat keeps its number (`# @12`), so a later
fill or a gate line can still find it. Nothing is written unless every block fits and the file
still parses. A filled beat is changed in the lesson itself (the Edit tool), not filled again.

Usage:  edpipe_fill.py --ids lessons/<id>.py           number the empty beats (run by --script)
        edpipe_fill.py lessons/<id>.py <fill file>     put the blocks in place
"""
from __future__ import annotations

import ast
import re
import sys
import textwrap

MARK = re.compile(r"^#@ ?(\d+|top)( after)?\s*$")
# Anything that looks like a marker but is not one exactly: refused, never spliced as code.
NEAR_MARK = re.compile(r"^\s*#\s*@\s*(\d+|top)\b", re.I)
# The beat number may sit anywhere in the comment after `pass`.
PASS_ID = re.compile(r"^(\s*)pass\s*(#.*)?$")
ID_IN = re.compile(r"@(\d+)\b")
COMMENT_ID = re.compile(r"^\s*#\s*@(\d+)\b")


def _read(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        raw = fh.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n").split("\n"), nl


def _write(path, lines, nl):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(nl.join(lines))


def _is_voice(node):
    if not isinstance(node, ast.With) or not node.items:
        return False
    c = node.items[0].context_expr
    return (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
            and c.func.attr == "voice")


def beats(lines):
    """Every `with self.voice(...)` block, in file order: dict(id, empty, inline, line, end,
    indent, body_line, body_indent, section). Lines are 1-based like ast."""
    tree = ast.parse("\n".join(lines))
    out = []
    for cls in tree.body:
        sec = cls.name[:3] if isinstance(cls, ast.ClassDef) else None
        for node in ast.walk(cls):
            if not _is_voice(node):
                continue
            first = node.body[0]
            empty = len(node.body) == 1 and isinstance(first, ast.Pass)
            bid, inline = None, False
            if empty:
                m = PASS_ID.match(lines[first.lineno - 1])
                if m:
                    found = ID_IN.search(m.group(2) or "")
                    bid = int(found.group(1)) if found else None
                else:
                    inline = True       # `with self.voice(...): pass` on one line
            else:
                # A filled beat keeps its number as a comment line above its code.
                for i in range(node.lineno, first.lineno - 1):
                    m = COMMENT_ID.match(lines[i])
                    if m:
                        bid = int(m.group(1))
                        break
            out.append(dict(id=bid, empty=empty, inline=inline, line=node.lineno, end=node.end_lineno,
                            indent=node.col_offset, body_line=first.lineno,
                            body_indent=first.col_offset, section=sec))
    out.sort(key=lambda b: b["line"])
    return out


def _ranges(nums):
    nums = sorted(nums)
    parts, start, prev = [], None, None
    for n in nums + [None]:
        if start is not None and n is not None and n == prev + 1:
            prev = n
            continue
        if start is not None:
            parts.append(f"@{start}" if start == prev else f"@{start}-@{prev}")
        start = prev = n
    return ", ".join(parts)


def _by_section(bs):
    secs = {}
    for b in bs:
        secs.setdefault(b["section"] or "?", []).append(b["id"])
    out = []
    for s, ids in secs.items():
        known = [i for i in ids if i is not None]
        txt = _ranges(known)
        if len(known) < len(ids):
            txt = (txt + " and " if txt else "") + f"{len(ids) - len(known)} unnumbered"
        out.append(f"{s} {txt}")
    return "; ".join(out)


def _problems(bs):
    """Lesson-side problems that make a fill unsafe: one-line beats and numbers used twice."""
    errs, seen = [], {}
    for b in bs:
        if b["inline"]:
            errs.append(f"lesson line {b['line']}: put `pass` on its own line under the `with`, "
                        f"so the beat can be numbered and filled")
        if b["id"] is not None:
            if b["id"] in seen:
                errs.append(f"beat @{b['id']} is numbered twice (lesson lines {seen[b['id']]} and "
                            f"{b['line']}): delete one '@{b['id']}' and run --script again")
            seen[b["id"]] = b["line"]
    return errs


def number(path):
    lines, nl = _read(path)
    bs = beats(lines)
    errs = _problems(bs)
    if errs:
        sys.exit("BEATS: not numbered.\n" + "\n".join("  " + e for e in errs))
    nxt = max((b["id"] for b in bs if b["id"] is not None), default=0) + 1
    added = 0
    for b in bs:
        if b["empty"] and b["id"] is None:
            i = b["body_line"] - 1
            lines[i] = lines[i].rstrip() + f"  # @{nxt}"
            b["id"] = nxt
            nxt += 1
            added += 1
    if added:
        _write(path, lines, nl)
    empty = [b for b in bs if b["empty"]]
    if empty:
        print(f"BEATS: {len(empty)} empty beats numbered ({_by_section(empty)}). Fill them with "
              f"--fill <file> (code under '#@ N').")


def parse_fill(text):
    blocks, cur, errs = [], None, []
    for k, ln in enumerate(text.lstrip("﻿").replace("\r\n", "\n").split("\n"), 1):
        m = MARK.match(ln)
        if m:
            cur = dict(key=m.group(1), after=bool(m.group(2)), code=[], at=k)
            blocks.append(cur)
        elif NEAR_MARK.match(ln):
            errs.append(f"fill line {k}: '{ln.strip()[:40]}' is not a marker. A marker is a line of "
                        f"its own at column 0: '#@ 12', '#@ 12 after' or '#@ top' (no 'before': put "
                        f"setup code in the beat itself)")
        elif cur is not None:
            cur["code"].append(ln)
        elif ln.strip() and not ln.lstrip().startswith("#"):
            errs.append(f"fill line {k}: code before the first '#@ N' marker: {ln.strip()[:50]}")
    for b in blocks:
        while b["code"] and not b["code"][-1].strip():
            b["code"].pop()
        while b["code"] and not b["code"][0].strip():
            b["code"].pop(0)
        b["code"] = textwrap.dedent("\n".join(b["code"])).split("\n")
    return blocks, errs


def _present(lines, at, code):
    """True if `code` (already indented) sits at lines[at:]: an after/top block run twice."""
    return lines[at:at + len(code)] == code


def _top_at(lines):
    at = next((i for i, ln in enumerate(lines) if re.match(r"class S\d\d_", ln)), len(lines))
    while at > 0 and lines[at - 1].lstrip().startswith(("#", "@")):
        at -= 1                          # keep a comment or decorator with its class
    return at


def fill(path, fill_path):
    lines, nl = _read(path)
    with open(fill_path, encoding="utf-8-sig") as fh:
        blocks, errs = parse_fill(fh.read())
    if not blocks and not errs:
        sys.exit("FILL: no '#@ N' blocks in " + fill_path)
    bs = beats(lines)
    errs += _problems(bs)
    by_id = {b["id"]: b for b in bs if b["id"] is not None}
    keys, done = set(), 0
    plain = [blk for blk in blocks if blk["key"] != "top" and not blk["after"]]
    for blk in blocks:
        tag = f"#@ {blk['key']}{' after' if blk['after'] else ''}"
        if (blk["key"], blk["after"]) in keys:
            errs.append(f"'{tag}' appears twice in the fill file")
        keys.add((blk["key"], blk["after"]))
        if not any(c.strip() for c in blk["code"]):
            errs.append(f"'{tag}' has no code")
        if blk["key"] == "top":
            if _present(lines, _top_at(lines), blk["code"]):
                errs.append("'#@ top' is already in the lesson (this fill ran before)")
            continue
        b = by_id.get(int(blk["key"]))
        if b is None:
            errs.append(f"no beat @{blk['key']} in the lesson (run --script to number new beats)")
        elif blk["after"]:
            pad = " " * b["indent"]
            if _present(lines, b["end"], [pad + c if c.strip() else "" for c in blk["code"]]):
                errs.append(f"'{tag}' is already in the lesson (this fill ran before)")
        elif not b["empty"]:
            done += 1
    if plain and done == len(plain):
        sys.exit(f"FILL: nothing written: all {done} beats in this file are already filled. Check "
                 f"with a plain --check and fix the lesson with the Edit tool.")
    if done:
        filled = [blk["key"] for blk in plain if by_id.get(int(blk["key"])) and not by_id[int(blk["key"])]["empty"]]
        errs.append(f"already filled (change them in the lesson with the Edit tool): "
                    f"{_ranges(sorted(int(k) for k in filled))}")
    if errs:
        sys.exit("FILL: nothing written.\n" + "\n".join("  " + e for e in errs))

    # Splice from the bottom up so earlier line numbers stay valid.
    edits = []  # (start, stop, new_lines, label): replace lines[start:stop]
    for blk in blocks:
        if blk["key"] == "top":
            edits.append((_top_at(lines), _top_at(lines), blk["code"] + ["", ""], "#@ top"))
            continue
        b = by_id[int(blk["key"])]
        if blk["after"]:
            pad = " " * b["indent"]
            new = [pad + c if c.strip() else "" for c in blk["code"]]
            edits.append((b["end"], b["end"], new, f"#@ {blk['key']} after"))
        else:
            pad = " " * b["body_indent"]
            new = [f"{pad}# @{blk['key']}"] + [pad + c if c.strip() else "" for c in blk["code"]]
            edits.append((b["body_line"] - 1, b["body_line"], new, f"#@ {blk['key']}"))
    # Same position: a beat's own block before its `after` block before the next beat's.
    edits.sort(key=lambda e: (e[0], e[1]), reverse=True)
    out = list(lines)
    for start, stop, new, _ in edits:
        out[start:stop] = new
    try:
        compile("\n".join(out), path, "exec")
    except SyntaxError as e:
        where, shift = "", 0
        for start, stop, new, label in sorted(edits, key=lambda e: (e[0], e[1])):
            s = start + shift
            if e.lineno and s < e.lineno <= s + len(new):
                where = f" (in the block '{label}', its line {e.lineno - s})"
                break
            shift += len(new) - (stop - start)
        sys.exit(f"FILL: nothing written: the lesson would not parse: {e.msg} at lesson line "
                 f"{e.lineno}{where}.")
    _write(path, out, nl)
    n = len(blocks)
    msg = f"FILL: {n} block{'s' if n != 1 else ''} put in place."
    left = [b for b in beats(out) if b["empty"]]
    if left:
        msg += f" Still empty (fine for a line that only continues the one before): {_by_section(left)}."
    print(msg)


def main(argv):
    if len(argv) == 2 and argv[0] == "--ids":
        number(argv[1])
    elif len(argv) == 2:
        fill(argv[0], argv[1])
    else:
        sys.exit(__doc__.split("Usage:")[1].strip())


if __name__ == "__main__":
    main(sys.argv[1:])
