"""Score a blind-benchmark answer file against a sheet's exact key. Stdlib only.

  python bench/score.py bench/tut15 answers.txt     score one answer file
  python bench/score.py bench/tut15 --template      print a blank answer file to fill in
  python bench/score.py bench/tut15 --selftest      key -> 100%, decimals -> 100%, one wrong -> flagged
  ... answers.txt --only=q1,q3,q5                   score only those questions (a crossover half)
  ... answers.txt --no-key                          do not print the right answers

Answer file: one `id = answer` per line (or a JSON object {id: answer}). `#` starts a comment.
  number   1/3   0.3333   3     fractions are compared exactly; decimals need 3+ places unless exact
  vector   2/5, 9/20, 3/20      in the state order the question names; brackets optional
  yes/no   yes | no             set of states:  1, 2   (or `none`)
Optional lines copied into the results row:  arm = video | text | control    minutes = 42    who = ...
"""
import importlib.util
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
META = ("arm", "minutes", "who", "release")
YES, NO = {"yes", "y", "true", "t"}, {"no", "n", "false", "f"}


def load_key(sheet_dir):
    path = Path(sheet_dir) / "variants_solution.py"
    if not path.is_file():
        sys.exit(f"no key: {path}")
    spec = importlib.util.spec_from_file_location("bench_key_" + Path(sheet_dir).name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)          # runs every assert in the key
    return mod.KEY


def read_answers(text):
    text = text.lstrip("﻿")
    if text.lstrip().startswith("{"):
        return {str(k).strip().lower(): ", ".join(map(str, v)) if isinstance(v, list) else str(v)
                for k, v in json.loads(text).items()}
    out = {}
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        m = re.match(r"^([\w.]+)\s*[=:]\s*(.*)$", line)
        if m:
            out[m.group(1).lower()] = m.group(2).strip()
    return out


def number_ok(raw, want):
    """Exact for fractions/integers. Decimals: right to the last digit typed, and 3+ places unless exact."""
    s = raw.strip().replace(" ", "")
    if not s:
        return False
    try:
        if "/" in s:
            return Fraction(s) == want
        d = Decimal(s)
        got = Fraction(d)
    except (ValueError, ZeroDivisionError, InvalidOperation, OverflowError):
        return False
    if got == want:
        return True
    places = -d.as_tuple().exponent
    return places >= 3 and abs(got - want) <= Fraction(1, 2 * 10 ** places)


def split_list(raw):
    s = raw.strip().strip("[](){}").strip()
    return [p.strip() for p in re.split(r"[,;]|\s+(?![/\d]*\s*/)", s) if p.strip()] if s else []


def is_right(entry, raw):
    typ, want = entry["type"], entry["value"]
    if typ in ("frac", "int"):
        return number_ok(raw, Fraction(want))
    if typ == "yn":
        w = raw.strip().lower().rstrip(".")
        return (w in YES and want is True) or (w in NO and want is False)
    if typ == "vec":
        parts = [p.strip() for p in raw.strip().strip("[](){}").split(",")]
        if len(parts) != len(want):                      # also allow space-separated entries
            parts = raw.strip().strip("[](){}").split()
        return len(parts) == len(want) and all(number_ok(p, w) for p, w in zip(parts, want))
    if typ == "set":
        if raw.strip().lower() in ("none", "{}", "-"):
            return want == set()
        return {p.lower() for p in split_list(raw)} == {str(x).lower() for x in want}
    raise ValueError(f"unknown answer type {typ}")


def show(entry):
    v, t = entry["value"], entry["type"]
    if t == "vec":
        return ", ".join(str(x) for x in v)
    if t == "yn":
        return "yes" if v else "no"
    if t == "set":
        return ", ".join(sorted(v)) or "none"
    return str(v)


