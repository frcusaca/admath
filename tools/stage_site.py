# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Stage the Quarto project in .build/site/ with executed notebooks.

    python tools/stage_site.py

Why: when Quarto executes an .ipynb, it writes the outputs (and kernel
metadata) back into that file. The notebooks in notebooks/ must stay
output-free, so Quarto never executes them. Instead this script copies the
project into .build/site/, executes every notebook there with
run_notebooks.py (which fails on any cell error, and checks each teacher
guide's answer key), and `make site` / `make teacher` render that copy.

The course version (tools/version.py) goes into _version.yml, which the staged project
reads for every page's footer (the site) and every PDF page's footer.

Three rewrites happen in the copy only: the << / >> links (and a problem bank's
or assignments notebook's link back to its book) point at the site's pages instead of Colab, hover hints (<span title="...">) become footnotes, and
"Remember..." boxes (<div class="remember">) become Quarto callouts.

    python tools/stage_site.py --notebook SRC --into DIR

executes just one notebook and writes its site copy (both rewrites done) to
DIR/<name>. The live preview (`make preview-watch`, tools/live_preview.toml)
runs this for each notebook that changes.
"""
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

from nbutil import NOTEBOOKS, ROOT, assignment_notebooks, load, save, set_text, text, problem_bank_notebooks
from version import write_footer_file
from sync_setup import NAV_IDS, bank_nav_html, book_of, chapter_neighbors, nav_html, practice_what, skip_html

STAGE = ROOT / ".build" / "site"

# Everything the Quarto project needs, relative to the repo root.
FILES = ["_quarto.yml", "_quarto-student.yml", "_quarto-teacher.yml", "_version.yml", "course.toml", "site.css", "site-speedbump.html",
         "site-progress.html", "site-width.html"]
GLOBS = ["*.qmd"]
TREES = {"tools": ["tests", "__pycache__"]}
RESOURCES = ["explorer/dist/standalone/angle-explorer.html"]


# A hover hint in a notebook (AGENTS.md, Style, "Hover hints"):
#   <span title="the note" style="...">the words</span>
# A Mastery Coins heading, "### Mastery Coins 0.3", without attributes yet.
COINS_HEADING = re.compile(r"^(#{2,4} Mastery Coins[^{\n]*?)[ \t]*$", re.M)

HINT = re.compile(r'<span title="([^"]*)"[^>]*>(.*?)</span>', re.S)


def hints_to_footnotes(source, prefix, seen=None):
    """Turn hover hints into Quarto footnotes: hover popup on the site, a real footnote in the PDF.

    Returns the new markdown. Footnote ids are prefix-1, prefix-2, ...; the
    definitions go at the end of the cell.

    seen, if given, maps each note already made on this page to its footnote
    number (the hints are a page's only footnotes, numbered from 1 in page order).
    A hint whose note is already there points back at that footnote instead of
    making a copy (pandoc would number a copy anew, user 2026-11-24: "too many
    footnotes saying the same thing").
    """
    notes = []

    def swap(m):
        note = html.unescape(m.group(1))
        if seen is not None and note in seen:
            number = seen[note]
            return (f"{m.group(2)}`<sup><a href=\"#fn{number}\" class=\"footnote-ref\" role=\"doc-noteref\">"
                    f"{number}</a></sup>`{{=html}}`\\footnotemark[{number}]`{{=latex}}")
        notes.append(note)
        if seen is not None:
            seen[note] = len(seen) + 1
        return f"{m.group(2)}[^{prefix}-{len(notes)}]"

    body = HINT.sub(swap, source)
    if body == source:
        return source
    if not notes:
        return body
    return body.rstrip() + "\n\n" + "\n".join(f"[^{prefix}-{i}]: {n}" for i, n in enumerate(notes, 1)) + "\n"


# A "Remember..." box in a notebook (AGENTS.md, Style, "Remember... boxes"):
#   <div class="remember" style="...">
#
#   **Remember...** the words
#
#   </div>
REMEMBER = re.compile(r'\n*<div class="remember"[^>]*>\s*\*\*Remember\.\.\.\*\*\s*(.*?)\s*</div>\n*', re.S)


def remember_to_callouts(source):
    """Turn "Remember..." boxes into Quarto callouts: a box on the site and a framed box in the PDF.

    Jupyter and Colab show the styled <div>; the PDF would drop it (raw HTML),
    and the site would lose its markdown inside. The callout's title is
    "Remember...", and its body is the box's words after that label.
    """
    def swap(m):
        return '\n\n::: {.callout-important .remember title="Remember..."}\n' + m.group(1) + "\n:::\n\n"

    body = REMEMBER.sub(swap, source)
    if body == source:
        return source
    return body.strip("\n") + "\n"


# Big math in a notebook (AGENTS.md, Style, "Big math"):
#   <div class="big-math" style="font-size: 300%; text-align: center">
#
#   $M_{2\cdot} \qquad M_{\cdot 3}$
#
#   </div>
BIG_MATH = re.compile(r'\n*<div class="big-math"[^>]*>\s*(.*?)\s*</div>\n*', re.S)


def big_math_to_divs(source):
    """Turn big-math boxes into Quarto divs with the class big-math (site.css makes them large).

    Jupyter and Colab show the styled <div>; on the site, math inside raw HTML
    would not be typeset, so the box becomes a fenced div. The PDF shows the math
    at its normal size (LaTeX's size commands are not allowed inside math).
    """
    def swap(m):
        return "\n\n::: {.big-math}\n" + m.group(1) + "\n:::\n\n"

    body = BIG_MATH.sub(swap, source)
    if body == source:
        return source
    return body.strip("\n") + "\n"


def rewrite_for_site(staged):
    """The site-only rewrites of one executed notebook copy (never of a source)."""
    nb = load(staged)
    # On the website, << and >> go to the neighboring pages instead of Colab.
    strip = None
    for path, prev, nxt in chapter_neighbors():
        if path.name == staged.name:
            strip = nav_html(prev, nxt, link=lambda q: q.with_suffix(".html").name)
    for path in problem_bank_notebooks() + assignment_notebooks():   # their one link goes back to the book's page
        if path.name == staged.name:
            strip = bank_nav_html(book_of(path), link=lambda q: q.with_suffix(".html").name, what=practice_what(path))
    if strip is not None:
        skip = skip_html(nb)   # "Skip the setup" stays under the top strip (its #start anchor cell is kept as it is)
        for cell in nb["cells"]:
            if cell.get("id") == "nav-top":
                set_text(cell, strip + ("\n" + skip if skip else ""))
            elif cell.get("id") in NAV_IDS:
                set_text(cell, strip)
    # "Remember..." boxes become callouts, and hover hints footnotes
    # (Jupyter and Colab keep the styled box and the hover version).
    # A Mastery Coins heading gets the class "coins", so site.css shows a gold coin before it.
    for cell in nb["cells"]:
        if cell["cell_type"] == "markdown":
            set_text(cell, COINS_HEADING.sub(r"\1 {.coins}", text(cell)))
    seen = {}                                   # note -> its footnote number on this page
    for n, cell in enumerate(nb["cells"]):
        if cell["cell_type"] == "markdown":
            set_text(cell, hints_to_footnotes(big_math_to_divs(remember_to_callouts(text(cell))), f"hint{n}", seen))
    save(staged, nb)


def stage_one(source, into):
    """Execute one notebook into the folder `into` and rewrite it for the site."""
    into = Path(into).resolve()
    if into == NOTEBOOKS.resolve():
        sys.exit("refusing to write executed notebooks over the sources in notebooks/")
    into.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "run_notebooks.py"), "--write", str(into), str(source)],
        cwd=ROOT / "tools",
    )
    staged = into / Path(source).name
    if staged.exists():
        rewrite_for_site(staged)   # even after a failed answer-key check: the page still shows
    sys.exit(result.returncode)


def main():
    if "--notebook" in sys.argv:
        args = sys.argv[1:]
        if len(args) != 4 or args[0] != "--notebook" or args[2] != "--into":
            sys.exit("usage: stage_site.py --notebook SRC --into DIR")
        stage_one(Path(args[1]).resolve(), args[3])
    missing = [r for r in RESOURCES if not (ROOT / r).exists()]
    if missing:
        sys.exit(f"missing {missing}: run `make explorer` first")
    if STAGE.exists():
        # keep Quarto's cache (.quarto/) between builds; replace everything else
        for child in STAGE.iterdir():
            if child.name != ".quarto":
                shutil.rmtree(child) if child.is_dir() else child.unlink()
    STAGE.mkdir(parents=True, exist_ok=True)
    print(f"course version {write_footer_file()}")   # _version.yml: the footers of the site and the PDFs
    for name in FILES:
        shutil.copy2(ROOT / name, STAGE / name)
    for pattern in GLOBS:
        for path in ROOT.glob(pattern):
            shutil.copy2(path, STAGE / path.name)
    for tree, skip in TREES.items():
        shutil.copytree(ROOT / tree, STAGE / tree, ignore=shutil.ignore_patterns(*skip))
    for rel in RESOURCES:
        (STAGE / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, STAGE / rel)
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "run_notebooks.py"), "--write", str(STAGE / "notebooks")],
        cwd=ROOT / "tools",
    )
    if result.returncode != 0:
        sys.exit(result.returncode)
    for staged in sorted((STAGE / "notebooks").glob("*.ipynb")):
        rewrite_for_site(staged)
    print(f"staged the Quarto project with executed notebooks in {STAGE.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
