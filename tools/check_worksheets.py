# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Every worksheet mirrors its book, numbers its problems right, and has a key for each one.

    python tools/check_worksheets.py

A worksheet, notebooks/part_N_worksheets.ipynb, holds practice problems for
Module N, the book (AGENTS.md, Style, "Worksheets"); its answers are in
notebooks/part_N_worksheets_teacher_key.ipynb. This fails when:

0. the worksheet's Current sections do not match the book: every "## Part m.p"
   heading of the book, and every "###" heading inside a Part (except "Mastery
   Coins" headings, the coins under them and "About this notebook"), must come
   back as the same heading, in the same order, from the worksheet's first
   "## Part" heading on;
1. a problem id is malformed, out of order, repeated or not counting from 0.
   A problem is a level-4 heading alone on its line: "#### W m.p.n" in Part
   m.p (n counts from 0 through the whole Part, sub-sections included), or
   "#### R N.n" in the worksheet's "## Review" (n counts from 0). Stars may
   follow, escaped so Markdown shows them: "#### W 0.4.7 \\*";
2. a problem has no row in its key, or the key has a row for no problem
   (a row's first cell is the id, with its stars if it has any:
   "| W 0.4.7 \\* | ... |"), or the key's
   sections are not the worksheet's;
3. a problem is not laid out as one: its heading must have a cell of its own,
   its text must start with its kind, **(on paper)**, **(code)** or
   **Explore.**, and a code cell must follow it. After an (on paper) problem
   that cell is a typed answer: it starts with
   "# Fill in every ___ before you run this cell." and may print only labels
   and blanks, never Python's own answer. Any other cell with a blank starts
   with that line too;
4. part_N with N of 1 or more has no "## Review" before its first Part, or
   part_0 has one.
"""
import ast
import re
import sys
from collections import Counter

from nbutil import fail, load, module_number, student_notebooks, text, worksheet_keys, worksheet_module, worksheet_notebooks

HEADING = re.compile(r"^(#{1,6}) +(.*?)\s*$")
PROBLEM = re.compile(r"^(W|R) (\d+)\.(\d+)(?:\.(\d+))?((?: (?:\\\*)+)?)$")
KEY_ROW = re.compile(r"^\s*\|\s*((?:W|R) [0-9.]+)(?: (?:\\\*)+)?\s*\|", re.MULTILINE)
KINDS = ("**(on paper)**", "**(code)**", "**Explore.**")
FILL_IN = "# Fill in every ___ before you run this cell."
SKIPPED = ("Mastery Coins", "About this notebook")


def headings(cells):
    """[(level, title, cell index)] of every markdown heading, in order."""
    found = []
    for i, cell in enumerate(cells):
        if cell["cell_type"] != "markdown":
            continue
        for line in text(cell).splitlines():
            m = HEADING.match(line)
            if m:
                found.append((len(m.group(1)), m.group(2), i))
    return found


def book_sections(cells):
    """The book's Part headings and the ### headings inside each Part, as (level, title)."""
    out = []
    in_part = False
    for level, title, _ in headings(cells):
        if level <= 2:
            in_part = level == 2 and title.startswith("Part ")
            if in_part:
                out.append((2, title))
        elif level == 3 and in_part and not any(skip in title for skip in SKIPPED):
            out.append((3, title))
    return out


def current_sections(cells, stop=None):
    """The worksheet's (or key's) ## and ### headings from its first "## Part" on, up to `stop`."""
    out = []
    started = False
    for level, title, _ in headings(cells):
        if level == 2 and title == stop:
            break
        if level == 2 and title.startswith("Part "):
            started = True
        if started and level in (2, 3):
            out.append((level, title))
    return out


def show(sections):
    return ", ".join(("## " if level == 2 else "### ") + title for level, title in sections) or "(none)"


def compare_sections(name, want, got, what):
    if want == got:
        return []
    for i, (w, g) in enumerate(zip(want, got)):
        if w != g:
            return [f"{name}: section {i} is {show([g])}, but {what} has {show([w])} there"]
    if len(got) < len(want):
        return [f"{name}: sections missing at the end: {show(want[len(got):])} ({what} has them)"]
    return [f"{name}: sections {what} does not have: {show(got[len(want):])}"]


def blanks_only(code):
    """The print calls of a typed-answer cell that print more than labels and blanks."""
    lines = [("" if line.lstrip().startswith(("%", "!")) else line) for line in code.splitlines()]
    try:
        tree = ast.parse("\n".join(lines))
    except SyntaxError:
        return ["(the cell is not valid Python)"]
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            for arg in node.args:
                label = isinstance(arg, ast.Constant) and isinstance(arg.value, str)
                blank = isinstance(arg, ast.Name) and arg.id == "___"
                if not (label or blank):
                    bad.append(ast.unparse(node))
                    break
    return bad


def problems_of(path, cells, module):
    """Check rules 1, 3 and 4. Gives back (messages, the problem ids in order)."""
    name = path.name
    messages = []
    ids = []
    section = None              # "review", or the Part's number p
    next_n = {}
    review_seen = False
    first_part_seen = False
    for level, title, i in headings(cells):
        if level == 2:
            if title == "Review":
                if first_part_seen:
                    messages.append(f"{name}: ## Review must come before the first ## Part")
                review_seen = True
                section = "review"
                continue
            m = re.match(r"Part (\d+)\.(\d+):", title)
            if m:
                first_part_seen = True
                if int(m.group(1)) != module:
                    messages.append(f"{name}: ## {title} is not a part of Module {module}")
                section = int(m.group(2))
                continue
            section = None
            continue
        if level != 4:
            continue
        if "*" in title.replace("\\*", ""):
            messages.append(f"{name}: '#### {title}': escape the stars, '\\*', so Markdown shows them")
            continue
        m = PROBLEM.match(title)
        if not m:
            messages.append(f"{name}: '#### {title}' is not a problem id like 'W {module}.0.0' or 'R {module}.0'")
            continue
        kind, first, second, third = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
        pid = title[: len(title) - len(m.group(5))]
        if kind == "W":
            if third is None:
                messages.append(f"{name}: {pid} needs three numbers, W module.part.n")
                continue
            if section is None or section == "review":
                messages.append(f"{name}: {pid} is not inside a ## Part section")
                continue
            if first != module or second != section:
                messages.append(f"{name}: {pid} sits in Part {module}.{section}; its id must start W {module}.{section}.")
                continue
            want = next_n.get(section, 0)
            if int(third) != want:
                messages.append(f"{name}: {pid} should be W {module}.{section}.{want} (ids count from 0, in order, once each)")
            next_n[section] = int(third) + 1
        else:
            if third is not None:
                messages.append(f"{name}: {pid} needs two numbers, R module.n")
                continue
            if section != "review":
                messages.append(f"{name}: {pid} is not inside the ## Review section")
                continue
            if first != module:
                messages.append(f"{name}: {pid} is in worksheet {module}; its id must start R {module}.")
                continue
            want = next_n.get("review", 0)
            if second != want:
                messages.append(f"{name}: {pid} should be R {module}.{want} (ids count from 0, in order, once each)")
            next_n["review"] = second + 1
        ids.append(pid)
        messages += layout_problems(name, cells, i, pid)
    if module >= 1 and not review_seen:
        messages.append(f"{name}: from part_1 on, a worksheet starts with a ## Review section")
    if module == 0 and review_seen:
        messages.append(f"{name}: part_0 has nothing to review; it has no ## Review section")
    return messages, ids


def layout_problems(name, cells, i, pid):
    """Rule 3 for the problem whose heading is in cell i."""
    source = text(cells[i])
    if len(re.findall(r"^#### ", source, re.MULTILINE)) > 1:
        return [f"{name}: {pid} shares its cell with another problem; each problem needs its own"]
    body = source.split("\n", 1)[1].strip() if "\n" in source else ""
    if not source.startswith("#### "):
        return [f"{name}: {pid} must start its own cell"]
    kind = next((k for k in KINDS if body.startswith(k)), None)
    if kind is None:
        return [f"{name}: {pid} must start with its kind: {', '.join(KINDS)}"]
    after = cells[i + 1] if i + 1 < len(cells) else None
    if after is None or after["cell_type"] != "code":
        return [f"{name}: {pid} needs its own code cell right after it"]
    code = text(after)
    first = code.splitlines()[0] if code.strip() else ""
    out = []
    if kind == "**(on paper)**":
        if first != FILL_IN or "___" not in code:
            out.append(f"{name}: {pid}'s answer cell must start with '{FILL_IN}' and have a blank for each answer")
        for call in blanks_only(code):
            out.append(f"{name}: {pid}'s answer cell prints more than labels and blanks, which gives the answer away: {call}")
    elif "___" in code and first != FILL_IN:
        out.append(f"{name}: {pid}'s cell has a blank, so it must start with '{FILL_IN}'")
    return out


def main():
    problems = []
    books = {module_number(p): p for p in student_notebooks()}
    keys = {worksheet_module(p): p for p in worksheet_keys()}
    sheets = worksheet_notebooks()
    total = 0
    for path in sheets:
        module = worksheet_module(path)
        cells = load(path)["cells"]
        mine = current_sections(cells)
        if module not in books:
            problems.append(f"{path.name}: there is no Module {module} notebook for it to follow")
        else:
            problems += compare_sections(path.name, book_sections(load(books[module])["cells"]), mine, books[module].name)
        found, ids = problems_of(path, cells, module)
        problems += found
        total += len(ids)
        key = keys.get(module)
        if key is None:
            problems.append(f"{path.name}: no answer key, part_{module}_worksheets_teacher_key.ipynb")
            continue
        key_cells = load(key)["cells"]
        problems += compare_sections(key.name, mine, current_sections(key_cells, stop="Check the key"), path.name)
        rows = Counter(KEY_ROW.findall("\n".join(text(c) for c in key_cells if c["cell_type"] == "markdown")))
        for pid in ids:
            if rows[pid] == 0:
                problems.append(f"{key.name}: no row for {pid}")
            elif rows[pid] > 1:
                problems.append(f"{key.name}: {pid} has {rows[pid]} rows")
        for pid in rows:
            if pid not in ids:
                problems.append(f"{key.name}: a row for {pid}, which {path.name} does not have")
    for module, key in keys.items():
        if module not in {worksheet_module(p) for p in sheets}:
            problems.append(f"{key.name}: a key without its worksheet, part_{module}_worksheets.ipynb")
    if problems:
        fail(problems)
    print(f"worksheets: {len(sheets)} worksheets follow their books; {total} problems, each with one key row")


if __name__ == "__main__":
    main()
