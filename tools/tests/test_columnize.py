# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""tools/columnize.py: finds sideways vectors in math, and leaves everything else alone."""
import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))

import columnize  # noqa: E402


def vectors(source):
    """[(the vector's text, its kind), ...] as the report lists them."""
    return [(source[start:end], kind) for start, end, kind in columnize.find_vectors(source)]


def notebook(*cells):
    out = []
    for kind, source in cells:
        cell = {"cell_type": kind, "id": f"c{len(out)}", "metadata": {}, "source": source}
        if kind == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
        out.append(cell)
    return {"cells": out, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}


# What it finds, and the kind of each

def test_inline_and_display():
    source = "The move $[3, 4]$ goes there.\n\n$$[3, 4] + [1, -2] = [4, 2]$$\n"
    assert vectors(source) == [("[3, 4]", "inline"), ("[3, 4]", "display"),
                               ("[1, -2]", "display"), ("[4, 2]", "display")]


def test_heading_and_table():
    source = "### Adding $[1, 2]$\n\n| vector | note |\n| --- | --- |\n| $[9, 3, 8]$ | a knight |\n"
    assert vectors(source) == [("[1, 2]", "heading"), ("[9, 3, 8]", "table")]


def test_numbers_of_every_kind():
    source = r"$[-0.5, \frac{1}{2}, \sqrt{2}]$ and $[0 + 3, (3)(4)]$ and $2[7, -2]$"
    assert [v for v, _ in vectors(source)] == [r"[-0.5, \frac{1}{2}, \sqrt{2}]", "[0 + 3, (3)(4)]", "[7, -2]"]


# What it never touches

def test_letters_are_not_numbers():
    assert vectors(r"$[x, y]$ and $[1, 2, \dots, 9]$ and $[a, 3]$") == []


def test_code_spans_and_fenced_code():
    source = "Type `np.array([3, 4])` or `$[1, 2]$`.\n\n```\n$[5, 6]$\n```\n"
    assert vectors(source) == []


def test_hover_hint_title():
    source = ('<span title="The move $[3, 4]$, again." style="text-decoration: underline dotted; '
              'cursor: help">the move $[5, 6]$</span>')
    # the note is left alone; the words the sentence needs are lesson text and are reported
    assert vectors(source) == [("[5, 6]", "inline")]


def test_link_text_and_html_comments():
    source = "See [the move $[3, 4]$](#part-0-1). <!-- $[1, 2]$ -->"
    assert vectors(source) == []


def test_text_and_code_inside_math():
    source = r"$\texttt{[3, 4]}$ and $\text{list [1, 2]}$ and $\verb|[5, 6]|$"
    assert vectors(source) == []


def test_intervals_and_ranges():
    source = (r"$t \in [0, 1]$, in the interval $[0, 1]$, in the range $[2, 5]$; "
              "but the move from $[0, 2]$ to $[5, 3]$ and the angle between $[3, 0]$ and $[0, 4]$ are vectors.")
    assert [v for v, _ in vectors(source)] == ["[0, 2]", "[5, 3]", "[3, 0]", "[0, 4]"]


def test_roblox_numbers():
    source = r"In Studio, `Vector3.new(10, 0, 5)`; in math $\texttt{Vector3.new(10, 0, 5)}$."
    assert vectors(source) == []


def test_the_cell_that_shows_other_symbols_on_purpose():
    source = columnize.ON_PURPOSE + "\nOther books write $[3, 4] \\cdot [1, 2]$.\n\n$$[3, 4]$$"
    assert vectors(source) == []
    assert columnize.rewrite_display(source) == (source, 0)


# --display

def test_display_rewrites_only_display_math():
    source = "Inline $[3, 4]$ stays.\n\n$$2[3, 4] = [6, 8]$$\n\n| $[1, 2]$ | table |\n"
    new, n = columnize.rewrite_display(source)
    assert n == 2
    assert new == ("Inline $[3, 4]$ stays.\n\n"
                   r"$$2\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 6 \\ 8 \end{bmatrix}$$"
                   "\n\n| $[1, 2]$ | table |\n")


def test_display_lets_the_angle_brackets_grow():
    source = r"$$\langle [3, 4], [1, 2] \rangle = 11 \qquad \langle \mathbf{a}, \mathbf{b} \rangle$$"
    new, n = columnize.rewrite_display(source)
    assert n == 2
    assert new == (r"$$\left\langle \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \begin{bmatrix} 1 \\ 2 \end{bmatrix} "
                   r"\right\rangle = 11 \qquad \langle \mathbf{a}, \mathbf{b} \rangle$$")
    # a second run changes nothing
    assert columnize.rewrite_display(new) == (new, 0)


def test_command_line(tmp_path, capsys):
    path = tmp_path / "nb.ipynb"
    nb = notebook(("markdown", "Inline $[3, 4]$.\n\n$$[1, 2]$$\n"),
                  ("code", "a = np.array([1, 2])  # [x, y]\nprint(a)"))
    path.write_text(json.dumps(nb), encoding="utf-8")

    columnize.main([str(path)])
    lines = capsys.readouterr().out.splitlines()
    assert [line.split("\t")[1:4] for line in lines] == [["c0", "inline", "[3, 4]"], ["c0", "display", "[1, 2]"]]

    columnize.main(["--display", str(path)])
    after = json.loads(path.read_text(encoding="utf-8"))
    assert "".join(after["cells"][0]["source"]) == "Inline $[3, 4]$.\n\n$$\\begin{bmatrix} 1 \\\\ 2 \\end{bmatrix}$$\n"
    assert after["cells"][1]["source"] == "a = np.array([1, 2])  # [x, y]\nprint(a)"
