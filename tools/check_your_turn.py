# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Every "Your turn" has a place to work, and every %%your_turn cell is safe.

    python tools/check_your_turn.py

In each student notebook:
- A markdown cell that holds a "Your turn" exercise ("**Your turn.**" or a
  "## Your turn: ..." heading) is followed by a code cell: the kid's workspace.
- A code cell that starts with "%%your_turn <name>" has a name of the form
  <module>.<part>.<n> (quotes allowed), whose module matches the notebook, and
  no two cells in a notebook share a name. In each part they are indexed
  from 0, in order: <module>.<part>.0, <module>.<part>.1, ...
- "Run all" skips an unchanged %%your_turn cell. So a later cell must not use
  a name that only such a cell makes; it would fail with NameError.
- The blank ___ (an exercise's place for the answer) appears only in an
  exercise's cell: a %%your_turn cell, or a code cell right after a markdown
  cell with a "Your turn", a **Try it.**, a **Check yourself [m, p, n].** or a
  Mastery Coin heading. An example never ships with a blank.
- %%guess_first (a whole prediction cell that runs hidden the first time) is
  the first line of its cell, and its cell is an example, never an exercise:
  no blank ___ and no %%your_turn. "Run all" runs it, so it may make names.
- "Check yourself" ids (AGENTS.md, "Doing"): a paragraph that starts with
  **Check yourself $[m, p, n]$.** is followed by a code cell whose first line
  is Check_Yourself = [m, p, n], the same id. m is the notebook's module; inside
  a "Part m.p" section, p is that part; in the warm-up (a "## Warm-up" section,
  before Part m.0) p is 0, so the warm-up's ids open Part m.0's sequence; in
  each part the n's are indexed from 0, in order; no id is used twice; and no cell
  has a Check_Yourself line without its label.
"""
import ast
import re
from collections import Counter

from nbutil import fail, load, module_number, student_notebooks, text

YOUR_TURN_TEXT = re.compile(r"\*\*Your turn[.!:]?\*\*|^#+ Your turn\b", re.MULTILINE)
MAGIC_LINE = re.compile(r"^%%your_turn\b(.*)$")
GUESS_CELL = re.compile(r"^%%guess_first\b", re.MULTILINE)
NAME = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
EXERCISE_TEXT = re.compile(r"\*\*Your turn[.!:]?\*\*|^#+ Your turn\b|\*\*Try it\.\*\*|^\*\*Check yourself |^#### M \d+\.\d+\.\d+", re.MULTILINE)
CHECK_LABEL = re.compile(r"^\*\*Check yourself \$\[(\d+), (\d+), (\d+)\]\$\.\*\*", re.MULTILINE)
CHECK_LINE = re.compile(r"^Check_Yourself = \[(\d+), (\d+), (\d+)\]")
PART_HEADING = re.compile(r"^#+ Part (\d+)\.(\d+)\b")
WARM_UP_HEADING = re.compile(r"^## Warm-up\b")


def python_only(code):
    """The cell without IPython's % and ! lines, so that ast can read it."""
    lines = []
    for line in code.splitlines():
        if line.lstrip().startswith(("%", "!")):
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


def names_made(code):
    """Names a cell assigns, defines or imports at the top level of its code."""
    made = set()
    try:
        tree = ast.parse(python_only(code))
    except SyntaxError:
        return made
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            made.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            made.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                made.add((alias.asname or alias.name).split(".")[0])
    return made


def names_used(code):
    try:
        tree = ast.parse(python_only(code))
    except SyntaxError:
        return set()
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}


def check_ids(path, module, cells):
    """The "Check yourself" ids: labels, the code lines under them, their order."""
    problems = []
    part = None                 # the "Part m.p" section we are in, if any
    where = None                # how a problem names that section
    next_n = {}                 # part -> the n its next "Check yourself" should have
    seen = set()
    labeled_cells = set()       # positions of the code cells that follow a label
    for i, cell in enumerate(cells):
        source = text(cell)
        if cell["cell_type"] != "markdown":
            continue
        for line in source.splitlines():
            heading = PART_HEADING.match(line)
            if heading:
                part = int(heading.group(2))
                where = f"sits in Part {module}.{part}"
            elif WARM_UP_HEADING.match(line):
                part = 0        # the warm-up comes first in Part m.0's sequence
                where = f"sits in the warm-up, which opens Part {module}.0"
            elif line.startswith("## "):
                part = None     # "The name for this", "Check yourself", the Deep End: no part
        for label in CHECK_LABEL.finditer(source):
            m, p, n = (int(x) for x in label.groups())
            name = f"[{m}, {p}, {n}]"
            after = cells[i + 1] if i + 1 < len(cells) else None
            first = text(after).splitlines()[0] if after is not None and text(after).strip() else ""
            line = CHECK_LINE.match(first) if after is not None and after["cell_type"] == "code" else None
            if line is None or tuple(int(x) for x in line.groups()) != (m, p, n):
                problems.append(f"{path.name}: Check yourself {name} needs a code cell right after it "
                                f"that starts with Check_Yourself = {name}")
            else:
                labeled_cells.add(i + 1)
            if m != module:
                problems.append(f"{path.name}: Check yourself {name} belongs in Module {m}, not Module {module}")
            if part is not None and p != part:
                problems.append(f"{path.name}: Check yourself {name} {where}; its id needs {part} in the middle")
            want = next_n.get(p, 0)
            if n != want and name not in seen:
                problems.append(f"{path.name}: Check yourself {name} should be [{m}, {p}, {want}]: "
                                "the ids of a part are indexed from 0, in order")
            next_n[p] = n + 1
            if name in seen:
                problems.append(f"{path.name}: Check yourself {name} is used twice; each needs its own id")
            seen.add(name)
    for i, cell in enumerate(cells):
        if cell["cell_type"] == "code" and i not in labeled_cells:
            for line in text(cell).splitlines():
                if CHECK_LINE.match(line):
                    problems.append(f"{path.name}: cell {cell.get('id')} has a Check_Yourself line but no "
                                    "**Check yourself [m, p, n].** label right before it")
    return problems


