# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Every Mastery Coin in a student notebook has exactly one answer-key row, and the reverse.

    python tools/check_coins.py

Coin ids look like M <module>.<part>.<n>, e.g. M 0.4.9 (capital M, a space).
- In a student notebook, a coin is *defined* by its own level-4 heading, with
  the problem in the paragraphs below it:

      #### M 0.4.9

      Find the number ...

  Each id must be defined exactly once, and its module number must match the
  notebook's. The coins sit under a "### Mastery Coins <module>.<part>" heading.
- In the matching teacher guide (same leading number, "teacher" in the name),
  each answer-key row is a table row whose first cell is the id:
  | M 0.4.9 | ... |
- The old form (m0.4.10) is reported wherever it appears.
- Every coin defined in the student notebook needs exactly one row; every row
  needs a coin. A student notebook with coins but no teacher guide fails.
- In the parts listed in TEMPLATE_PARTS, each coin sits in its own markdown
  cell, followed by its own code cell (a template to try or check the answer),
  unless the coin is marked **(on paper)**.
- Coins are indexed from 0, like the parts (docs/conventions.md, "Indexing from
  0, indexing from 1"): in each part the coins, in order, are M <m>.<p>.0, M <m>.<p>.1, ...
"""
import re
import sys
from collections import Counter

from nbutil import fail, load, module_number, student_notebooks, teacher_notebooks, text

COIN = r"M (\d+)\.(\d+)\.(\d+)"
DEFINED = re.compile(r"^#{1,6} (" + COIN + r")\s*$", re.MULTILINE)
# the layout: "#### M 0.4.9" alone on its line, a blank line, then the problem
LAID_OUT = re.compile(r"^#### (" + COIN + r")\n\n\S", re.MULTILINE)
KEY_ROW = re.compile(r"^\s*\|\s*(" + COIN + r")\s*\|", re.MULTILINE)
ANY_ID = re.compile(r"\b" + COIN + r"\b")
TEMPLATE_PARTS = {"0.0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"}      # parts whose coins have a cell each (add each part as it is done)
PAPER = "**(on paper)**"
OLD_ID = re.compile(r"\bm\d+\.\d+\.\d+\b")


def module_of(coin):
    return int(coin.split()[1].split(".")[0])


def markdown(nb):
    return "\n".join(text(c) for c in nb["cells"] if c["cell_type"] == "markdown")


def template_problems(path, cells):
    """Each coin of a TEMPLATE_PARTS part: its own cell, then a code cell (or on paper)."""
    problems = []
    for i, cell in enumerate(cells):
        if cell["cell_type"] != "markdown":
            continue
        found = DEFINED.findall(text(cell))
        coins = [m[0] for m in found if f"{m[1]}.{m[2]}" in TEMPLATE_PARTS]
        if not coins:
            continue
        if len(found) > 1:
            problems.append(f"{path.name}: {', '.join(m[0] for m in found)} share a cell; each coin needs its own")
            continue
        after = cells[i + 1] if i + 1 < len(cells) else None
        if PAPER not in text(cell) and (after is None or after["cell_type"] != "code"):
            problems.append(f"{path.name}: {coins[0]} needs its own code cell right after it, or the mark {PAPER}")
    return problems


def main():
    problems = []
    guides = {module_number(p): p for p in teacher_notebooks()}
    total = 0
    for student in student_notebooks():
        module = module_number(student)
        student_nb = load(student)
        md = markdown(student_nb)
        problems += template_problems(student, student_nb["cells"])
        for old in sorted(set(OLD_ID.findall(md))):
            problems.append(f"{student.name}: old coin id {old}; write it as M {old[1:]}")
        defined = Counter(m.group(1) for m in DEFINED.finditer(md))
        laid_out = {m.group(1) for m in LAID_OUT.finditer(md)}
        for coin in sorted(set(defined) - laid_out):
            problems.append(f"{student.name}: {coin} must be a level-4 heading (#### {coin}) with the problem below it")
        mentioned = {m.group(0) for m in ANY_ID.finditer(md)}
        if not defined:
            if mentioned:
                problems.append(f"{student.name}: mentions coin ids {sorted(mentioned)} but defines none as a heading")
            print(f"  --   {student.name}: no Mastery Coins")
            continue
        for coin, n in defined.items():
            if n > 1:
                problems.append(f"{student.name}: {coin} is defined {n} times")
            if module_of(coin) != module:
                problems.append(f"{student.name}: {coin} belongs to module {module_of(coin)}, not {module}")
        for coin in sorted(mentioned - set(defined)):
            problems.append(f"{student.name}: {coin} is mentioned but never defined as a heading")
        expected = {}               # part -> the number its next coin should have
        for m in DEFINED.finditer(md):
            part = (m.group(2), m.group(3))
            want = expected.get(part, 0)
            if int(m.group(4)) != want:
                problems.append(f"{student.name}: {m.group(1)} should be M {part[0]}.{part[1]}.{want}: "
                                "coins in a part are indexed from 0, in order")
            expected[part] = int(m.group(4)) + 1

        guide = guides.get(module)
        if guide is None:
            problems.append(f"{student.name}: has {len(defined)} coins but there is no teacher guide for module {module}")
            continue
        guide_md = markdown(load(guide))
        for old in sorted(set(OLD_ID.findall(guide_md))):
            problems.append(f"{guide.name}: old coin id {old}; write it as M {old[1:]}")
        rows = Counter(m.group(1) for m in KEY_ROW.finditer(guide_md))
        for coin, n in rows.items():
            if n > 1:
                problems.append(f"{guide.name}: {coin} has {n} answer-key rows")
        for coin in sorted(set(defined) - set(rows)):
            problems.append(f"{guide.name}: no answer-key row for {coin} (defined in {student.name})")
        for coin in sorted(set(rows) - set(defined)):
            problems.append(f"{guide.name}: answer-key row for {coin}, which {student.name} does not define")
        total += len(defined)
        print(f"  ok   {student.name}: {len(defined)} coins, {sum(rows.values())} answer-key rows in {guide.name}")

    if problems:
        fail(problems)
    print(f"coins: {total} coins, each with exactly one answer-key row")


if __name__ == "__main__":
    sys.exit(main())
