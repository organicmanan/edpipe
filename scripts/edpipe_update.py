"""Tell the user (or the AI agent running edpipe) when a newer edpipe is out.

    python edpipe_update.py            check if the last check is over a day old (silent on failure)
    python edpipe_update.py --now      check now and say the result either way

Compares this copy's VERSION with VERSION on GitHub's main branch: one small public file, 2 s
timeout, at most once a day; nothing is sent but the request. Off with EDPIPE_NO_UPDATE_CHECK=1 and
in CI. A newer version prints one line, in a fixed format the agent acts on (SKILL.md):
    UPDATE: edpipe 1.2.0 is available (installed 1.1.0). What changed: <url>. Update: <command>
The update also brings the manim-turbo version that edpipe release pins (setup.sh).
"""
import json
import os
import re
import sys
import time
import urllib.request



def _repo():
    """owner/name of the GitHub repo this copy was cloned from (a fork updates from itself)."""
    try:
        import subprocess
        url = subprocess.run(["git", "-C", os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                              "remote", "get-url", "origin"], capture_output=True, text=True, timeout=5).stdout
        m = re.search(r"github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?\s*$", url)
        if m:
            return m.group(1)
    except Exception:
        pass
    return "organicmanan/edpipe"


REPO = os.environ.get("EDPIPE_UPDATE_REPO") or _repo()
RAW = f"https://raw.githubusercontent.com/{REPO}/main/VERSION"
CHANGELOG = f"https://github.com/{REPO}/blob/main/CHANGELOG.md"
INSTALL = f"curl -fsSL https://raw.githubusercontent.com/{REPO}/main/install.sh | bash -s -- --setup"
DAY = 24 * 3600
HERE = os.path.dirname(os.path.abspath(__file__))


def version(text):
    return tuple(int(n) for n in re.findall(r"\d+", text)[:3])


def installed():
    with open(os.path.join(HERE, "..", "VERSION"), encoding="utf-8") as f:
        return f.read().strip()


def latest(force=False):
    home = os.environ.get("EDPIPE_HOME") or os.path.join(os.path.expanduser("~"), ".edpipe")
    path = os.path.join(home, "update.json")
    state = {}
    try:
        with open(path, encoding="utf-8") as f:
            state = json.load(f)
        if not force and time.time() - state.get("checked", 0) < DAY:
            return state.get("latest")
    except (OSError, ValueError):
        pass
    try:
        req = urllib.request.Request(RAW, headers={"User-Agent": f"edpipe/{installed()}"})
        with urllib.request.urlopen(req, timeout=2) as r:
            found = r.read().decode().strip()
        version(found)[0]                       # must look like a version
    except Exception:
        found = None           # offline or GitHub down: try again tomorrow, say nothing
    try:
        os.makedirs(home, exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"checked": time.time(), "latest": found or state.get("latest")}, f)
        os.replace(tmp, path)
    except OSError:
        pass
    return found or state.get("latest")


def main():
    now = "--now" in sys.argv
    if not now and (os.environ.get("EDPIPE_NO_UPDATE_CHECK") or os.environ.get("CI")):
        return
    mine, found = installed(), latest(force=now)
    if found and version(found) > version(mine):
        print(f"UPDATE: edpipe {found} is available (installed {mine}). What changed: {CHANGELOG}. "
              f"Update: {INSTALL}")
    elif now:
        print(f"edpipe {mine} is up to date." if found else "edpipe: could not reach GitHub to check for updates.")


if __name__ == "__main__":
    main()
