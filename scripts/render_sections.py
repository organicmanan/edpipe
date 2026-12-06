"""Run the sections of one lesson in parallel, one Manim process per section, then merge their parts.

Usage (called by build_video.sh, from the lesson's folder):
  python render_sections.py render <lesson>.py <-ql|-qm|-qh|-qk> <state-file> <new-hashes-file> <todo...> -- <all sections...>
  python render_sections.py check  <lesson>.py -                -            -                 <todo...> -- <all sections...>

render: each section in <todo> is drawn to media/videos/<lesson>/<res>/<Section>.mp4. The moment a
        section succeeds its hash goes into the state file, so a later failure loses nothing.
check:  the same sections run with no frames drawn (every gate still runs).

How many run at once: EDPIPE_JOBS, else the smaller of (logical cores - 2) and what free memory
allows. The limit is machine-wide: several builds running at the same time share the same slots
($EDPIPE_HOME/slots), so ten lessons building together do not start a hundred processes.

A section that calls recap() reads the other sections' notes, so it runs after all the others.
Exit code: 0 all sections ran, 1 at least one section failed (its log tail is printed).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
HOME = os.environ.get("EDPIPE_HOME") or os.path.join(os.path.expanduser("~"), ".edpipe")
WORKER_GB = 0.45        # one section process peaks near 0.36 GB at 720p (measured), plus headroom


def free_memory_gb():
    try:
        if os.name == "nt":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                    (n, ctypes.c_ulonglong) for n in ("total", "avail", "tp", "ap", "tv", "av", "ext")]
            s = Status()
            s.length = ctypes.sizeof(Status)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
            return s.avail / 2 ** 30
        if sys.platform == "darwin":
            # macOS has no /proc: free + inactive + purgeable pages from vm_stat are what can be had.
            out = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
            page = int(out.split("page size of ")[1].split()[0]) if "page size of " in out else 4096
            pages = {k.strip(): int(v.strip().rstrip(".")) for k, v in
                     (line.split(":", 1) for line in out.splitlines()[1:] if ":" in line)
                     if v.strip().rstrip(".").isdigit()}
            n = sum(pages.get(k, 0) for k in ("Pages free", "Pages inactive", "Pages purgeable", "Pages speculative"))
            return n * page / 2 ** 30
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable"):
                    return int(line.split()[1]) / 2 ** 20
    except Exception:
        pass
    return 8.0


def trim_parsed_svgs(folder, cap_gb=1.0, keep_gb=0.7):
    """edpipe_fast keeps parsed text and formulas on disk. Past cap_gb, the least recently used go
    until keep_gb is left (one lesson is about 40 MB)."""
    try:
        files = [e for e in os.scandir(folder) if e.name.endswith(".pkl")]
    except OSError:
        return
    stats = [(e.stat().st_mtime, e.stat().st_size, e.path) for e in files]
    total = sum(s for _, s, _ in stats)
    if total <= cap_gb * 1e9:
        return
    for _, size, path in sorted(stats):
        if total <= keep_gb * 1e9:
            break
        try:
            os.remove(path)
            total -= size
        except OSError:
            pass


def job_count():
    if os.environ.get("EDPIPE_JOBS"):
        return max(1, int(os.environ["EDPIPE_JOBS"]))
    cores = os.cpu_count() or 4
    return max(1, min(cores - 2, int(free_memory_gb() * 0.8 / WORKER_GB)))


class Slots:
    """Machine-wide limit on running section processes: one lock file per slot."""

    def __init__(self, n):
        self.dir = os.path.join(HOME, "slots")
        os.makedirs(self.dir, exist_ok=True)
        self.n = n

    def acquire(self):
        while True:
            for i in range(self.n):
                f = open(os.path.join(self.dir, f"{i}.lock"), "a+b")
                try:
                    if os.name == "nt":
                        import msvcrt
                        f.seek(0)
                        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    return f
                except OSError:
                    f.close()
            time.sleep(0.1)

    @staticmethod
    def release(f):
        try:
            if os.name == "nt":
                import msvcrt
                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
        except OSError:
            pass
        f.close()


def section_sources(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    parts = re.split(r"(?m)^class (S\d\d_[A-Za-z0-9_]*)", text)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def drop_old_parts(lesson, sections):
    """Parts of sections that no longer exist go before anything runs: recap() reads the folder."""
    folder = os.path.join("media", "parts", lesson)
    if os.path.isdir(folder):
        for name in os.listdir(folder):
            if name.endswith(".json") and name[:-5] not in sections:
                os.remove(os.path.join(folder, name))


def merge(lesson, sections):
    """Parts -> <lesson>_notes.json and <lesson>_layout.txt, in viewing order."""
    folder = os.path.join("media", "parts", lesson)
    notes, gates, known, voice = {}, [], set(), {}
    for s in sorted(sections):
        path = os.path.join(folder, s + ".json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            part = json.load(f)
        if part["notes"]:
            notes[s] = part["notes"]
        for g in part["gates"]:
            # A symbol is only a fault if no earlier section explained it.
            if g.get("symbol") is None or g["symbol"] not in known:
                gates.append(g["msg"])
        known |= set(part["explains"])
        if part.get("voice"):
            voice[s] = part["voice"]
    if notes:
        with open(f"{lesson}_notes.json", "w", encoding="utf-8") as f:
            json.dump(notes, f, indent=1, ensure_ascii=False)
    elif os.path.exists(f"{lesson}_notes.json"):
        os.remove(f"{lesson}_notes.json")
    # Per-section beats (start, duration) and spoken lines: the review loop's beats + transcript.
    with open(f"{lesson}_voice.json", "w", encoding="utf-8") as f:
        json.dump(voice, f, indent=1, ensure_ascii=False)
    with open(f"{lesson}_layout.txt", "w", encoding="utf-8") as f:
        f.write("".join(g + "\n" for g in gates))


def main():
    mode, file, quality, state, hashes = sys.argv[1:6]
    rest = sys.argv[6:]
    cut = rest.index("--")
    todo, sections = rest[:cut], rest[cut + 1:]
    lesson = os.path.splitext(os.path.basename(file))[0]
    sources = section_sources(file)
    if mode == "merge":
        # After a render every section has just written its part (with the real voice timings), so
        # only the merge is needed; a section with no part yet is checked.
        todo = [s for s in sections if not os.path.exists(os.path.join("media", "parts", lesson, s + ".json"))]
        if not todo:
            drop_old_parts(lesson, sections)
            merge(lesson, sections)
            sys.exit(0)
        mode = "check"
    new_hash = {}
    if mode == "render":
        with open(hashes, encoding="utf-8") as f:
            new_hash = dict(line.split() for line in f if line.strip())

    env = dict(os.environ)
    env.pop("PYTHONDONTWRITEBYTECODE", None)        # reuse compiled bytecode: ~1.5 s per process
    env.setdefault("PYTHONPYCACHEPREFIX", os.path.join(HOME, "pycache"))
    env["EDPIPE_HOME"] = HOME
    logs = tempfile.mkdtemp(prefix="edpipe_")
    # Work folders left behind by processes that were killed (a normal exit removes its own).
    work = os.path.join(os.environ.get("EDPIPE_CACHE") or os.path.join(HOME, "cache"), "work")
    if os.path.isdir(work):
        for name in os.listdir(work):
            path = os.path.join(work, name)
            if time.time() - os.path.getmtime(path) > 6 * 3600:
                shutil.rmtree(path, ignore_errors=True)
    trim_parsed_svgs(os.path.join(os.environ.get("EDPIPE_CACHE") or os.path.join(HOME, "cache"), "svgmob"))
    slots, lock, failed, took =Slots(job_count()), threading.Lock(), [], {}

    def run(section):
        if mode == "render":
            cmd = [sys.executable, "-m", "manim", quality, "--disable_caching", file, section]
        else:
            cmd = [sys.executable, "-m", "manim", "--dry_run", "--disable_caching", "-n", "100000", file, section]
        log = os.path.join(logs, section + ".log")
        slot = slots.acquire()
        t0 = time.time()
        try:
            with open(log, "wb") as out:
                code = subprocess.call(cmd, stdout=out, stderr=subprocess.STDOUT, env=env)
        finally:
            slots.release(slot)
        with lock:
            took[section] = time.time() - t0
            if code != 0:
                failed.append((section, log))
            elif mode == "render":
                kept = []
                if os.path.exists(state):
                    with open(state, encoding="utf-8") as f:
                        kept = [l for l in f if l.strip() and l.split()[0] != section]
                with open(state, "w", encoding="utf-8") as f:
                    f.writelines(kept + [f"{section} {new_hash[section]}\n"])

    def run_all(batch):
        # Longest first, so the slowest section is not the last one to start.
        batch = sorted(batch, key=lambda s: -len(sources.get(s, "")))
        threads = [threading.Thread(target=run, args=(s,)) for s in batch]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

    drop_old_parts(lesson, sections)
    late = [s for s in todo if re.search(r"\.recap\(", sources.get(s, ""))]
    run_all([s for s in todo if s not in late])
    if late and (mode == "check" or not failed):   # a check reports every section in one run
        run_all(late)
    if took:
        print(f"{mode} time per section: " + ", ".join(f"{s} {took[s]:.0f}s" for s in sections if s in took),
              flush=True)

    merge(lesson, sections)
    for section, log in sorted(failed):
        print(f"--- {section} FAILED ---")
        with open(log, encoding="utf-8", errors="replace") as f:
            lines = [l.rstrip() for l in f if not re.search(r"SyntaxWarning|re\.match|elif re", l)]
        # Rich draws the traceback in a box: keep the lesson's own lines and the error itself.
        where = re.findall(re.escape(os.path.basename(file)) + r":(\d+) in (\w+)", "\n".join(lines))
        noise = ("│", "|", "╭", "╰", "+-", "─", "Manim Community", "[", "option.", "onwards")
        rest = [l for l in lines if l.strip() and not l.lstrip().startswith(noise)]
        if where:
            print(f"{os.path.basename(file)} line {where[-1][0]} (in {where[-1][1]})")
        print("\n".join(rest[-4:]))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
