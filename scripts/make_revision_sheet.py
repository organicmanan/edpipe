"""Build the revision PDF from a lesson's notes JSON (written by LessonScene).

Usage: python make_revision_sheet.py t15_notes.json videos/t15_revision.pdf   ("-" as the PDF: check the notes only)
Sections: Symbols and words / Remember / Method / Answers / Recognise it by / Common mistakes /
Toolkit / Try next (the cram variants and the long-road questions, with their answers).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edpipe_tex import tex_escape as esc  # noqa: E402

if len(sys.argv) != 3:
    sys.exit(__doc__)
src, out = sys.argv[1], sys.argv[2]
if not os.path.exists(src):
    if out == "-":      # no notes is fine: the sheet is optional
        sys.exit(0)
    sys.exit(f"revision sheet: {src} not found. --sheet needs note()/remember()/method()/define() calls.")
with open(src, encoding="utf-8") as f:
    data = json.load(f)
items = [it for scene in sorted(data) for it in data[scene]]
lesson = os.path.basename(src).replace("_notes.json", "")

# No required pedagogy: the notes only feed the optional revision sheet.

if out == "-":          # gates only: the build asks for the PDF with --sheet
    sys.exit(0)


def section(title, rows, env="itemize"):
    """An empty list is a LaTeX error, so a section with no rows is left out."""
    return [rf"\section*{{\raggedright {title}}}",rf"\begin{{{env}}}", *[rf"\item {r}" for r in rows], rf"\end{{{env}}}"] if rows else []


body = section("Symbols and words", [rf"\textbf{{{esc(p['term'])}}}: {esc(p['meaning'])}"
                                      for k, p in items if k == "term"])
body += section("Remember", [rf"${p['tex']}$ \\[5pt] {esc(p['meaning'])}"
                             for k, p in items if k == "remember"])
for k, p in items:
    if k == "method":
        body += section(esc(p["title"]), [esc(s) for s in p["steps"]], "enumerate")
for kind, title in [("answer", "Answers"), ("cue", "Recognise it by"), ("mistake", "Common mistakes"),
                    ("toolkit", "Toolkit (identities and integrals used)"), ("practice", "Try next")]:
    body += section(title, [esc(p) for k, p in items if k == kind])
if not body:
    sys.exit(f"revision sheet: {src} holds no notes")

def document(size, margin, stretch):
    """Two columns keep a normal lesson on one page; every formula is set full size."""
    return (r"\documentclass[10pt,twocolumn]{article}" "\n"
            rf"\usepackage[margin={margin}]{{geometry}}\usepackage{{amsmath,amssymb}}\pagestyle{{empty}}" "\n"
            r"\setlength{\parindent}{0pt}\setlength{\columnsep}{1cm}\everymath{\displaystyle}" "\n"
            rf"\renewcommand{{\baselinestretch}}{{{stretch}}}" "\n"
            r"\begin{document}" "\n"
            r"\twocolumn[{\Large\bfseries Revision sheet: " + esc(lesson.replace("_", " ").upper())
            + r"}\vspace{14pt}]" "\n" + size + "\n" + "\n".join(body) + "\n\\end{document}\n")


d = tempfile.mkdtemp()
try:
    # A long lesson gets a tighter layout before it is allowed to spill onto a second page.
    for size, margin, stretch in [("", "1.5cm", 1.25), (r"\small", "1.2cm", 1.1), (r"\footnotesize", "1.1cm", 1.05)]:
        with open(os.path.join(d, "s.tex"), "w", encoding="utf-8") as f:
            f.write(document(size, margin, stretch))
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "s.tex"],
                           cwd=d, capture_output=True, text=True, errors="replace")
        if r.returncode:
            print(r.stdout[-2000:])
            sys.exit("revision sheet: LaTeX failed (see log above)")
        pages = re.search(r"\((\d+) pages?", r.stdout)
        if not pages or int(pages.group(1)) == 1:
            break
    else:
        print(f"revision sheet: {pages.group(1)} pages even at the smallest size. Tighten the notes.")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copy(os.path.join(d, "s.pdf"), out)
finally:
    shutil.rmtree(d, ignore_errors=True)
