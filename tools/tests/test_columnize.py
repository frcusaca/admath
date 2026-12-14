# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""tools/columnize.py: finds sideways vectors in math, and leaves everything else alone."""
import json
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))

import columnize  # noqa: E402


def vectors(source):
    """[(the vector's text, its kind), ...] as the report lists them."""
    return [(source[start:end], kind) for start, end, kind in columnize.find_vectors(source)]


def vectors_in(source, module=None, guide=False):
    return [(source[start:end], kind) for start, end, kind in columnize.find_vectors(source, module, guide)]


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

def test_letter_vectors():
    source = r"$[x, y]$, $[-y, x]$, $[k, 2k]$, $[c + d, d, d]$ and $[1, 0, \dots, 0]$"
    assert [v for v, _ in vectors(source)] == ["[x, y]", "[-y, x]", "[k, 2k]", "[c + d, d, d]", r"[1, 0, \dots, 0]"]


def test_entries_with_units():
    source = r"The trip is $[400 \text{ m}, 60 \text{ s}]$ and $[3 \text{ cats}, 2]$."
    assert [v for v, _ in vectors(source)] == [r"[400 \text{ m}, 60 \text{ s}]", r"[3 \text{ cats}, 2]"]


def test_things_that_are_not_vectors_even_with_letters():
    source = (r"$v[1, 2]$ and $x_{[1, 2]}$ and $[a, b)$ and $[x = 1, y]$ and $[x]$ and $f[a, b]$"
              r" and $[\mathbf{r}, \mathbf{s}, \mathbf{t}]$ and $\left[\begin{smallmatrix} 3 \\ 4 \end{smallmatrix}\right]$")
    assert vectors(source) == []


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


def test_interval_words():
    source = ("The cosine is spread evenly over $[-1, 1]$. It never leaves $[-1, 1]$, it leaves $[0, 1]$ "
              "alone, it stays in $[-1, 1]$, lives in $[0, 1]$, inside $[0, 1]$, within $[0, 1]$ and "
              r"$x \in [a, b]$, and a spread over $[a, b]$.")
    assert vectors(source) == []


def test_an_interval_word_does_not_hide_a_longer_list():
    assert [v for v, _ in vectors("It leaves $[1, 2, 3]$ and sits over $[4, 5]$ and in $[6, 7]$.")] == ["[1, 2, 3]"]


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


def test_display_grows_the_double_bars_too():
    source = r"$$\lVert [3, 4] \rVert = 5 \qquad \lVert \mathbf{v} \rVert$$"
    new, n = columnize.rewrite_display(source)
    assert n == 1
    assert new == (r"$$\left\lVert \begin{bmatrix} 3 \\ 4 \end{bmatrix} \right\rVert = 5 "
                   r"\qquad \lVert \mathbf{v} \rVert$$")
    assert columnize.rewrite_display(new) == (new, 0)


def test_display_rewrites_letters_and_units_with_their_commas_intact():
    new, n = columnize.rewrite_display(r"$$[c + d, d] + [400 \text{ m}, 60 \text{ s}]$$")
    assert n == 2
    assert new == (r"$$\begin{bmatrix} c + d \\ d \end{bmatrix} + "
                   r"\begin{bmatrix} 400 \text{ m} \\ 60 \text{ s} \end{bmatrix}$$")


def test_display_never_rewrites_rows_of_a_matrix_or_a_table():
    source = (r"$$\begin{bmatrix} [1, 3] \\ [2, 4] \end{bmatrix} \quad "
              r"\begin{array}{l|l} a & [1, 3] \\ b & [2, 4] \end{array} \quad [5, 6]$$")
    assert [kind for _, _, kind in columnize.find_vectors(source)] == ["grid", "grid", "grid", "grid", "display"]
    new, n = columnize.rewrite_display(source)
    assert n == 1
    assert new.count("[1, 3]") == 2 and new.count("[2, 4]") == 2 and "[5, 6]" not in new


# Check yourself ids

def test_check_yourself_ids_in_a_student_notebook():
    source = "**Check yourself $[1, 2, 0]$.** Write $[1, 2, 3]$ down, and $[9, 2, 0]$ too."
    assert [v for v, _ in vectors_in(source, module=1)] == ["[9, 2, 0]"]
    assert [v for v, _ in vectors_in(source, module=None)] == ["[1, 2, 0]", "[1, 2, 3]", "[9, 2, 0]"]
    # without the words, three numbers are a vector
    assert [v for v, _ in vectors_in("The point $[1, 2, 0]$.", module=1)] == ["[1, 2, 0]"]


def test_ids_in_a_teacher_guide_need_no_check_yourself():
    source = "| $[3, 5, 0]$, pair 1 | the answer |\n\nIn $[3, 3, 1]$ and $[3, 12, 1]$ and $[4, 1, 1]$."
    assert [v for v, _ in vectors_in(source, module=3, guide=True)] == ["[3, 12, 1]", "[4, 1, 1]"]
    assert [v for v, _ in vectors_in(source, module=3)] == ["[3, 5, 0]", "[3, 3, 1]", "[3, 12, 1]", "[4, 1, 1]"]


def test_ids_are_never_exempt_in_display_math():
    assert vectors_in("Check yourself\n\n$$[1, 2, 0]$$", module=1) == [("[1, 2, 0]", "display")]


# The allow marker