def score(key, answers, reveal=True, out=print):
    meta = {k: answers[k] for k in META if k in answers}
    unknown = sorted(k for k in answers if k not in key and k not in META)
    wrong, by_skill, by_transfer = [], {}, {}
    for aid, entry in key.items():
        raw = answers.get(aid)
        ok = raw is not None and raw != "" and is_right(entry, raw)
        for table, name in ((by_skill, entry["skill"]), (by_transfer, entry["transfer"])):
            got, total = table.get(name, (0, 0))
            table[name] = (got + ok, total + 1)
        if not ok:
            wrong.append((aid, raw, entry))
    right, total = len(key) - len(wrong), len(key)
    pct = 100.0 * right / total
    out(f"SCORE {right}/{total} = {pct:.1f}%")
    out("\nby skill")
    for name, (g, t) in by_skill.items():
        out(f"  {name:<42}{g:>2}/{t:<2} {100 * g // t:>3}%")
    out("\nby transfer")
    for name, (g, t) in by_transfer.items():
        out(f"  {name:<42}{g:>2}/{t:<2} {100 * g // t:>3}%")
    if wrong:
        out("\nwrong or missing")
        for aid, raw, entry in wrong:
            given = "(missing)" if raw in (None, "") else raw
            out(f"  {aid:<18}given: {given}" + (f"   key: {show(entry)}" if reveal else ""))
    if unknown:
        out("\nunknown ids (ignored): " + ", ".join(unknown))
    out(f"\nresults row: | {meta.get('release', '?')} | {meta.get('arm', '?')} | {meta.get('who', '?')} | "
        f"{meta.get('minutes', '?')} | {right}/{total} ({pct:.0f}%) | "
        f"near {by_transfer.get('near', (0, 0))[0]}/{by_transfer.get('near', (0, 0))[1]}, "
        f"far {by_transfer.get('far', (0, 0))[0]}/{by_transfer.get('far', (0, 0))[1]} |")
    return right, total, [w[0] for w in wrong]


def only(key, spec):
    """Keep the questions named in --only=q1,q3,q5 (for a crossover half)."""
    keep = {q.strip().lower() for q in spec.split(",")}
    return {aid: e for aid, e in key.items() if aid.split(".")[0][:-1] in keep or aid.split(".")[0] in keep}


def as_decimal(entry):
    """Render a key entry as 4-place decimals, to test the tolerance path."""
    def dec(x):
        return f"{float(Fraction(x)):.4f}"
    if entry["type"] in ("frac", "int"):
        return dec(entry["value"])
    if entry["type"] == "vec":
        return ", ".join(dec(x) for x in entry["value"])
    return show(entry)


def selftest(key):
    quiet = lambda *_: None
    exact = {aid: show(e) for aid, e in key.items()}
    r, t, _ = score(key, exact, out=quiet)
    assert r == t, "key fed back must score 100%"
    r, t, bad = score(key, {aid: as_decimal(e) for aid, e in key.items()}, out=quiet)
    assert r == t, f"4-place decimals must score 100%, failed: {bad}"
    victim = next(aid for aid, e in key.items() if e["type"] == "frac")
    one_wrong = dict(exact)
    one_wrong[victim] = str(Fraction(key[victim]["value"]) + Fraction(1, 50))
    r, t, bad = score(key, one_wrong, out=quiet)
    assert (r, bad) == (t - 1, [victim]), "one wrong answer must be flagged, and only that one"
    missing = dict(exact)
    del missing[victim]
    assert score(key, missing, out=quiet)[2] == [victim], "a missing answer counts as wrong"
    assert not number_ok("0.05", Fraction(3, 64)) and number_ok("0.047", Fraction(3, 64))
    assert number_ok("0.5", Fraction(1, 2)) and not number_ok("0.33", Fraction(1, 3)) and number_ok(".333", Fraction(1, 3))
    assert read_answers('﻿{"Q1N.A": "1/2"}') == {"q1n.a": "1/2"}
    js = read_answers('{"q5n.pi": ["1/4", 0.75], "q4f.transient": [1, 2]}')
    assert all(is_right(key[a], js[a]) for a in js if a in key) and not number_ok("inf", Fraction(1))
    half = only(key, "q1,q3")
    assert half and all(a[:2] in ("q1", "q3") for a in half)
    assert score(half, exact, out=quiet)[:2] == (len(half), len(half))
    print(f"selftest OK: key {t}/{t}, decimals {t}/{t}, one wrong -> {t - 1}/{t} with {victim} flagged, "
          f"missing -> flagged")


def main(argv):
    if len(argv) < 2 or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    key = load_key(argv[0])
    for a in argv:
        if a.startswith("--only="):
            key = only(key, a.split("=", 1)[1])
            if not key:
                sys.exit("--only matched no questions")
    if argv[1] == "--selftest":
        return selftest(key)
    if argv[1] == "--template":
        print("# fill in, then: python bench/score.py <sheet> this_file\narm = \nwho = \nminutes = \nrelease = ")
        for aid, e in key.items():
            print(f"{aid} =     # {e['type']}")
        return
    answers = read_answers(Path(argv[1]).read_text(encoding="utf-8-sig"))
    score(key, answers, reveal="--no-key" not in argv)


if __name__ == "__main__":
    main(sys.argv[1:])
