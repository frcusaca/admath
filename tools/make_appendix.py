# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Write the book's appendix of assumed knowledge, a notebook for the teacher site.

    python tools/make_appendix.py           write notebooks/assumed_knowledge_teacher_appendix.ipynb
    python tools/make_appendix.py --check   fail if the committed notebook differs from a fresh one

The source of truth is docs/assumed-knowledge/ (README.md and skills.md, Markdown with
LaTeX); this notebook only shows it rendered (user, 2026-12-14: "source of truth is
markdown with latex, and then create an appendix to our book that renders it inside a
notebook, so we can see the math rendered."). It is on the teacher site only: its name
holds "teacher", which the student profile leaves out. Like the list, it is under the
CAehi.us Property License 1.0 (tools/copyright.py). Never edit it by hand.

The notebook has no code: a title cell, the README's explanation, then one markdown
cell per heading of skills.md, and the copyright footer. Each list cell starts with
check-columns' marker, since the list writes math of every kind, rows included.
"""
import re
import sys

from copyright import NOTICE, PROPERTY, footer_cell, header_line
from nbutil import NOTEBOOKS, ROOT, fail, load, save

SOURCE = ROOT / "docs" / "assumed-knowledge"
TARGET = NOTEBOOKS / "assumed_knowledge_teacher_appendix.ipynb"
ROWS_OK = "<!-- check-columns: rows on purpose -->"
TITLE = "# Appendix: assumed knowledge (alpha quality)"


def body(path):
    """A Markdown file without its comment lines (the copyright notice) and its first title."""
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("<!--")]
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].startswith("# "):
        lines.pop(0)
    return "\n".join(lines).strip("\n")


def chunks(text):
    """Split Markdown at its ## and ### headings: one piece per heading."""
    pieces, current = [], []
    for line in text.split("\n"):
        if re.match(r"^#{2,3} ", line) and current:
            pieces.append("\n".join(current).strip("\n"))
            current = []
        current.append(line)
    if current:
        pieces.append("\n".join(current).strip("\n"))
    return [p for p in pieces if p.strip()]


def markdown(cid, source):
    return {"cell_type": "markdown", "id": cid, "metadata": {}, "source": source.splitlines(keepends=True)}


def notebook():
    intro = (
        TITLE + "\n\n"
        "The math the course assumes and does not teach, one skill per line with its code, as the "
        "problem bank's keys cite it (\"Assumes: K ≤ 11800.\"). It is generated from the course's own "
        "list and shown here so the math is rendered; read it, cite it, but do not edit it here.\n\n"
        + header_line(PROPERTY)
    )
    cells = [markdown("title", intro), markdown("about", ROWS_OK + "\n\n" + body(SOURCE / "README.md"))]
    for n, piece in enumerate(chunks(body(SOURCE / "skills.md"))):
        cells.append(markdown(f"skills-{n}", ROWS_OK + "\n\n" + piece))
    cells.append(markdown("copyright", footer_cell(PROPERTY)))
    return {
        "cells": cells,
        "metadata": {
            "copyright": NOTICE,
            "license": PROPERTY,
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main():
    fresh = notebook()
    if "--check" in sys.argv[1:]:
        if not TARGET.exists():
            fail([f"{TARGET.name} is missing: run `make appendix`"])
        if load(TARGET) != fresh:
            fail([f"{TARGET.name} differs from docs/assumed-knowledge/: run `make appendix` and commit it"])
        print(f"appendix: {TARGET.name} matches docs/assumed-knowledge/ ({len(fresh['cells'])} cells)")
        return
    save(TARGET, fresh)
    print(f"appendix: wrote {TARGET.name} ({len(fresh['cells'])} cells)")


if __name__ == "__main__":
    main()