def test_rows_on_purpose_marker_is_for_its_own_cell_and_must_come_first():
    cell = columnize.ROWS_ON_PURPOSE + "\nA row, $[1, 3]$.\n\n$$[3, 4]$$"
    assert vectors(cell) == []
    assert columnize.rewrite_display(cell) == (cell, 0)
    assert len(vectors("A row, $[1, 3]$.\n" + columnize.ROWS_ON_PURPOSE)) == 1


# --check

def test_check_exits_1_and_lists_the_vectors(tmp_path, capsys):
    bad = tmp_path / "00_bad.ipynb"
    bad.write_text(json.dumps(notebook(("markdown", "A move $[x, y]$."))), encoding="utf-8")
    good = tmp_path / "00_good.ipynb"
    good_text = ("A move $\\begin{bmatrix} x \\\\ y \\end{bmatrix}$, $t \\in [0, 1]$, "
                 "**Check yourself $[0, 1, 0]$.**")
    good.write_text(json.dumps(notebook(("markdown", good_text))), encoding="utf-8")
    columnize.main(["--check", str(good)])
    assert "no sideways vectors" in capsys.readouterr().err
    with pytest.raises(SystemExit) as stop:
        columnize.main(["--check", str(good), str(bad)])
    assert stop.value.code == 1
    captured = capsys.readouterr()
    assert captured.out.splitlines()[0].split("\t")[:4] == ["00_bad.ipynb", "c0", "inline", "[x, y]"]
    assert "1 sideways vectors left" in captured.err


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


# Slot-name lists in plain prose (scratch (207))

def prose(source):
    return [source[start:end] for start, end, kind in columnize.find_vectors(source) if kind == "prose"]


def test_a_slot_name_list_in_prose_is_found():
    source = "A fish tank is written as [goldfish, snails, plants]. Ms. Rivera's tank is $x$."
    assert prose(source) == ["[goldfish, snails, plants]"]
    assert prose("A snack bar: [calories, grams of sugar] and [high in °F, low in °F].") == [
        "[calories, grams of sugar]", "[high in °F, low in °F]"]


def test_a_prose_list_is_reported_as_kind_prose(tmp_path, capsys):
    bad = tmp_path / "00_bad.ipynb"
    bad.write_text(json.dumps(notebook(("markdown", "Slots [red, green, blue] here."))), encoding="utf-8")
    with pytest.raises(SystemExit) as stop:
        columnize.main(["--check", str(bad)])
    assert stop.value.code == 1
    assert capsys.readouterr().out.splitlines()[0].split("\t")[:4] == ["00_bad.ipynb", "c0", "prose", "[red, green, blue]"]


def test_links_code_titles_math_and_numbers_are_not_prose_lists():
    assert prose("See [the lesson, part 2](https://example.com/a) for more.") == []
    assert prose("See [Part 0.1, the slots](notes.md) and [Part 0.2, more](b.md).") == []
    assert prose("Use `names = [goldfish, snails]` here.") == []
    assert prose('<span title="A pizza order is [pepperoni, mushroom, olive].">orders</span>') == []
    assert prose("Names $\\begin{bmatrix} \\text{red} \\\\ \\text{blue} \\end{bmatrix}$ and $t \\in [a, b]$.") == []
    assert prose("**Check yourself $[0, 1, 0]$.** The ids [0, 1, 0] and [1, 2, 3] are numbers.") == []
    assert prose("Only one name [goldfish] or a checkbox [x] is no list.") == []


def test_a_fenced_code_block_and_a_code_cell_are_not_prose(tmp_path, capsys):
    assert prose("```\nnames = [goldfish, snails, plants]\n```\n") == []
    path = tmp_path / "00_code.ipynb"
    path.write_text(json.dumps(notebook(("code", "# [goldfish, snails, plants]\nprint(1)"))), encoding="utf-8")
    columnize.main(["--check", str(path)])
    assert "no sideways vectors" in capsys.readouterr().err


def test_the_rows_on_purpose_marker_also_covers_prose_lists():
    marked = "<!-- check-columns: rows on purpose -->\nSlots [red, green, blue] here."
    assert prose(marked) == []
    late = "Slots [red, green, blue].\n<!-- check-columns: rows on purpose -->"
    assert prose(late) == ["[red, green, blue]"]


# Sentences inside display math: a warning only (scratch (208))

def test_long_text_in_a_display_is_found_and_joiners_labels_and_names_are_not():
    source = ("$$\\begin{bmatrix} 3 \\\\ 1 \\end{bmatrix} \\quad \\text{every minute, and the river pushes it} \\quad "
              "\\begin{bmatrix} 0 \\\\ -2 \\end{bmatrix}$$")
    assert columnize.long_text_in_displays(source) == ["every minute, and the river pushes it"]
    fine = ("$$\\underbrace{\\begin{bmatrix} 1 \\\\ 2 \\end{bmatrix}}_{\\text{the old Knight is here now}} \\quad "
            "\\text{and then} \\quad \\begin{bmatrix} \\text{in the first game} \\\\ \\text{done} \\end{bmatrix}$$")
    assert columnize.long_text_in_displays(fine) == []
    assert columnize.long_text_in_displays("Words $\\text{in inline math are fine here}$.") == []


def test_long_text_only_warns(tmp_path, capsys):
    path = tmp_path / "00_words.ipynb"
    text = "$$x \\quad \\text{a whole sentence in a display} \\quad y$$"
    path.write_text(json.dumps(notebook(("markdown", text))), encoding="utf-8")
    columnize.main(["--check", str(path)])
    captured = capsys.readouterr().err
    assert "warning" in captured and "no sideways vectors" in captured
