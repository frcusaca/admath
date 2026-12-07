# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Something to do every few paragraphs, and prints a kid can match to their questions.

    python tools/check_active.py            report (only print labels can fail)
    python tools/check_active.py --strict   also fail on long reading runs

In the student notebooks (AGENTS.md, "Doing"):
- Reading runs, in Modules 0 to 2. A run is the paragraphs in a row with nothing to do: no code
  cell, no "Your turn", no Mastery Coin and no active label (**Try it.**,
  **On paper.**, **Stand up.**, **With a partner.**, **Silly time.**,
  **Check yourself [m, p, n].**). Runs
  longer than 3 paragraphs are reported, longest first. The Deep End is not
  counted (it is optional reading). For now this only warns, unless --strict.
- Labeled prints, in every module. A code cell with 3 or more print(...) calls must start every
  one of them with a string label, like print("3 * 5 is", 3 * 5). This fails in
  the modules listed in STRICT_PRINTS, and warns in the others.
In the problem bank (part_N_problem_bank.ipynb) and the worksheet assignments drawn from it
(part_N_worksheet_assignments.ipynb) only the labeled prints are checked, and they always fail.
"""
import ast
import re
import sys

from nbutil import assignment_notebooks, fail, load, module_number, student_notebooks, text, problem_bank_notebooks

MODULES = {0, 1, 2}           # the modules with an active bit every few paragraphs
STRICT_PRINTS = {0, 1, 2, 3, 5}  # the modules whose prints must already be labeled (add each as it is done)
LONGEST = 3                   # the most paragraphs in a row with nothing to do
LABELS = ["**Try it.**", "**On paper.**", "**Stand up.**", "**With a partner.**", "**Silly time.**",
          "**Check yourself "]
ACTIVE = re.compile(r"^(\*\*Your turn[.!:]?\*\*|#### M \d+\.\d+\.\d+|#+ Your turn\b)")
DEEP_END = re.compile(r"^# The Deep End\b", re.MULTILINE)
SKIP_CELLS = {"nav-top", "nav-bottom", "copyright"}


def blocks(markdown):
    """The paragraphs of a markdown cell: pieces separated by blank lines."""
    out = []
    for piece in re.split(r"\n\s*\n", markdown):
        piece = piece.strip()
        if piece:
            out.append(piece)
    return out


def counts_as_reading(block):
    """Headings, rules, HTML and display math alone are not paragraphs to read."""
    lines = [line.strip() for line in block.splitlines() if line.strip()]
    rest = []
    for line in lines:
        if re.match(r"^(#+ |---+$|<|\$\$)", line) or line.endswith("$$"):
            continue
        rest.append(line)
    return bool(rest)


def is_active(block):
    if ACTIVE.match(block):
        return True
    for label in LABELS:
        if block.startswith(label):
            return True
    return False


def reading_runs(cells):
    """Each run of reading paragraphs: (length, id of the cell where it starts)."""
    runs = []
    length = 0
    start = None
    for cell in cells:
        if cell.get("id") in SKIP_CELLS:
            continue
        source = text(cell)
        if cell["cell_type"] == "code":
            if length:
                runs.append((length, start))
            length = 0
            continue
        if DEEP_END.search(source):
            break
        for block in blocks(source):
            if is_active(block):
                if length:
                    runs.append((length, start))
                length = 0
            elif counts_as_reading(block):
                if length == 0:
                    start = cell.get("id")
                length = length + 1
    if length:
        runs.append((length, start))
    return runs


def python_only(code):
    lines = []
    for line in code.splitlines():
        lines.append("" if line.lstrip().startswith(("%", "!")) else line)
    return "\n".join(lines)


def unlabeled_prints(code):
    """How many print calls the cell has, and how many of them lack a label."""
    try:
        tree = ast.parse(python_only(code))
    except SyntaxError:
        return 0, 0
    prints = 0
    unlabeled = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            prints = prints + 1
            first = node.args[0] if node.args else None
            labeled = isinstance(first, ast.JoinedStr) or (isinstance(first, ast.Constant) and isinstance(first.value, str))
            if not labeled:
                unlabeled = unlabeled + 1
    return prints, unlabeled


def main():
    strict = "--strict" in sys.argv[1:]
    problems = []
    bank = problem_bank_notebooks() + assignment_notebooks()
    for path in student_notebooks() + bank:
        module = module_number(path)
        cells = load(path)["cells"]
        long_runs = []
        if module in MODULES and path not in bank:
            long_runs = sorted((run for run in reading_runs(cells) if run[0] > LONGEST), reverse=True)
        if long_runs:
            shown = ", ".join(f"{n} at {cell}" for n, cell in long_runs[:8])
            message = f"{path.name}: {len(long_runs)} reading runs longer than {LONGEST} paragraphs ({shown})"
            if strict:
                problems.append(message)
            else:
                print("warning:", message)
        for cell in cells:
            if cell["cell_type"] != "code":
                continue
            prints, unlabeled = unlabeled_prints(text(cell))
            if prints >= 3 and unlabeled:
                message = (f"{path.name}: cell {cell.get('id')} has {prints} prints, {unlabeled} without a label; "
                           "label each one, like print(\"3 * 5 is\", 3 * 5), or split the cell")
                if module in STRICT_PRINTS or path in bank:
                    problems.append(message)
                else:
                    print("warning:", message)
    if problems:
        fail(problems)
    print("active: reading runs in Modules", ", ".join(str(m) for m in sorted(MODULES)) + "; prints in every module, the problem bank and the assignments")


if __name__ == "__main__":
    main()
