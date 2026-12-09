"""The solution's trace: the arrays that drive the pictures, computed once by the solution script.

A picture driven by values (a ValueTracker plus always_redraw / add_updater) often needs more than
one number: the points of a curve, a swept parameter, the in-between states of an iteration. The
solution script computes them next to the numbers it asserts and saves them here.

In lessons/<id>_solution.py, after the asserts:

    if __name__ == "__main__":
        import edpipe_trace
        edpipe_trace.save(__file__, xs=xs, f=fx, pair_sum=sums)   # -> lessons/<id>_trace.json

In the lesson: from edpipe_kit import trace; T = trace(); T["xs"] ... Run the solution script again whenever it
changes; the build re-renders the sections when the trace changes.
"""
import json
import os


def _plain(x):
    """JSON-ready: numpy arrays and scalars, Fractions and sympy numbers become floats and lists."""
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    if hasattr(x, "tolist"):                      # numpy
        return _plain(x.tolist())
    if isinstance(x, bool) or x is None or isinstance(x, str):
        return x
    if isinstance(x, int):
        return x
    try:
        return float(x)
    except (TypeError, ValueError):
        raise TypeError(f"edpipe_trace: cannot store {type(x).__name__} {x!r}; give numbers, lists or dicts")


def path_for(file):
    """lessons/<id>_solution.py or lessons/<id>.py -> lessons/<id>_trace.json"""
    base = os.path.splitext(os.path.abspath(file))[0]
    if base.endswith("_solution"):
        base = base[: -len("_solution")]
    return base + "_trace.json"


def save(solution_file, **data):
    p = path_for(solution_file)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(_plain(data), f, indent=1)
    print(f"TRACE: {p} ({', '.join(data)})")
    return p


class Trace(dict):
    def __missing__(self, key):
        raise KeyError(f"the trace has no '{key}'. It has: {', '.join(self) or 'nothing'}. Add it to "
                       "edpipe_trace.save(...) in the solution script and run that script again.")


def load(lesson_file):
    p = path_for(lesson_file)
    if not os.path.exists(p):
        raise FileNotFoundError(f"no trace at {p}. Run the solution script (python lessons/<id>_solution.py); "
                                "its edpipe_trace.save(...) writes it.")
    with open(p, encoding="utf-8") as f:
        data = json.load(f)
    # Lists of numbers come back as numpy arrays (T["v"] * 2, np.interp, slicing all work).
    import numpy as np
    for k, v in data.items():
        if isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v):
            data[k] = np.asarray(v, dtype=float)
    return Trace(data)
