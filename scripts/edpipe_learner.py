"""The learner's memory: what he owns, and his reviews of each video. Kept in <skill>/learner/ and
synced through the edpipe GitHub repo, so every machine has it and an update never wipes it.

    python edpipe_learner.py owned                          list what he owns
    python edpipe_learner.py own "<idea>" --how "<proof>"   record an idea he showed he owns
    python edpipe_learner.py review <lesson> "<text>"       save a review of a video (or --file f.md)
    python edpipe_learner.py reviews                        list the open (unhandled) reviews
    python edpipe_learner.py done <review file> <version> "<what was changed>"
    python edpipe_learner.py sync                           commit, pull --rebase, push (also run by the above)

Every command that writes also syncs. With no network or no push rights the change stays local and
the next sync carries it. Set EDPIPE_LEARNER_SYNC=0 to never touch git.
"""
import datetime
import os
import re
import subprocess
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.environ.get("EDPIPE_LEARNER_DIR") or os.path.join(SKILL, "learner")
OWNED = os.path.join(DIR, "owned.md")
REVIEWS = os.path.join(DIR, "reviews")
OWNED_HEAD = ("# What I own\n\nOne row per idea, added only when it was shown (a check question answered, "
              "a lesson's end questions solved). edpipe reads this before every plan: what is here is "
              "assumed, by name, and never taught again.\n\n| Idea | Since | Shown by |\n|---|---|---|\n")


def today():
    return datetime.date.today().isoformat()


def slug(s):
    return re.sub(r"[^A-Za-z0-9_-]+", "-", s).strip("-")[:60] or "lesson"


def cell(s):
    return s.replace("|", "/").replace("\n", " ").strip()


def git(*args):
    # Never wait on a credential prompt: with no push rights the push fails and the change stays local.
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    try:
        return subprocess.run(["git", "-C", SKILL, *args], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", env=env, timeout=120)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 1, "", "git timed out")


def sync(message):
    if os.environ.get("EDPIPE_LEARNER_SYNC", "1") == "0":
        return
    if git("rev-parse", "--is-inside-work-tree").returncode != 0:
        print("learner: saved locally (the skill folder is not a git clone, so nothing synced)")
        return
    git("add", "--", DIR)
    if git("diff", "--cached", "--quiet", "--", DIR).returncode != 0:
        r = git("commit", "-q", "-m", message, "--", DIR)
        if r.returncode != 0:
            print("learner: saved locally; git commit failed:", (r.stderr or r.stdout).strip()[:200])
            return
    if git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}").returncode != 0:
        print("learner: committed locally; this clone has no upstream branch (detached or new), so nothing synced.")
        return
    # Only a clone whose unpushed commits are all learner commits is synced: in a development clone
    # other work must never be rebased or pushed along with them.
    ahead = git("log", "@{u}..HEAD", "--format=%s").stdout.split("\n")
    if any(s and not s.startswith("learner:") for s in ahead):
        print("learner: committed locally; not synced, because this clone has other unpushed commits.")
        return
    pull = git("pull", "-q", "--rebase", "--autostash")
    if pull.returncode != 0:
        git("rebase", "--abort")
        print("learner: saved and committed locally; pull failed, the next sync retries:",
              (pull.stderr or pull.stdout).strip()[:200])
        return
    push = git("push", "-q")
    if push.returncode != 0:
        print("learner: saved and committed locally; push failed:", push.stderr.strip()[:200])
    else:
        print("learner: synced")


def owned_rows():
    if not os.path.exists(OWNED):
        return []
    rows = []
    with open(OWNED, encoding="utf-8") as f:
        for line in f:
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            if line.startswith("|") and len(parts) == 3 and parts[0] not in ("Idea", "---"):
                rows.append(parts)
    return rows


def own(idea, how):
    os.makedirs(DIR, exist_ok=True)
    if any(r[0].lower() == idea.lower() for r in owned_rows()):
        print(f"learner: already owned: {idea}")
        return
    if not os.path.exists(OWNED):
        with open(OWNED, "w", encoding="utf-8") as f:
            f.write(OWNED_HEAD)
    with open(OWNED, "a", encoding="utf-8") as f:
        f.write(f"| {cell(idea)} | {today()} | {cell(how)} |\n")
    print(f"learner: owns {idea}")
    sync(f"learner: owns {idea[:50]}")


def review(lesson, text):
    os.makedirs(REVIEWS, exist_ok=True)
    base = os.path.join(REVIEWS, f"{today()}_{slug(lesson)}")
    path, n = base + ".md", 2
    while os.path.exists(path):
        path, n = f"{base}_{n}.md", n + 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# Review: {lesson}\n\nStatus: open\nDate: {today()}\n\n{text.strip()}\n")
    print(f"learner: review saved -> {os.path.relpath(path, SKILL)}")
    sync(f"learner: review of {lesson[:50]}")


def status(path):
    with open(path, encoding="utf-8") as f:
        m = re.search(r"^Status: (.*)$", f.read(), re.M)
    return m.group(1).strip() if m else "open"


def open_reviews():
    if not os.path.isdir(REVIEWS):
        return []
    return [os.path.join(REVIEWS, n) for n in sorted(os.listdir(REVIEWS))
            if n.endswith(".md") and n != "README.md" and status(os.path.join(REVIEWS, n)) == "open"]


def done(path, version, change):
    if not os.path.isabs(path) and not os.path.exists(path):
        path = os.path.join(REVIEWS, os.path.basename(path))
    with open(path, encoding="utf-8") as f:
        s = f.read()
    s = re.sub(r"^Status: .*$", f"Status: done in {version}", s, count=1, flags=re.M)
    s = s.rstrip() + f"\n\n## Handled in {version}\n{change.strip()}\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"learner: {os.path.basename(path)} done in {version}")
    sync(f"learner: review handled in {version}")


def main(argv):
    for stream in (sys.stdout, sys.stderr):     # Windows pipes default to cp1252: tau, sigma, ...
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd == "owned":
        rows = owned_rows()
        for idea, since, how in rows:
            print(f"{idea}  ({since}; {how})")
        if not rows:
            print("learner: owns nothing recorded yet")
    elif cmd == "own" and rest:
        how = rest[rest.index("--how") + 1] if "--how" in rest else "said so"
        own(rest[0], how)
    elif cmd == "review" and len(rest) >= 2:
        if rest[1] == "--file":
            with open(rest[2], encoding="utf-8") as f:
                text = f.read()
        else:
            text = " ".join(rest[1:])
        review(rest[0], text)
    elif cmd == "reviews":
        rs = open_reviews()
        for p in rs:
            print(os.path.relpath(p, SKILL))
        print(f"learner: {len(rs)} open review(s)")
    elif cmd == "done" and len(rest) >= 3:
        done(rest[0], rest[1], " ".join(rest[2:]))
    elif cmd == "sync":
        sync("learner: sync")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