def check(path):
    problems = []
    module = module_number(path)
    cells = load(path)["cells"]
    names = Counter()
    next_in_part = {}           # part -> the number its next %%your_turn should have
    made_by_others = set()      # names that some cell made, in a run where %%your_turn cells are skipped
    only_guarded = {}           # name -> the exercise whose skipped cell is the only one making it
    for i, cell in enumerate(cells):
        source = text(cell)
        if cell["cell_type"] == "markdown":
            if YOUR_TURN_TEXT.search(source):
                after = cells[i + 1] if i + 1 < len(cells) else None
                if after is None or after["cell_type"] != "code":
                    first = source.strip().splitlines()[0][:60]
                    problems.append(f"{path.name}: the \"Your turn\" in the cell starting {first!r} needs its own code cell right after it")
            continue
        lines = source.splitlines()
        guess_at = [n for n, line in enumerate(lines) if GUESS_CELL.match(line)]
        if guess_at and guess_at != [0]:
            problems.append(f"{path.name}: cell {cell.get('id')}: %%guess_first works only as the cell's first line, once")
        if guess_at and ("___" in names_used(source) or "%%your_turn" in source):
            problems.append(f"{path.name}: cell {cell.get('id')}: a %%guess_first cell is an example: "
                            "no blank ___ and no %%your_turn (an exercise must not hide its output)")
        magic = MAGIC_LINE.match(lines[0]) if lines else None
        before = cells[i - 1] if i > 0 else None
        is_exercise = magic or (before is not None and before["cell_type"] == "markdown"
                                and EXERCISE_TEXT.search(text(before)))
        if "___" in names_used(source) and not is_exercise:
            problems.append(f"{path.name}: cell {cell.get('id')} has a blank ___ but is not an exercise's cell "
                            "(after a Your turn, a Try it or a coin, or a %%your_turn cell)")
        if magic:
            name = magic.group(1).strip().strip("\"'")
            shape = NAME.match(name)
            if not shape:
                problems.append(f"{path.name}: %%your_turn needs a name like {module}.2.0, not {name!r}")
            elif int(shape.group(1)) != module:
                problems.append(f"{path.name}: %%your_turn {name} belongs in Module {shape.group(1)}, not Module {module}")
            else:
                part = shape.group(2)
                want = next_in_part.get(part, 0)
                if int(shape.group(3)) != want and name not in names:
                    problems.append(f"{path.name}: %%your_turn {name} should be {module}.{part}.{want}: "
                                    "the exercises of a part are indexed from 0, in order")
                next_in_part[part] = int(shape.group(3)) + 1
            names[name] += 1
            body = "\n".join(lines[1:])
            for made in names_made(body) - made_by_others:
                only_guarded[made] = name
            continue
        made = names_made(source)
        for used in sorted((names_used(source) - made) & set(only_guarded)):
            problems.append(
                f"{path.name}: `{used}` is made only in %%your_turn {only_guarded[used]}, which \"Run all\" skips, "
                "but a later cell uses it"
            )
        made_by_others |= made
        for name in made:
            only_guarded.pop(name, None)
    problems += check_ids(path, module, cells)
    for name, count in names.items():
        if count > 1:
            problems.append(f"{path.name}: %%your_turn {name} is used {count} times; each exercise needs its own name")
    return problems, sum(names.values())


def main():
    problems = []
    guarded = 0
    notebooks = student_notebooks()
    for path in notebooks:
        found, count = check(path)
        problems += found
        guarded += count
    if problems:
        fail(problems)
    print(f"your turn: every exercise has a workspace; {guarded} %%your_turn cells in {len(notebooks)} notebooks are safe")


if __name__ == "__main__":
    main()
